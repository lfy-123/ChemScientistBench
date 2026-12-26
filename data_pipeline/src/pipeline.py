from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.config import load_config
from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
    canonical_hash,
    decision_counts,
    read_json,
    read_jsonl,
    write_json,
    write_jsonl,
)
from src.core.concurrency import ordered_pipeline_map
from src.core.errors import ModelConfigurationError, ModelInfrastructureError
from src.core.resume import (
    FINAL_STATUSES,
    ResumeStateStore,
    document_input_fingerprint,
    input_fingerprint,
    paper_input_fingerprint,
    result_artifacts,
    scientific_stage_fingerprints,
    stable_input_value,
)
from src.integrations.mineru import mineru_config_hash
from src.model_client import ModelCaller, RoleModelClient, is_transient_connection_error
from src.prompts import (
    STAGE02_EXPERIMENT_CLASSIFY_VERSION,
    STAGE02_EXPERIMENT_VERIFY_VERSION,
)
from src.registry import ScreeningRegistry
from src.stages.stage01_document_preparation.normalization import (
    DOCUMENT_NORMALIZATION_IMPLEMENTATION_VERSION,
    run_document_normalization,
)
from src.stages.stage01_document_preparation.stage import local_inventory, run_paper_package
from src.stages.stage02_experimental_screening.experiment import STAGE02_MECHANISM_VERSION
from src.stages.stage02_experimental_screening.stage import run_stage02
from src.stages.stage03_toolbox_resource_gate.stage import STAGE03_MECHANISM_VERSION, run_stage03
from src.stages.stage04_mineru_normalization.stage import STAGE04_MECHANISM_VERSION, run_stage04
from src.core.toolbox_scope import research_inventory
from src.stages.stage05_mechanism_feasibility.stage import STAGE05_MECHANISM_VERSION, run_stage05
from src.stages.paper_screening import VERSION as RESEARCH_IMPLEMENTATION_VERSION
from src.stages.stage06_task_builder.stage import run_stage06
from src.stages.stage07_task_judge.stage import run_stage07

STAGE_DIRS = {
    "stage01": "stage_01_document_preparation",
    "stage02": "stage_02_experimental_screening",
    "stage03": "stage_03_proposed_mechanism_gate",
    "stage04": "stage_04_mineru_deep_normalization",
    "stage05": "stage_05_mechanism_feasibility",
}


def run_pipeline(
    config_path: str | Path | None = None,
    *,
    model_callers: dict[str, ModelCaller] | None = None,
    stop_after: str | None = None,
    microbatch_overrides: dict[str, Any] | None = None,
    resume_options: dict[str, Any] | None = None,
) -> dict[str, Any]:
    config = load_config(config_path)
    if stop_after is not None:
        if stop_after not in {f"stage{index:02d}" for index in range(1, 8)}:
            raise ValueError("stop_after must be stage01 through stage07")
        config["stop_after"] = stop_after
    config["microbatch"].update(microbatch_overrides or {})
    return _run_loaded_pipeline(
        config,
        model_callers=model_callers,
        resume_options=resume_options,
    )


def _run_loaded_pipeline(
    config: dict[str, Any], *, model_callers=None, resume_options=None
) -> dict[str, Any]:
    assert_pipeline_contract(config, stage="pipeline")
    for _stage_name in ("stage02", "stage03", "stage04", "stage05", "stage06", "stage07"):
        section = config.setdefault(_stage_name, {})
        section["pipeline_mode"] = PIPELINE_MODE
        section["task_type"] = TASK_TYPE
        section["task_archetype"] = TASK_ARCHETYPE
    workspace = Path(config["workspace"])
    workspace.mkdir(parents=True, exist_ok=True)
    run_id = str(config.get("run_id") or _run_id(config))
    stop_index = int(config["stop_after"].replace("stage", ""))
    resume = _resume_runtime(config, resume_options)
    snapshot = _config_snapshot(config, run_id)
    snapshot_path = workspace / "config.snapshot.json"
    if resume is None:
        write_json(snapshot_path, snapshot)
    else:
        if not snapshot_path.is_file():
            write_json(snapshot_path, snapshot)
        write_json(
            workspace
            / "resume_attempts"
            / f"generation-{resume['generation']:04d}"
            / "config.snapshot.json",
            snapshot,
        )
    registry = ScreeningRegistry.from_config(
        config.get("registry")
        or {
            "enabled": False,
            "database": workspace / "registry.disabled.sqlite",
        }
    )
    registry.start_run(
        run_id=run_id,
        workspace=workspace,
        config_path=config.get("config_path", "<in-memory-config>"),
        config_hash=canonical_hash(snapshot),
    )

    result: dict[str, Any] = {"run_id": run_id, "workspace": str(workspace)}
    corpus_root = (config.get("source") or {}).get("root")
    if not corpus_root:
        raise ValueError("Set source.root to the local papers directory")
    package = _load_or_run_package(config, corpus_root, workspace, run_id, resume=resume)
    registry.register_document_sources(run_id=run_id, documents=package["documents"])
    registry.record_stage_results(
        run_id=run_id,
        stage="stage01",
        rows=package["papers"],
    )
    if stop_index == 1 and not package["papers"]:
        return _finish(result, config, workspace, registry)
    batches = _paper_batches(package["papers"], int(config["microbatch"].get("size", 10)))
    overall = (
        int(config["microbatch"].get("concurrency", 1))
        if config["microbatch"].get("enabled", True)
        else 1
    )
    configured = config["microbatch"].get("stage_concurrency") or {}
    resume_start_index = resume["start_index"] if resume is not None else 0
    early_model_active = stop_index >= 2 and resume_start_index <= 3
    clients = _clients(
        config,
        workspace,
        model_callers or {},
        stop_index,
        include_early_models=early_model_active,
    )

    def process_stage01(item):
        index, paper_batch = item
        return _run_phase1_stage01(
            index=index,
            papers=paper_batch,
            all_documents=package["documents"],
            config=config,
            workspace=workspace,
            run_id=run_id,
            registry=registry,
            resume=resume,
        )

    def process_stage02(state):
        return _run_phase1_stage02(
            state=state,
            config=config,
            clients=clients,
            workspace=workspace,
            run_id=run_id,
            registry=registry,
            resume=resume,
        )

    def process_stage03(state):
        return _run_phase1_stage03(
            state=state,
            config=config,
            clients=clients,
            workspace=workspace,
            run_id=run_id,
            registry=registry,
            resume=resume,
        )

    # The early evidence stages and deep parser form one bounded streaming pipeline.
    stream_late_stages = stop_index >= 4
    if stream_late_stages:
        def process_stage04_streaming(state):
            return _run_phase2_stage04(
                index=int(state["_microbatch_index"]),
                papers=state["_microbatch_papers"],
                phase1=state,
                config=config,
                workspace=workspace,
                run_id=run_id,
                registry=registry,
                resume=resume,
            )

        def process_stage05_streaming(state):
            return _run_phase2_stage05(
                state=state,
                config=config,
                clients=clients,
                workspace=workspace,
                run_id=run_id,
                registry=registry,
                resume=resume,
            )

    stage_functions = [process_stage01]
    stage_names = ["stage01"]
    if stop_index >= 2:
        stage_functions.append(process_stage02)
        stage_names.append("stage02")
    if stop_index >= 3:
        stage_functions.append(process_stage03)
        stage_names.append("stage03")
    if stream_late_stages:
        stage_functions.append(process_stage04_streaming)
        stage_names.append("stage04")
        if stop_index >= 5:
            stage_functions.append(process_stage05_streaming)
            stage_names.append("stage05")
    phase1 = ordered_pipeline_map(
        stage_functions,
        list(enumerate(batches)),
        max_workers=[int(configured.get(stage, 1 if stage == "stage04" else overall)) for stage in stage_names],
        buffer_size=int(config["microbatch"].get("buffer_size", overall)),
    )
    aggregated = _aggregate_phase1(phase1, package, workspace, run_id, stop_index)
    result.update({key: value["summary"] for key, value in aggregated.items()})
    if stop_index <= 3:
        return _finish(result, config, workspace, registry)

    aggregated.update(_aggregate_phase2(phase1, workspace, run_id, stop_index))
    result.update({key: value["summary"] for key, value in aggregated.items() if key not in result})
    if stop_index <= 5:
        return _finish(result, config, workspace, registry)

    late_clients = _clients(config, workspace, model_callers or {}, stop_index)
    builder = run_stage06(
        candidates=aggregated["stage05"]["candidates"],
        stage02_records=aggregated["stage02"]["records"],
        stage03_records=aggregated["stage03"]["records"],
        stage04_records=aggregated["stage04"]["records"],
        documents=aggregated["stage04"]["documents"],
        config={
            **config["stage06"],
            "pipeline_mode": str(config.get("pipeline_mode") or ""),
            "task_type": TASK_TYPE,
            "task_archetype": TASK_ARCHETYPE,
            "harness": "codex",
        },
        model=late_clients["builder"],
        workspace=workspace,
        run_id=run_id,
    )
    result["stage06"] = builder["summary"]
    registry.record_stage_results(
        run_id=run_id,
        stage="stage06",
        rows=builder["records"],
    )
    if stop_index == 6:
        return _finish(result, config, workspace, registry)
    judge = run_stage07(
        build_records=builder["records"],
        documents=aggregated["stage04"]["documents"],
        config={
            **config["stage07"],
            "pipeline_mode": str(config.get("pipeline_mode") or ""),
            "task_type": TASK_TYPE,
            "task_archetype": TASK_ARCHETYPE,
            "harness": "codex",
        },
        model=late_clients["judge"],
        workspace=workspace,
        run_id=run_id,
    )
    result["stage07"] = judge["summary"]
    registry.record_stage_results(
        run_id=run_id,
        stage="stage07",
        rows=judge["records"],
    )
    return _finish(result, config, workspace, registry)


def _run_phase1_stage01(
    *,
    index,
    papers,
    all_documents,
    config,
    workspace,
    run_id,
    registry=None,
    resume=None,
):
    started_epoch = time.time()
    started = time.perf_counter()
    root = workspace / "microbatches" / f"batch-{index + 1:06d}"
    documents = [
        row for row in all_documents if row.get("paper_id") in {p["paper_id"] for p in papers}
    ]
    hashes = _microbatch_stage_hashes(papers, documents, config)
    output = {"batch_id": f"batch-{index + 1:06d}"}
    if (
        resume is not None
        and not _resume_stage_active(resume, "stage01")
        and not _resume_stage_has_unfinished(resume, "stage01")
    ):
        # The caller deliberately resumes after Stage01.  Re-read its stable
        # projection instead of replaying one plan_work transaction per paper
        # and document.
        stage01 = _load_existing_stage01(root)
    else:
        stage01 = (
            None
            if resume is not None
            else _load_cached_microbatch_stage(root, "stage01", hashes["stage01"])
        )
    cache_hit = stage01 is not None
    if stage01 is not None and resume is None:
        failed_ids = {
            str(row.get("document_id")) for row in stage01.get("documents") or []
            if row.get("processing_status") == "failed"
        }
        retry_ids = {
            str(row.get("document_id")) for row in stage01.get("attempts") or []
            if str(row.get("document_id")) in failed_ids
            and "Stale file handle" in str(row.get("error") or "")
        }
        if retry_ids:
            old = stage01
            retry_papers = {
                row["paper_id"] for row in documents
                if str(row.get("document_id")) in retry_ids
            }
            stage01 = run_document_normalization(
                papers=papers, documents=documents,
                config=config["stage01"]["normalization"], workspace=root,
                run_id=run_id,
                document_ids=retry_ids, existing_documents=old["documents"],
            )
            old_papers = {row["paper_id"]: row for row in old["papers"]}
            stage01["papers"] = [
                row if row["paper_id"] in retry_papers else old_papers[row["paper_id"]]
                for row in stage01["papers"]
            ]
            stage01["attempts"] = [
                *[row for row in old.get("attempts") or []
                  if str(row.get("document_id")) not in retry_ids],
                *stage01["attempts"],
            ]
            _write_stage01_output(root, stage01, run_id)
            _write_microbatch_stage_cache(root, "stage01", hashes["stage01"], run_id,
                                         cacheable=True)
            # The existing hashes describe package inputs, not newly recovered
            # eligible members. Old downstream caches must not omit these papers.
            for downstream in ("stage02", "stage03", "stage04", "stage05"):
                path = root / STAGE_DIRS[downstream] / "stage_cache.json"
                if path.is_file():
                    value = read_json(path)
                    value["status"] = "upstream_parse_recovered"
                    write_json(path, value)
            cache_hit = False
    if stage01 is None and resume is not None:
        reused_documents = []
        pending_document_ids = set()
        reused_papers = []
        pending_paper_ids = set()
        unresolved_papers = []
        for paper in papers:
            paper_documents = [row for row in documents if row.get("paper_id") == paper["paper_id"]]
            plan = _resume_plan(
                resume,
                "stage01",
                paper["paper_id"],
                None,
                _resume_paper_input(paper, paper_documents),
            )
            if plan.action == "reuse" and plan.result:
                reused_papers.append(plan.result)
            elif plan.action == "run":
                pending_paper_ids.add(str(paper["paper_id"]))
            elif plan.result:
                reused_papers.append(plan.result)
            else:
                unresolved_papers.append(
                    {
                        **paper,
                        "processing_status": "pending",
                        "decision": "processing_pending",
                        "passed": False,
                    }
                )
        for document in documents:
            plan = _resume_plan(
                resume,
                "stage01",
                document["paper_id"],
                document["document_id"],
                _resume_document_input(document),
            )
            if plan.action == "reuse" and plan.result:
                reused_documents.append(plan.result)
            elif plan.action == "run":
                pending_document_ids.add(str(document["document_id"]))
            elif plan.result:
                reused_documents.append(plan.result)
        fresh_paper_ids = pending_paper_ids | {
            str(document["paper_id"])
            for document in documents
            if str(document.get("document_id")) in pending_document_ids
        }
        fresh = {"papers": [], "documents": [], "attempts": []}
        if _resume_stage_active(resume, "stage01") and fresh_paper_ids:
            attempt_root = _resume_attempt_root(root, resume, "stage01")
            fresh = run_document_normalization(
                papers=[row for row in papers if str(row["paper_id"]) in fresh_paper_ids],
                documents=[row for row in documents if str(row["paper_id"]) in fresh_paper_ids],
                config=config["stage01"]["normalization"],
                workspace=attempt_root,
                run_id=run_id,
                document_ids=pending_document_ids,
                existing_documents=[
                    row for row in reused_documents if str(row["paper_id"]) in fresh_paper_ids
                ],
            )
            for row in fresh.get("documents") or []:
                if str(row.get("document_id")) in pending_document_ids:
                    _resume_record(resume, "stage01", row, _resume_document_input(row))
            for row in fresh.get("papers") or []:
                source_paper = next(item for item in papers if item["paper_id"] == row["paper_id"])
                _resume_record(
                    resume,
                    "stage01",
                    row,
                    _resume_paper_input(
                        source_paper,
                        [
                            document
                            for document in documents
                            if document.get("paper_id") == source_paper["paper_id"]
                        ],
                    ),
                )
        fresh_document_ids = {str(row["document_id"]) for row in fresh.get("documents") or []}
        final_documents = _deduplicate_document_rows(
            [
                *[
                    row
                    for row in reused_documents
                    if str(row["document_id"]) not in fresh_document_ids
                ],
                *(fresh.get("documents") or []),
            ]
        )
        final_papers = _ordered_records(
            {row["paper_id"]: row for row in papers},
            [
                *[row for row in reused_papers if str(row["paper_id"]) not in fresh_paper_ids],
                *unresolved_papers,
                *(fresh.get("papers") or []),
            ],
        )
        stage01 = _stage01_projection(
            final_papers,
            final_documents,
            fresh.get("attempts") or [],
            run_id,
        )
        _write_stage01_output(root, stage01, run_id)
        _write_microbatch_stage_cache(
            root,
            "stage01",
            hashes["stage01"],
            run_id,
            cacheable=not _has_stage01_processing_errors(stage01),
        )
        cache_hit = not fresh_paper_ids
    elif stage01 is None:
        stage01 = run_document_normalization(
            papers=papers,
            documents=documents,
            config=config["stage01"]["normalization"],
            workspace=root,
            run_id=run_id,
        )
        _write_microbatch_stage_cache(root, "stage01", hashes["stage01"], run_id, cacheable=True)
    output["stage01"] = stage01
    if registry is not None:
        registry.record_stage_results(
            run_id=run_id,
            stage="stage01",
            rows=stage01.get("papers") or [],
        )
    output["_phase1_root"] = root
    output["_phase1_hashes"] = hashes
    # Keep the immutable source identity with the item as it flows through
    # the bounded stage pipeline.  This lets a completed Stage03 microbatch
    # enter Stage04 immediately without rebuilding or waiting for a global
    # Phase-1 aggregate.
    output["_microbatch_index"] = index
    output["_microbatch_papers"] = papers
    _record_stage_timing(
        output, "stage01", started_epoch, started, cache_hit, len(stage01.get("papers") or [])
    )
    return output


def _run_phase1_stage02(*, state, config, clients, workspace, run_id, registry=None, resume=None):
    started_epoch = time.time()
    started = time.perf_counter()
    root = state["_phase1_root"]
    hashes = state["_phase1_hashes"]
    stage02 = (
        None
        if resume is not None
        else _load_cached_microbatch_stage(root, "stage02", hashes["stage02"])
    )
    cache_hit = stage02 is not None
    if stage02 is None and resume is not None:
        by_paper = {row["paper_id"]: row for row in state["stage01"]["papers"]}
        documents = state["stage01"]["documents"]
        reused, pending = [], []
        for paper in by_paper.values():
            if paper.get("decision") != "pass":
                continue
            paper_documents = [row for row in documents if row.get("paper_id") == paper["paper_id"]]
            fingerprint = _resume_paper_input(paper, paper_documents)
            plan = _resume_plan(resume, "stage02", paper["paper_id"], None, fingerprint)
            if plan.action == "reuse" and plan.result:
                reused.append(plan.result)
            elif plan.action == "run":
                pending.append(paper)
            elif plan.result:
                reused.append(plan.result)
        attempt_root = _resume_attempt_root(root, resume, "stage02")
        fresh = {"records": []}
        if _resume_stage_active(resume, "stage02") and pending:
            fresh = run_stage02(
                papers=pending,
                documents=documents,
                config=config["stage02"],
                model=clients["stage02_screening"],
                workspace=attempt_root,
                run_id=run_id,
                on_result=lambda paper, row: _resume_record(
                    resume,
                    "stage02",
                    row,
                    _resume_paper_input(
                        paper,
                        [item for item in documents if item.get("paper_id") == paper["paper_id"]],
                    ),
                ),
            )
        records = _ordered_records(by_paper, [*reused, *(fresh.get("records") or [])])
        stage02 = _stage_output("stage02", records, run_id)
        _write_stage_records(root, "stage02", stage02)
        _write_microbatch_stage_cache(
            root,
            "stage02",
            hashes["stage02"],
            run_id,
            cacheable=not _has_processing_errors(stage02),
        )
        cache_hit = not pending
        # A resume attempt must not turn an endpoint outage into a scientific
        # rejection and then let downstream stages observe an empty input.  The
        # records have already been journaled as retryable failures; abort this
        # microbatch so the next resume generation can retry Stage02.
        _raise_on_early_stage_model_infrastructure_error(stage02, "stage02")
    elif stage02 is None:
        stage02 = run_stage02(
            papers=state["stage01"]["papers"],
            documents=state["stage01"]["documents"],
            config=config["stage02"],
            model=clients["stage02_screening"],
            workspace=root,
            run_id=run_id,
        )
        _write_microbatch_stage_cache(
            root,
            "stage02",
            hashes["stage02"],
            run_id,
            cacheable=not _has_processing_errors(stage02),
        )
        _raise_on_early_stage_model_infrastructure_error(stage02, "stage02")
    state["stage02"] = stage02
    if registry is not None:
        registry.record_stage_results(
            run_id=run_id,
            stage="stage02",
            rows=stage02.get("records") or [],
        )
    _record_stage_timing(
        state, "stage02", started_epoch, started, cache_hit, len(stage02.get("records") or [])
    )
    return state


def _run_phase1_stage03(
    *,
    state,
    config,
    clients,
    workspace,
    run_id,
    registry=None,
    resume=None,
):
    started_epoch = time.time()
    started = time.perf_counter()
    root = state["_phase1_root"]
    hashes = state["_phase1_hashes"]
    stage03 = (
        None
        if resume is not None
        else _load_cached_microbatch_stage(root, "stage03", hashes["stage03"])
    )
    if stage03 is not None:
        expected_ids = {
            str(row["paper_id"]) for row in state["stage02"]["records"] if row.get("passed")
        }
        cached_ids = {str(row["paper_id"]) for row in stage03.get("records") or []}
        # A prior Stage02 infrastructure failure can be retried successfully
        # without changing the static config hash.  Do not reuse a Stage03
        # projection that was built from the incomplete Stage02 result.
        if cached_ids != expected_ids:
            stage03 = None
    cache_hit = stage03 is not None
    pool = getattr(clients.get("stage03_screening"), "paper_model_pool", None)
    if stage03 is None and pool is not None:
        from src.core.stage03_model_pool import checkpoint_policy
        policy = checkpoint_policy(config["stage03"], hashes["stage02"])
        documents = state["stage01"]["documents"]
        eligible = [r for r in state["stage02"]["records"]
                    if r.get("passed") is True and r.get("author_performed_computation") is True]
        fingerprints = {r["paper_id"]: _resume_paper_input(r,
            [d for d in documents if d.get("paper_id") == r["paper_id"]]) for r in eligible}
        reused, pending = [], []
        for row in eligible:
            cached = pool.cached_result(row["paper_id"], policy=policy,
                                        input_fingerprint=fingerprints[row["paper_id"]])
            if cached is not None:
                reused.append(cached)
            else:
                pending.append(row)

        def checkpoint(source, row):
            pool.save_result(row, policy=policy, input_fingerprint=fingerprints[row["paper_id"]])
            if registry is not None:
                registry.record_stage_results(run_id=run_id, stage="stage03", rows=[row])
            if resume is not None:
                _resume_record(resume, "stage03", row, _resume_paper_input(source, []))

        fresh = run_stage03(stage02_records=pending, documents=documents, config=config["stage03"],
            model=clients["stage03_screening"], workspace=root, run_id=run_id,
            on_result=checkpoint) if pending else {"records": []}
        records = _ordered_records({r["paper_id"]: r for r in eligible}, [*reused, *fresh["records"]])
        stage03 = _stage_output("stage03", records, run_id)
        stage03["summary"].update(implementation_version=RESEARCH_IMPLEMENTATION_VERSION,
                                   reused_papers=len(reused), model_pool_enabled=True)
        _write_stage_records(root, "stage03", stage03)
        _write_microbatch_stage_cache(root, "stage03", hashes["stage03"], run_id,
                                     cacheable=not _has_processing_errors(stage03))
        # Per-paper technical failures stay retryable; other channels continue.
        # The pool raises only when no healthy untried channel remains.
        cache_hit = not pending
    elif stage03 is None and resume is not None:
        stage02_by_id = {row["paper_id"]: row for row in state["stage02"]["records"]}
        reused, pending = [], []
        for row in stage02_by_id.values():
            if not row.get("passed"):
                continue
            fingerprint = _resume_paper_input(row, [])
            plan = _resume_plan(resume, "stage03", row["paper_id"], None, fingerprint)
            if plan.action == "reuse" and plan.result:
                reused.append(plan.result)
            elif plan.action == "run":
                pending.append(row)
            elif plan.result:
                reused.append(plan.result)
        attempt_root = _resume_attempt_root(root, resume, "stage03")
        fresh = {"records": []}
        if _resume_stage_active(resume, "stage03") and pending:
            fresh = run_stage03(
                stage02_records=pending,
                documents=state["stage01"]["documents"],
                config=config["stage03"],
                model=clients["stage03_screening"],
                workspace=attempt_root,
                run_id=run_id,
                on_result=lambda source, row: _resume_record(
                    resume,
                    "stage03",
                    row,
                    _resume_paper_input(source, []),
                ),
            )
        records = _ordered_records(stage02_by_id, [*reused, *(fresh.get("records") or [])])
        stage03 = _stage_output("stage03", records, run_id)
        _write_stage_records(root, "stage03", stage03)
        _write_microbatch_stage_cache(
            root,
            "stage03",
            hashes["stage03"],
            run_id,
            cacheable=not _has_processing_errors(stage03),
        )
        cache_hit = not pending
        _raise_on_early_stage_model_infrastructure_error(stage03, "stage03")
    elif stage03 is None:
        stage03 = run_stage03(
            stage02_records=state["stage02"]["records"],
            documents=state["stage01"]["documents"],
            config=config["stage03"],
            model=clients["stage03_screening"],
            workspace=root,
            run_id=run_id,
        )
        _write_microbatch_stage_cache(
            root,
            "stage03",
            hashes["stage03"],
            run_id,
            cacheable=not _has_processing_errors(stage03),
        )
        _raise_on_early_stage_model_infrastructure_error(stage03, "stage03")
    state["stage03"] = stage03
    if registry is not None:
        registry.record_stage_results(
            run_id=run_id,
            stage="stage03",
            rows=stage03.get("records") or [],
        )
    _record_stage_timing(
        state, "stage03", started_epoch, started, cache_hit, len(stage03.get("records") or [])
    )
    return state


def _run_phase2_stage04(
    *, index, papers, phase1, config, workspace, run_id, registry=None, resume=None
):
    started_epoch = time.time()
    started = time.perf_counter()
    root = workspace / "microbatches" / f"batch-{index + 1:06d}"
    hashes = _microbatch_stage_hashes(papers, phase1["stage01"]["documents"], config)
    output = dict(phase1)
    stage04 = (
        None
        if resume is not None
        else _load_cached_microbatch_stage(root, "stage04", hashes["stage04"])
    )
    if stage04 is not None:
        expected_ids = {str(row["paper_id"]) for row in phase1["stage03"]["records"]}
        cached_ids = {str(row["paper_id"]) for row in stage04.get("records") or []}
        if cached_ids != expected_ids:
            stage04 = None
    cache_hit = stage04 is not None
    if stage04 is None and resume is not None:
        stage03_by_id = {row["paper_id"]: row for row in phase1["stage03"]["records"]}
        source_documents = phase1["stage01"]["documents"]
        eligible_ids = {paper_id for paper_id, row in stage03_by_id.items() if row.get("passed")}
        selected_documents = [
            row
            for row in source_documents
            if row.get("paper_id") in eligible_ids and row.get("decision") == "pass"
        ]
        reused_documents, pending_document_ids = [], set()
        reused_papers = []
        pending_paper_ids = set()
        for paper_id, row in stage03_by_id.items():
            if not row.get("passed"):
                continue
            paper_documents = [
                item for item in source_documents if item.get("paper_id") == paper_id
            ]
            plan = _resume_plan(
                resume,
                "stage04",
                paper_id,
                None,
                _resume_paper_input(row, paper_documents),
            )
            if plan.action == "reuse" and plan.result:
                reused_papers.append(plan.result)
            elif plan.action == "run":
                pending_paper_ids.add(str(paper_id))
            elif plan.result:
                reused_papers.append(plan.result)
        for document in selected_documents:
            plan = _resume_plan(
                resume,
                "stage04",
                document["paper_id"],
                document["document_id"],
                _resume_document_input(document),
            )
            if plan.action == "reuse" and plan.result:
                reused_documents.append(plan.result)
            elif plan.action == "run":
                pending_document_ids.add(str(document["document_id"]))
            elif plan.result:
                reused_documents.append(plan.result)
        fresh_paper_ids = pending_paper_ids | {
            str(document["paper_id"])
            for document in selected_documents
            if str(document.get("document_id")) in pending_document_ids
        }
        fresh = {"records": [], "documents": [], "deep_parse_attempts": []}
        if _resume_stage_active(resume, "stage04") and fresh_paper_ids:
            attempt_root = _resume_attempt_root(root, resume, "stage04")
            fresh = run_stage04(
                stage03_records=[
                    row for row in stage03_by_id.values() if str(row["paper_id"]) in fresh_paper_ids
                ],
                documents=[
                    row for row in source_documents if str(row["paper_id"]) in fresh_paper_ids
                ],
                config=config["stage04"],
                workspace=attempt_root,
                run_id=run_id,
                document_ids=pending_document_ids,
                existing_deep_documents=[
                    row for row in reused_documents if str(row["paper_id"]) in fresh_paper_ids
                ],
            )
            for row in fresh.get("documents") or []:
                if str(row.get("document_id")) in pending_document_ids:
                    _resume_record(resume, "stage04", row, _resume_document_input(row))
            for row in fresh.get("records") or []:
                if row.get("paper_id") in eligible_ids:
                    _resume_record(
                        resume,
                        "stage04",
                        row,
                        _resume_paper_input(
                            stage03_by_id[row["paper_id"]],
                            [
                                item
                                for item in source_documents
                                if item.get("paper_id") == row["paper_id"]
                            ],
                        ),
                    )
        fresh_document_ids = {str(row["document_id"]) for row in fresh.get("documents") or []}
        final_documents = _deduplicate_document_rows(
            [
                *[
                    row
                    for row in reused_documents
                    if str(row["document_id"]) not in fresh_document_ids
                ],
                *(fresh.get("documents") or []),
            ]
        )
        final_records = _ordered_records(
            stage03_by_id,
            [
                *[row for row in reused_papers if str(row["paper_id"]) not in fresh_paper_ids],
                *(fresh.get("records") or []),
            ],
        )
        stage04 = _stage_output("stage04", final_records, run_id)
        stage04.update(
            {
                "documents": final_documents,
                "deep_parse_attempts": fresh.get("deep_parse_attempts") or [],
            }
        )
        _write_stage04_output(root, stage04)
        _write_microbatch_stage_cache(
            root,
            "stage04",
            hashes["stage04"],
            run_id,
            cacheable=not _has_processing_errors(stage04),
        )
        cache_hit = not fresh_paper_ids
    elif stage04 is None:
        stage04 = run_stage04(
            stage03_records=phase1["stage03"]["records"],
            documents=phase1["stage01"]["documents"],
            config=config["stage04"],
            workspace=root,
            run_id=run_id,
        )
        _write_microbatch_stage_cache(
            root,
            "stage04",
            hashes["stage04"],
            run_id,
            cacheable=not _has_processing_errors(stage04),
        )
    output["stage04"] = stage04
    if registry is not None:
        registry.record_stage_results(
            run_id=run_id,
            stage="stage04",
            rows=stage04.get("records") or [],
        )
    output["_phase2_root"] = root
    output["_phase2_hashes"] = hashes
    _record_stage_timing(
        output, "stage04", started_epoch, started, cache_hit, len(stage04.get("records") or [])
    )
    return output


def _run_phase2_stage05(*, state, config, clients, workspace, run_id, registry=None, resume=None):
    started_epoch = time.time()
    started = time.perf_counter()
    root = state["_phase2_root"]
    hashes = state["_phase2_hashes"]
    stage05 = (
        None
        if resume is not None
        else _load_cached_microbatch_stage(root, "stage05", hashes["stage05"])
    )
    if stage05 is not None:
        expected_ids = {
            str(row["paper_id"]) for row in state["stage04"]["records"] if row.get("passed")
        }
        cached_ids = {str(row["paper_id"]) for row in stage05.get("records") or []}
        if cached_ids != expected_ids:
            stage05 = None
    cache_hit = stage05 is not None
    pool = getattr(clients.get("stage05_boundary_reviewer"), "paper_model_pool", None)
    if stage05 is None and pool is not None:
        from src.core.stage05_model_pool import checkpoint_policy
        policy = checkpoint_policy(config["stage05"], hashes["stage04"])
        deep_documents = state["stage04"]["documents"]
        eligible = [row for row in state["stage04"]["records"] if row.get("passed")]
        fingerprints = {row["paper_id"]: _resume_paper_input(row,
                        [d for d in deep_documents if d.get("paper_id") == row["paper_id"]]) for row in eligible}
        reused, pending = [], []
        for row in eligible:
            cached = pool.cached_result(row["paper_id"], policy=policy,
                                        input_fingerprint=fingerprints[row["paper_id"]])
            if cached is not None:
                reused.append(cached)
            else:
                pending.append(row)

        def checkpoint(source, row):
            pool.save_result(row, policy=policy, input_fingerprint=fingerprints[row["paper_id"]])
            if registry is not None:
                registry.record_stage_results(run_id=run_id, stage="stage05", rows=[row])
            if resume is not None:
                _resume_record_stage05_result(resume, source, row, deep_documents)

        fresh = run_stage05(
            stage04_records=pending, documents=deep_documents, config=config["stage05"],
            boundary_model=clients["stage05_boundary_reviewer"],
            feasibility_model=clients["stage05_feasibility_judge"], workspace=root,
            run_id=run_id, on_result=checkpoint,
        ) if pending else {"records": []}
        records = _ordered_records({r["paper_id"]: r for r in eligible}, [*reused, *fresh["records"]])
        candidates = [candidate for row in records for candidate in row.get("candidates") or []]
        stage05 = _stage_output("stage05", records, run_id, candidates=candidates)
        stage05["summary"].update(
            implementation_version=RESEARCH_IMPLEMENTATION_VERSION,
            reused_papers=len(reused), model_pool_enabled=True,
            scientific_rejections=sum(r.get("decision") == "scientific_rejection" for r in records),
            technical_blocked=sum(r.get("processing_status") == "failed" for r in records),
            independent_reviews=sum(bool(r.get("paper_screening_review") or r.get("mechanism_feasibility_review")) for r in records))
        stage05["summary"]["decision_contract_versions"] = decision_counts(records, "stage05_contract_version")
        _write_stage_records(root, "stage05", stage05)
        _write_microbatch_stage_cache(root, "stage05", hashes["stage05"], run_id,
                                     cacheable=not _has_processing_errors(stage05))
        # Pool failures remain attached to their papers. Other model lanes and
        # microbatches can finish instead of restarting all in-flight requests.
        cache_hit = not pending
    elif stage05 is None and resume is not None:
        stage04_by_id = {row["paper_id"]: row for row in state["stage04"]["records"]}
        deep_documents = state["stage04"]["documents"]
        reused, pending = [], []
        for row in stage04_by_id.values():
            if not row.get("passed"):
                continue
            paper_documents = [
                item for item in deep_documents if item.get("paper_id") == row["paper_id"]
            ]
            fingerprint = _resume_paper_input(row, paper_documents)
            plan = _resume_plan(resume, "stage05", row["paper_id"], None, fingerprint)
            if plan.action == "reuse" and plan.result:
                reused.append(plan.result)
                continue
            if plan.action != "run":
                if plan.result:
                    reused.append(plan.result)
                continue
            pending.append(row)
            for role in ("stage05_boundary_reviewer", "stage05_feasibility_judge"):
                _resume_plan(resume, role, row["paper_id"], None, fingerprint)
        attempt_root = _resume_attempt_root(root, resume, "stage05")
        fresh = {"records": []}
        if _resume_stage_active(resume, "stage05") and pending:
            fresh = run_stage05(
                stage04_records=pending,
                documents=deep_documents,
                config=config["stage05"],
                boundary_model=clients.get("stage05_boundary_reviewer", clients["stage05_feasibility_judge"]),
                feasibility_model=clients["stage05_feasibility_judge"],
                workspace=attempt_root,
                run_id=run_id,
                on_boundary_result=lambda source, row: _resume_record(
                    resume,
                    "stage05_boundary_reviewer",
                    row,
                    _resume_paper_input(
                        source,
                        [
                            item
                            for item in deep_documents
                            if item.get("paper_id") == source["paper_id"]
                        ],
                    ),
                ),
                on_feasibility_result=lambda source, row: _resume_record(
                    resume,
                    "stage05_feasibility_judge",
                    row,
                    _resume_paper_input(
                        source,
                        [
                            item
                            for item in deep_documents
                            if item.get("paper_id") == source["paper_id"]
                        ],
                    ),
                ),
                on_result=lambda source, row: _resume_record_stage05_result(
                    resume, source, row, deep_documents
                ),
            )
        records = _ordered_records(stage04_by_id, [*reused, *(fresh.get("records") or [])])
        candidates = [
            {"paper_id": row["paper_id"], **candidate}
            for row in records
            for candidate in row.get("candidates") or []
        ]
        stage05 = _stage_output("stage05", records, run_id, candidates=candidates)
        _write_stage_records(root, "stage05", stage05)
        _write_microbatch_stage_cache(
            root,
            "stage05",
            hashes["stage05"],
            run_id,
            cacheable=not _has_processing_errors(stage05),
        )
        cache_hit = not pending
    elif stage05 is None:
        stage05 = run_stage05(
            stage04_records=state["stage04"]["records"],
            documents=state["stage04"]["documents"],
            config=config["stage05"],
            boundary_model=clients.get("stage05_boundary_reviewer", clients["stage05_feasibility_judge"]),
            feasibility_model=clients["stage05_feasibility_judge"],
            workspace=root,
            run_id=run_id,
        )
        _write_microbatch_stage_cache(
            root,
            "stage05",
            hashes["stage05"],
            run_id,
            cacheable=not _has_processing_errors(stage05),
        )
        _raise_on_model_infrastructure_error(stage05, "stage05")
    state["stage05"] = stage05
    if registry is not None:
        registry.record_stage_results(
            run_id=run_id,
            stage="stage05",
            rows=stage05.get("records") or [],
        )
    _record_stage_timing(
        state, "stage05", started_epoch, started, cache_hit, len(stage05.get("records") or [])
    )
    return state


def _aggregate_phase1(batch_results, package, workspace, run_id, stop_index):
    output = {}
    normalized_papers = [row for batch in batch_results for row in batch["stage01"]["papers"]]
    normalized_by_id = {row["paper_id"]: row for row in normalized_papers}
    papers = [normalized_by_id.get(row["paper_id"], row) for row in package["papers"]]
    normalized_documents = [row for batch in batch_results for row in batch["stage01"]["documents"]]
    normalized_document_ids = {row["document_id"] for row in normalized_documents}
    documents = [
        *normalized_documents,
        *[row for row in package["documents"] if row["document_id"] not in normalized_document_ids],
    ]
    attempts = [row for batch in batch_results for row in batch["stage01"]["attempts"]]
    root = workspace / STAGE_DIRS["stage01"]
    write_jsonl(root / "documents.jsonl", documents)
    write_jsonl(root / "paper_bundles.jsonl", papers)
    write_jsonl(root / "parser_attempts.jsonl", attempts)
    summary = {
        "run_id": run_id,
        "stage": "stage01",
        "papers": len(papers),
        "documents": len(documents),
        "package_passed_papers": sum(row.get("decision") == "pass" for row in package["papers"]),
        "package_held_papers": sum(row.get("decision") != "pass" for row in package["papers"]),
        "normalization_attempted_papers": len(normalized_papers),
        "passed_papers": sum(row.get("decision") == "pass" for row in papers),
        "failed_papers": sum(row.get("decision") != "pass" for row in papers),
        "selected_parsers": decision_counts(documents, "selected_parser"),
        "microbatches": len(batch_results),
        "performance": _aggregate_stage_timings(batch_results, "stage01"),
    }
    write_json(root / "stage_summary.json", summary)
    output["stage01"] = {
        "papers": papers,
        "documents": documents,
        "attempts": attempts,
        "summary": summary,
    }
    for key in ("stage02", "stage03"):
        if stop_index < int(key[-2:]):
            continue
        records = [row for batch in batch_results for row in batch[key]["records"]]
        stage_root = workspace / STAGE_DIRS[key]
        write_jsonl(stage_root / "decisions.jsonl", records)
        stage_summary = {
            "run_id": run_id,
            "stage": key,
            "papers": len(records),
            "decisions": decision_counts(records),
            "passed": sum(bool(row.get("passed")) for row in records),
            "processing_errors": sum(row.get("processing_status") == "failed" for row in records),
            "run_status": _stage_run_status(records),
            "microbatches": len(batch_results),
            "performance": _aggregate_stage_timings(batch_results, key),
        }
        if key == "stage03":
            stage_summary["stage03_scope"] = "author_computation_grounded_scientific_question"
        write_json(stage_root / "stage_summary.json", stage_summary)
        output[key] = {"records": records, "summary": stage_summary}
    return output


def _aggregate_phase2(batch_results, workspace, run_id, stop_index):
    output = {}
    for key in ("stage04", "stage05"):
        if stop_index < int(key[-2:]):
            continue
        records = [row for batch in batch_results for row in batch[key]["records"]]
        root = workspace / STAGE_DIRS[key]
        write_jsonl(root / "decisions.jsonl", records)
        summary = {
            "run_id": run_id,
            "stage": key,
            "papers": len(records),
            "decisions": decision_counts(records),
            "passed": sum(bool(row.get("passed")) for row in records),
            "processing_errors": sum(row.get("processing_status") == "failed" for row in records),
            "run_status": _stage_run_status(records),
            "microbatches": len(batch_results),
            "performance": _aggregate_stage_timings(batch_results, key),
        }
        source_summaries = [batch[key].get("summary") or {} for batch in batch_results]
        if key == "stage04":
            summary["asset_view_packet_v2"] = True
        if key == "stage05":
            summary["implementation_version"] = RESEARCH_IMPLEMENTATION_VERSION
            summary["decision_contract_versions"] = decision_counts(records, "stage05_contract_version")
            summary["failure_categories"] = {
                category: sum(row.get("failure_category") == category for row in records)
                for category in sorted({row["failure_category"] for row in records if row.get("failure_category")})}
            summary["independent_reviews"] = sum(bool(row.get("paper_screening_review") or row.get("mechanism_feasibility_review")) for row in records)
            summary.update(
                {
                    "scientific_rejections": sum(
                        int(item.get("scientific_rejections") or 0)
                        for item in source_summaries
                    ),
                    "technical_blocked": sum(
                        int(item.get("technical_blocked") or 0)
                        for item in source_summaries
                    ),
                    "toolbox_catalog_hashes": sorted({
                        r["toolbox_catalog_hash"] for r in records if r.get("toolbox_catalog_hash")
                    }),
                }
            )
        stage_output = {"records": records, "summary": summary}
        if key == "stage04":
            documents = [row for batch in batch_results for row in batch[key].get("documents", [])]
            attempts = [
                row for batch in batch_results for row in batch[key].get("deep_parse_attempts", [])
            ]
            stage_output.update({"documents": documents, "deep_parse_attempts": attempts})
            summary["deep_normalized_documents"] = sum(
                row.get("selected_parser") == "mineru" and row.get("decision") == "pass"
                for row in documents
            )
            summary["deep_parse_failed_papers"] = sum(
                row.get("decision") == "deep_parse_failed" for row in records
            )
            summary["mineru_intermediate_bytes_removed"] = sum(
                int(
                    ((row.get("deep_normalization") or {}).get("intermediate_cleanup") or {}).get(
                        "bytes_removed", 0
                    )
                )
                for row in documents
            )
            write_jsonl(root / "deep_normalization" / "documents.jsonl", documents)
            write_jsonl(root / "deep_normalization" / "parser_attempts.jsonl", attempts)
        if key == "stage05":
            candidates = [
                row for batch in batch_results for row in batch[key].get("candidates", [])
            ]
            stage_output["candidates"] = candidates
            summary["candidates"] = len(candidates)
            write_jsonl(root / "candidates.jsonl", candidates)
        write_json(root / "stage_summary.json", summary)
        output[key] = stage_output
    return output


def _record_stage_timing(state, stage, started_epoch, started, cache_hit, paper_count):
    finished_epoch = time.time()
    state.setdefault("_stage_timings", {})[stage] = {
        "started_epoch": started_epoch,
        "finished_epoch": finished_epoch,
        "duration_seconds": max(0.0, time.perf_counter() - started),
        "cache_hit": bool(cache_hit),
        "paper_count": int(paper_count),
    }


def _aggregate_stage_timings(batch_results, stage):
    rows = [
        batch.get("_stage_timings", {}).get(stage)
        for batch in batch_results
        if batch.get("_stage_timings", {}).get(stage)
    ]
    if not rows:
        return {}
    durations = sorted(float(row["duration_seconds"]) for row in rows)
    started = min(float(row["started_epoch"]) for row in rows)
    finished = max(float(row["finished_epoch"]) for row in rows)
    wall = max(0.0, finished - started)
    papers = sum(int(row.get("paper_count", 0)) for row in rows)

    def percentile(fraction):
        index = min(len(durations) - 1, max(0, int((len(durations) - 1) * fraction)))
        return durations[index]

    return {
        "microbatches_measured": len(rows),
        "cache_hits": sum(bool(row.get("cache_hit")) for row in rows),
        "batch_duration_seconds": {
            "p50": round(percentile(0.50), 3),
            "p90": round(percentile(0.90), 3),
            "max": round(durations[-1], 3),
        },
        "worker_seconds": round(sum(durations), 3),
        "wall_seconds": round(wall, 3),
        "papers_per_minute": round(papers * 60.0 / wall, 3) if wall else None,
    }


def _load_or_run_package(config, corpus_root, workspace, run_id, *, resume=None):
    root = workspace / "stage_01_document_preparation" / "package"
    if resume is not None:
        if resume["start_index"] > 1 and not _resume_stage_has_unfinished(
            resume, "stage01_package"
        ):
            return _load_existing_package(root)
        package_config = config["stage01"].get("package") or {}
        data = resume.get("inventory") or local_inventory(corpus_root, package_config)
        local_papers, local_documents, duplicates = data
        sources = {row["paper_id"]: {**row, "documents": []} for row in local_papers}
        selected = set(package_config.get("paper_ids") or sources)
        missing = selected - sources.keys()
        if missing:
            raise ValueError(f"Local papers missing from source.root: {sorted(missing)}")
        for document in local_documents:
            sources[document["paper_id"]]["documents"].append(document)
        fingerprints = {
            key: input_fingerprint(_resume_input_value(sources[key])) for key in selected
        }
        existing_documents = (
            read_jsonl(root / "documents.jsonl") if (root / "documents.jsonl").is_file() else []
        )
        existing_by_paper: dict[str, list[dict[str, Any]]] = {}
        for document in existing_documents:
            existing_by_paper.setdefault(str(document.get("paper_id") or ""), []).append(document)
        reused_papers = []
        pending_ids = set()
        for paper_id, fingerprint in fingerprints.items():
            plan = _resume_plan(
                resume,
                "stage01_package",
                paper_id,
                None,
                fingerprint,
            )
            if plan.action == "reuse" and plan.result:
                reused_papers.append(plan.result)
            elif plan.action == "run":
                pending_ids.add(paper_id)
            elif plan.result:
                reused_papers.append(plan.result)
        fresh = {"papers": [], "documents": [], "duplicate_groups": [], "summary": {}}
        if pending_ids and _resume_stage_active(resume, "stage01_package"):
            fresh = run_paper_package(
                corpus_root=corpus_root,
                config=config["stage01"].get("package") or config["stage01"],
                workspace=_resume_attempt_root(workspace, resume, "stage01_package"),
                run_id=run_id,
                paper_ids=pending_ids,
                inventory_data=data,
            )
        fresh_ids = {str(row["paper_id"]) for row in fresh.get("papers") or []}
        retained_reused = [
            row for row in reused_papers if str(row.get("paper_id") or "") not in fresh_ids
        ]
        papers = _deduplicate_rows([*retained_reused, *(fresh.get("papers") or [])])
        retained_ids = {str(row["paper_id"]) for row in retained_reused}
        documents = _deduplicate_document_rows(
            [
                *[
                    document
                    for paper_id in retained_ids
                    for document in existing_by_paper.get(paper_id, [])
                ],
                *(fresh.get("documents") or []),
            ]
        )
        for row in fresh.get("papers") or []:
            paper_documents = [
                item for item in documents if item.get("paper_id") == row.get("paper_id")
            ]
            _resume_record(
                resume,
                "stage01_package",
                row,
                fingerprints[row["paper_id"]],
                artifacts=[
                    item["source_path"]
                    for item in paper_documents
                    if item.get("source_path") and Path(str(item["source_path"])).is_file()
                ],
            )
        summary = {
            "run_id": run_id,
            "stage": "stage01",
            "papers": len(papers),
            "documents": len(documents),
            "package_statuses": decision_counts(papers, "package_status"),
            "passed": sum(row.get("decision") == "pass" for row in papers),
            "held": sum(row.get("decision") != "pass" for row in papers),
            "config_hash": resume["fingerprints"]["stage01_package"],
        }
        write_jsonl(root / "papers.jsonl", papers)
        write_jsonl(root / "documents.jsonl", documents)
        write_jsonl(root / "duplicate_groups.jsonl", [row for row in duplicates if row["canonical_paper_id"] in selected])
        write_json(root / "stage_summary.json", summary)
        return {"papers": papers, "documents": documents, "summary": summary}
    # Stage01 inventories local inputs on every run. Only reuse a matching package.
    package_config = config["stage01"].get("package") or config["stage01"]
    data = local_inventory(corpus_root, package_config)
    summary_path = root / "stage_summary.json"
    if config.get("resume_completed_stages") and summary_path.is_file():
        saved = read_json(summary_path)
        if (
            saved.get("local_inventory_hash") == canonical_hash(data[1])
            and saved.get("config_hash") == canonical_hash(package_config)
            and (root / "papers.jsonl").is_file()
            and (root / "documents.jsonl").is_file()
        ):
            return _load_existing_package(root)
    return run_paper_package(
        inventory_data=data,
        corpus_root=corpus_root,
        config=package_config,
        workspace=workspace,
        run_id=run_id,
        paper_ids={str(v) for v in package_config.get("paper_ids") or [] if str(v).strip()} or None,
    )


def _resume_runtime(config, options):
    if not options:
        return None
    store = options.get("store")
    if store is None:
        run_root = options.get("run_root")
        if not run_root:
            raise ValueError("resume_options requires store or run_root")
        store = ResumeStateStore.for_run_root(run_root)
    return {
        "store": store,
        "generation": int(options.get("generation", 0)),
        "outer_batch_id": str(options.get("outer_batch_id") or Path(config["workspace"]).name),
        "inventory": options.get("inventory"),
        "retry_only": bool(options.get("retry_only", False)),
        "pending_only": bool(options.get("pending_only", False)),
        "invalidated_stages": set(options.get("invalidated_stages") or []),
        "fingerprints": scientific_stage_fingerprints(config),
        "start_index": int(str(options.get("start_stage", "stage01")).removeprefix("stage")),
        "stop_index": int(
            str(options.get("stop_stage", config["stop_after"])).removeprefix("stage")
        ),
    }


def _resume_plan(resume, stage, paper_id, document_id, fingerprint):
    active = _resume_stage_active(resume, stage)
    return resume["store"].plan_work(
        outer_batch_id=resume["outer_batch_id"],
        stage=stage,
        paper_id=str(paper_id),
        document_id=str(document_id) if document_id else None,
        config_fingerprint=resume["fingerprints"][stage],
        input_fingerprint=fingerprint,
        allow_pending=active,
        retry_only=resume["retry_only"],
        invalidated=stage in resume["invalidated_stages"],
        upstream_ready=True,
    )


def _resume_stage_active(resume, stage):
    parent = (
        "stage01"
        if stage == "stage01_package"
        else "stage05"
        if stage in {"stage05_boundary_reviewer", "stage05_feasibility_judge"}
        else stage
    )
    index = int(parent.removeprefix("stage"))
    return resume["start_index"] <= index <= resume["stop_index"]


def _resume_stage_has_unfinished(resume, stage):
    """Return whether an inactive stage still needs recovery work."""

    items = resume["store"].current_work_items(outer_batch_id=resume["outer_batch_id"], stage=stage)
    return any(str(item.get("status")) not in FINAL_STATUSES for item in items)


def _resume_record(resume, stage, row, fingerprint, *, artifacts=None):
    return resume["store"].record_result(
        generation=resume["generation"],
        outer_batch_id=resume["outer_batch_id"],
        stage=stage,
        paper_id=str(row["paper_id"]),
        document_id=(str(row["document_id"]) if row.get("document_id") else None),
        config_fingerprint=resume["fingerprints"][stage],
        input_fingerprint=fingerprint,
        row=row,
        artifacts=artifacts if artifacts is not None else result_artifacts(row),
    )


def _resume_record_stage05_result(resume, source, row, deep_documents):
    fingerprint = _resume_paper_input(
        source,
        [item for item in deep_documents if item.get("paper_id") == source["paper_id"]],
    )
    _resume_record(resume, "stage05", row, fingerprint)


def _resume_attempt_root(root: Path, resume, stage: str) -> Path:
    return root / "resume_attempts" / f"generation-{resume['generation']:04d}" / stage


def _resume_document_input(document):
    return document_input_fingerprint(document)


def _resume_paper_input(paper, documents):
    return paper_input_fingerprint(paper, documents)


def _resume_input_value(value):
    return stable_input_value(value)


def _ordered_records(upstream_by_id, rows):
    by_id = {str(row["paper_id"]): row for row in rows if row.get("paper_id")}
    return [by_id[paper_id] for paper_id in upstream_by_id if paper_id in by_id]


def _deduplicate_rows(rows):
    by_id = {str(row["paper_id"]): row for row in rows if row.get("paper_id")}
    return [by_id[key] for key in sorted(by_id)]


def _deduplicate_document_rows(rows):
    by_id = {str(row["document_id"]): row for row in rows if row.get("document_id")}
    return [by_id[key] for key in sorted(by_id)]


def _stage_output(stage, records, run_id, *, candidates=None):
    summary = {
        "run_id": run_id,
        "stage": stage,
        "papers": len(records),
        "decisions": decision_counts(records),
        "passed": sum(bool(row.get("passed")) for row in records),
        "processing_errors": sum(row.get("processing_status") == "failed" for row in records),
        "run_status": _stage_run_status(records),
    }
    output = {"records": records, "summary": summary}
    if candidates is not None:
        output["candidates"] = candidates
        summary["candidates"] = len(candidates)
    return output


def _stage01_projection(papers, documents, attempts, run_id):
    summary = {
        "run_id": run_id,
        "stage": "stage01",
        "papers": len(papers),
        "documents": len(documents),
        "passed_papers": sum(row.get("decision") == "pass" for row in papers),
        "failed_papers": sum(row.get("decision") != "pass" for row in papers),
        "partial_si_parse_papers": sum(bool(row.get("partial_si_parse")) for row in papers),
        "failed_supplementary_documents": sum(
            len(row.get("failed_supplementary_document_ids") or []) for row in papers
        ),
        "selected_parsers": decision_counts(documents, "selected_parser"),
    }
    return {
        "papers": papers,
        "documents": documents,
        "attempts": attempts,
        "summary": summary,
    }


def _write_stage01_output(root, output, run_id):
    stage_root = root / STAGE_DIRS["stage01"]
    write_jsonl(stage_root / "documents.jsonl", output.get("documents") or [])
    write_jsonl(stage_root / "paper_bundles.jsonl", output.get("papers") or [])
    write_jsonl(stage_root / "parser_attempts.jsonl", output.get("attempts") or [])
    write_json(stage_root / "stage_summary.json", output["summary"])


def _write_stage_records(root, stage, output):
    stage_root = root / STAGE_DIRS[stage]
    write_jsonl(stage_root / "decisions.jsonl", output.get("records") or [])
    if stage == "stage05":
        write_jsonl(stage_root / "candidates.jsonl", output.get("candidates") or [])
    write_json(stage_root / "stage_summary.json", output["summary"])


def _write_stage04_output(root, output):
    _write_stage_records(root, "stage04", output)
    stage_root = root / STAGE_DIRS["stage04"] / "deep_normalization"
    write_jsonl(stage_root / "documents.jsonl", output.get("documents") or [])
    write_jsonl(stage_root / "parser_attempts.jsonl", output.get("deep_parse_attempts") or [])


def _has_stage01_processing_errors(output):
    return any(
        row.get("processing_status") == "failed"
        for row in [*(output.get("papers") or []), *(output.get("documents") or [])]
    )


def _paper_batches(papers, size):
    eligible = [row for row in papers if row.get("decision") == "pass"]
    size = max(1, int(size))
    return [eligible[index : index + size] for index in range(0, len(eligible), size)]


def _microbatch_stage_hashes(papers, documents, config):
    pipeline_mode = str(config.get("pipeline_mode") or "").strip()
    if pipeline_mode != PIPELINE_MODE:
        raise ValueError(f"microbatch fingerprints require pipeline_mode={PIPELINE_MODE}")
    inputs = {
        "paper_ids": [row["paper_id"] for row in papers],
        "documents": sorted(
            (row["document_id"], row.get("sha256"), row.get("source_path")) for row in documents
        ),
    }
    stage01_config = config.get("stage01", {}).get("normalization") or {}
    stage02_config = config.get("stage02", {})
    stage03_config = config.get("stage03", {})
    stage04_config = config.get("stage04", {})
    stage01 = canonical_hash(
        {
            "inputs": inputs,
            "config": _json_safe(stage01_config),
            "implementation": DOCUMENT_NORMALIZATION_IMPLEMENTATION_VERSION,
        }
    )
    stage02_model = _model_cache_signature(config["models"]["stage02_screening"])
    stage03_model = _model_cache_signature(config["models"]["stage03_screening"])
    if stage03_config.get("model_pool"):
        from src.core.stage03_model_pool import science_config
        stage03_config = science_config(stage03_config)
        stage03_model = {"policy": "heterogeneous-screening-models/v1"}
    stage02 = canonical_hash(
        {
            "pipeline_mode": pipeline_mode,
            "upstream": stage01,
            "config": _json_safe(stage02_config),
            "model": stage02_model,
            "prompts": [
                STAGE02_EXPERIMENT_CLASSIFY_VERSION,
                STAGE02_EXPERIMENT_VERIFY_VERSION,
                STAGE02_MECHANISM_VERSION,
            ],
            "implementation": STAGE02_MECHANISM_VERSION,
        }
    )
    stage03 = canonical_hash(
        {
            "pipeline_mode": pipeline_mode,
            "upstream": stage02,
            "config": _json_safe(stage03_config),
            "model": stage03_model,
            "prompt": STAGE03_MECHANISM_VERSION,
        }
    )
    stage04 = canonical_hash(
        {
            "pipeline_mode": pipeline_mode,
            "upstream": stage03,
            "config": _json_safe(stage04_config),
            "implementation": STAGE04_MECHANISM_VERSION,
            "mineru_config_hash": mineru_config_hash(),
        }
    )
    stage05 = canonical_hash(
        {
            "pipeline_mode": pipeline_mode,
            "upstream": stage04,
            "config": _json_safe(config["stage05"]),
            "toolbox": research_inventory()["inventory_hash"],
            "boundary_model": _model_cache_signature(
                config.get("models", {}).get("stage05_boundary_reviewer") or {}
            ),
            "feasibility_model": _model_cache_signature(
                config.get("models", {}).get("stage05_feasibility_judge") or {}
            ),
            "implementation": STAGE05_MECHANISM_VERSION,
        }
    )
    return {
        "stage01": stage01,
        "stage02": stage02,
        "stage03": stage03,
        "stage04": stage04,
        "stage05": stage05,
    }


def _model_cache_signature(config):
    return {
        key: config.get(key)
        for key in (
            "model",
            "base_url",
            "thinking",
            "chat_template_kwargs",
            "max_tokens",
            "fallback_models",
        )
    }


def _load_cached_microbatch_stage(root, stage, expected_hash):
    stage_root = root / STAGE_DIRS[stage]
    cache_path = stage_root / "stage_cache.json"
    if not cache_path.is_file():
        return None
    cache = read_json(cache_path)
    if cache.get("status") != "completed":
        return None
    if cache.get("stage_hash") != expected_hash:
        from src.core.screening_history import accepts_history
        required = ["stage_cache.json", "stage_summary.json", "decisions.jsonl"]
        if stage == "stage04": required += ["deep_normalization/documents.jsonl", "deep_normalization/parser_attempts.jsonl"]
        if stage == "stage05": required += ["candidates.jsonl"]
        if stage not in {"stage03", "stage04", "stage05"} or not accepts_history(
                stage_root, expected={"stage_hash": expected_hash}, required_files=required):
            return None
    try:
        if stage == "stage01":
            return {
                "documents": read_jsonl(stage_root / "documents.jsonl"),
                "papers": read_jsonl(stage_root / "paper_bundles.jsonl"),
                "attempts": read_jsonl(stage_root / "parser_attempts.jsonl"),
                "summary": read_json(stage_root / "stage_summary.json"),
            }
        output = {
            "records": read_jsonl(stage_root / "decisions.jsonl"),
            "summary": read_json(stage_root / "stage_summary.json"),
        }
        if stage == "stage04":
            output["documents"] = read_jsonl(stage_root / "deep_normalization" / "documents.jsonl")
            output["deep_parse_attempts"] = read_jsonl(
                stage_root / "deep_normalization" / "parser_attempts.jsonl"
            )
        if stage == "stage05":
            output["candidates"] = read_jsonl(stage_root / "candidates.jsonl")
        return output
    except (FileNotFoundError, ValueError):
        return None


def _load_existing_stage01(root):
    """Load a completed Stage01 microbatch without invoking resume planning."""

    stage_root = root / STAGE_DIRS["stage01"]
    return {
        "documents": read_jsonl(stage_root / "documents.jsonl"),
        "papers": read_jsonl(stage_root / "paper_bundles.jsonl"),
        "attempts": read_jsonl(stage_root / "parser_attempts.jsonl"),
        "summary": read_json(stage_root / "stage_summary.json"),
    }


def _load_existing_package(root):
    """Load an unchanged Stage01 package for a later-stage resume."""

    return {
        "papers": read_jsonl(root / "papers.jsonl"),
        "documents": read_jsonl(root / "documents.jsonl"),
        "summary": read_json(root / "stage_summary.json"),
    }


def _write_microbatch_stage_cache(root, stage, stage_hash, run_id, *, cacheable):
    stage_root = root / STAGE_DIRS[stage]
    write_json(
        stage_root / "stage_cache.json",
        {
            "stage": stage,
            "stage_hash": stage_hash,
            "status": "completed" if cacheable else "completed_with_errors",
            "produced_run_id": run_id,
        },
    )


def _has_processing_errors(output):
    rows = output.get("records", [])
    return any(row.get("processing_status") == "failed" for row in rows)


def _raise_on_early_stage_model_infrastructure_error(output, stage):
    _raise_on_model_infrastructure_error(output, stage)


def _raise_on_model_infrastructure_error(output, stage):
    infrastructure = []
    for row in output.get("records") or []:
        if row.get("processing_status") != "failed":
            continue
        error = row.get("error") or {}
        error_type = str(error.get("error_type") or error.get("type") or "")
        message = str(error.get("message") or "")
        if error_type == "ModelConfigurationError":
            raise ModelConfigurationError(f"{stage} model configuration failed: {message}")
        audit = row.get("model_audit") or {}
        successful_requests = int(audit.get("successful_http_requests") or 0)
        failed_call = audit.get("failed_call")
        all_models_failed = (
            stage in {"stage02", "stage03"}
            and error_type in {"Stage02ModelCallError", "Stage03ModelCallError"}
            and successful_requests == 0
            and (failed_call or "all configured models failed" in message.lower())
        )
        if (
            error_type == "ModelInfrastructureError"
            or is_transient_connection_error(RuntimeError(f"{error_type}: {message}"))
            or all_models_failed
        ):
            infrastructure.append(error)
    if infrastructure:
        first = infrastructure[0]
        raise ModelInfrastructureError(
            f"{stage} lost its model endpoint; aborting this batch "
            f"({len(infrastructure)} paper errors in this microbatch; "
            f"first={first.get('error_type')}: {first.get('message')})"
        )


def _stage_run_status(records):
    if not records:
        return "not_applicable"
    failures = sum(row.get("processing_status") == "failed" for row in records)
    if failures == len(records):
        return "infrastructure_failed"
    if failures:
        return "completed_with_errors"
    return "completed"


def _clients(config, workspace, callers, stop_index, *, include_early_models=True):
    values = config["models"]
    required = set()
    if include_early_models and stop_index >= 2:
        required.add("stage02_screening")
    if include_early_models and stop_index >= 3:
        required.add("stage03_screening")
    if stop_index >= 5:
        required.add("stage05_boundary_reviewer")
        required.add("stage05_feasibility_judge")
    if stop_index >= 6:
        required.add("builder")
    if stop_index >= 7:
        required.add("judge")
    clients = {
        role: RoleModelClient(
            role=role,
            config=values[role],
            cache_root=workspace / "llm_cache",
            **({"caller": callers[role]} if role in callers else {}),
        )
        for role in required
    }
    from src.core.paper_model_pool import SharedModelCapacity
    shared_capacity = SharedModelCapacity()
    if include_early_models and stop_index >= 3 and (config.get("stage03") or {}).get("model_pool"):
        from src.core.stage03_model_pool import Stage03ModelPool
        pool = Stage03ModelPool(members=config["stage03"]["model_pool"], role_configs=values,
                                workspace=workspace, callers=callers, shared_capacity=shared_capacity)
        clients.update(pool.views)
    if stop_index >= 5 and (config.get("stage05") or {}).get("model_pool"):
        from src.core.stage05_model_pool import Stage05ModelPool
        pool = Stage05ModelPool(members=config["stage05"]["model_pool"], role_configs=values,
                                workspace=workspace, callers=callers, shared_capacity=shared_capacity)
        clients.update(pool.views)
    for pool in {getattr(c, "paper_model_pool", None) for c in clients.values()} - {None}:
        pool._write_status()
    return clients


def _run_id(config):
    return f"run-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{canonical_hash(_json_safe(config))[:8]}"


def _config_snapshot(config, run_id):
    value = _json_safe(config)
    value["run_id"] = run_id
    return value


def _json_safe(value):
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if isinstance(value, Path):
        return str(value)
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return f"<{type(value).__name__}>"


def _finish(result, config, workspace, registry=None):
    stage_summaries = [
        value
        for key, value in result.items()
        if key.startswith("stage") and isinstance(value, dict)
    ]
    result["status"] = (
        "completed_with_infrastructure_errors"
        if any(item.get("run_status") == "infrastructure_failed" for item in stage_summaries)
        else "completed"
    )
    result["stop_after"] = config["stop_after"]
    if registry is not None:
        result["registry"] = registry.finish_run(run_id=result["run_id"], status=result["status"])
    write_json(workspace / "run_summary.json", result)
    return result
