from __future__ import annotations

import json
import re
import shutil
import uuid
from pathlib import Path
from typing import Any

import jsonschema

from src.agents import AgentExecutionError, AgentRunRequest, create_agent_harness
from src.agents.schemas import STAGE06_SYNTHESIS_SCHEMA, exact_receipt_replay_schema
from src.agents.workspace import (
    agent_recovery_context,
    atomic_commit_tree,
    copytree_exact,
    input_fingerprint,
    make_read_only,
    make_writable,
    prepare_clean_directory,
    sha256_file,
    write_manifest,
)
from src.contracts import (
    TASK_MODES,
    TASK_ARCHETYPE,
    assert_pipeline_contract,
    canonical_hash,
    decision_counts,
    now_utc,
    read_json,
    read_jsonl,
    record_header,
    safe_component,
    write_json,
    write_jsonl,
)
from src.core.concurrency import ordered_parallel_map
from src.stages.paper_metadata import canonical_paper_metadata
from src.stages.pdf_layout import (
    LAYOUT_EXTRACTOR_VERSION,
    install_document_query_tool,
    materialize_layout_evidence,
    private_pdf_page_evidence,
    write_layout_blocks,
)
from src.stages.phase_gate import (
    install_phase_gate_tool,
    snapshot_sha256,
)
from src.stages.phase_gate import (
    run as run_shared_phase_gate,
)
from src.stages.stage06_task_builder.prompts import (
    STAGE06_SYNTHESIS_PROMPT_VERSION,
    final_task_synthesis_instructions,
)
from src.stages.paper_screening import SOURCE_ONLY_VERSION

STAGE06_IMPLEMENTATION_VERSION = "author-computation-stage06/v7-chemistry-scope-20261103"
STAGE06_DIRECTORY = "stage_06_task_construction"


def run_stage06(**kwargs):
    from src.stages.task_modes import selected_modes
    config = kwargs["config"]
    if not config.get("task_mode") and selected_modes(config) != list(TASK_MODES):
        raise ValueError("Production synthesis requires both task modes")
    from src.core.stage0607_exclusions import filter_stage_rows, excluded_stage_result
    candidates, exclusion = filter_stage_rows(
        kwargs["candidates"], workspace=kwargs["workspace"], stage="stage06_entry",
    )
    if not candidates:
        return excluded_stage_result(exclusion)
    kwargs = {**kwargs, "candidates": candidates}
    # A single-mode invocation is also used by regression fixtures and recovery.
    if config.get("task_mode"):
        return _run_stage06_mode(**kwargs)
    from src.stages.paired_tasks import build_paired_tasks
    return build_paired_tasks(kwargs)


def _run_stage06_mode(
    *,
    candidates,
    stage04_records,
    documents,
    stage02_records=None,
    stage03_records=None,
    paper_metadata_by_paper=None,
    config,
    model,
    workspace: Path,
    run_id: str,
):
    """Synthesize a source-grounded task in the requested mode."""

    config = dict(config)
    mode = config.get("task_mode", "autonomous_research")
    if mode not in TASK_MODES:
        raise ValueError("unsupported task mode")
    assert_pipeline_contract(config, stage="Stage06")
    harness_name = str(config.get("harness") or "codex").strip().casefold()
    if harness_name != "codex":
        raise ValueError("Stage06 autonomous_research synthesis requires the Codex Agent harness")
    config["harness"] = "codex"
    paper_metadata_by_paper = dict(paper_metadata_by_paper or {})
    stage_root = workspace / STAGE06_DIRECTORY
    stage_root.mkdir(parents=True, exist_ok=True)
    stage04_by_paper = {str(row["paper_id"]): row for row in stage04_records if row.get("paper_id")}
    stage02_by_paper = {
        str(row["paper_id"]): row for row in (stage02_records or []) if row.get("paper_id")
    }
    stage03_by_paper = {
        str(row["paper_id"]): row for row in (stage03_records or []) if row.get("paper_id")
    }
    documents_by_paper: dict[str, list[dict[str, Any]]] = {}
    for document in documents:
        if document.get("decision") == "pass":
            documents_by_paper.setdefault(str(document["paper_id"]), []).append(document)
    candidates_by_paper: dict[str, list[dict[str, Any]]] = {}
    for candidate in candidates:
        if candidate.get("task_archetype") != TASK_ARCHETYPE:
            raise ValueError("Stage06 candidate has wrong task_archetype")
        from src.stages.stage06_task_builder.handoff import _embedded_candidate
        # Validate provenance even for direct callers. Legacy designs remain control-plane only.
        _embedded_candidate({"candidate": candidate}, paper_id=str(candidate["paper_id"]))
        candidates_by_paper.setdefault(str(candidate["paper_id"]), []).append(candidate)

    harness = create_agent_harness(
        str(config.get("harness") or "codex"),
        config=config,
        model_config=dict(getattr(model, "config", {}) or {}),
        model_client=None,
    )

    def synthesize(item: tuple[str, list[dict[str, Any]]]) -> dict[str, Any]:
        paper_id, paper_candidates = item
        candidate_id = str(paper_candidates[0].get("candidate_id") or paper_id)
        if paper_id not in stage04_by_paper:
            return _technical_block(
                run_id,
                paper_id,
                candidate_id,
                "stage04_record_missing",
                "The Stage04 paper record is unavailable.",
            )
        paper_documents = documents_by_paper.get(paper_id, [])
        if not paper_documents:
            return _technical_block(
                run_id,
                paper_id,
                candidate_id,
                "source_parse_failure",
                "No parsed paper or supplementary document is available.",
            )
        try:
            paper_info = _paper_info(
                paper_id,
                paper_documents,
                metadata=paper_metadata_by_paper.get(paper_id),
                paper_records=[stage02_by_paper.get(paper_id) or {}],
            )
            snapshot = _prepare_input_snapshot(
                stage_root=stage_root,
                paper_id=paper_id,
                candidates=paper_candidates,
                stage02=stage02_by_paper.get(paper_id),
                stage03=stage03_by_paper.get(paper_id),
                stage04=stage04_by_paper[paper_id],
                documents=paper_documents,
                config=config,
                run_id=run_id,
            )
            receipt = None
            audit = None
            agent_workspace = None
            last_agent_error: AgentExecutionError | None = None
            previous_workspace: Path | None = None
            max_attempts = max(1, int(config.get("max_attempts", 3)))
            for attempt_index in range(1, max_attempts + 1):
                try:
                    receipt, audit, agent_workspace = _run_synthesis_agent(
                        harness=harness,
                        stage_root=stage_root,
                        paper_id=paper_id,
                        snapshot=snapshot,
                        config=config,
                        attempt_index=attempt_index,
                        previous_workspace=previous_workspace,
                        previous_result=(last_agent_error.result if last_agent_error else None),
                    )
                    last_agent_error = None
                    break
                except AgentExecutionError as exc:
                    if exc.result is not None:
                        exc.result.failure_class = exc.failure_class
                        if not exc.result.error or exc.result.error.get("error_type") != exc.failure_class:
                            exc.result.error = {"error_type": exc.failure_class, "message": str(exc)[:4000]}
                    last_agent_error = exc
                    previous_workspace = (
                        Path(exc.result.workspace)
                        if exc.result and exc.result.workspace
                        else previous_workspace
                    )
                    if not exc.retryable or attempt_index >= max_attempts:
                        raise
                except (
                    FileNotFoundError,
                    OSError,
                    ValueError,
                    json.JSONDecodeError,
                    jsonschema.ValidationError,
                ) as exc:
                    # Contract parsing/validation failures are technical Agent
                    # failures.  Retry the same immutable snapshot, never a
                    # newly discovered paper or a modified input.
                    wrapped = AgentExecutionError(
                        f"Stage06 Agent contract processing failed: {type(exc).__name__}: {exc}",
                        failure_class="invalid_agent_output",
                        retryable=True,
                    )
                    last_agent_error = wrapped
                    if attempt_index >= max_attempts:
                        raise wrapped from exc
            if last_agent_error is not None or receipt is None or agent_workspace is None:
                raise AgentExecutionError(
                    "Stage06 Agent exhausted its retry budget",
                    failure_class="agent_retry_exhausted",
                    retryable=False,
                    result=last_agent_error.result if last_agent_error else None,
                )
            outputs = agent_workspace / "outputs"
            review = read_json(outputs / "workflow_review.json")
            receipt_decision = receipt.get("decision")
            review_decision = review.get("decision")

            # The external Gate is authoritative for both candidate-ready and
            # scientific-rejection envelopes.  A rejection is a normal
            # terminal outcome, but it must still have a real Agent-written
            # receipt and a passing self-check; the orchestrator never creates
            # or repairs that receipt.
            gate_report = run_shared_phase_gate(
                "synthesis",
                outputs,
                mode=mode,
                require_self_check=True,
                require_receipt=True,
                source_evidence_index_path=snapshot["root"] / "evidence_index.json",
            )
            external_report = {
                **gate_report,
                "authority": "orchestrator_external_read_only",
                "created_at": now_utc(),
            }
            if gate_report.get("paper_id") != paper_id:
                external_report["status"] = "failed"
                external_report["findings"] = sorted(
                    set(external_report.get("findings") or []) | {"paper_id_mismatch"}
                )
            write_json(agent_workspace / "external_phase_gate_report.json", external_report)
            if external_report["status"] != "passed":
                _persist_agent_workspace(agent_workspace, stage_root, paper_id)
                return _technical_block(
                    run_id,
                    paper_id,
                    candidate_id,
                    "invalid_synthesis_contract",
                    "; ".join(external_report["findings"]),
                    agent_run=audit,
                    gate_report=external_report,
                )
            if receipt.get("output_manifest_sha256") != external_report.get("snapshot_sha256"):
                return _technical_block(
                    run_id,
                    paper_id,
                    candidate_id,
                    "output_manifest_mismatch",
                    "Agent receipt output_manifest_sha256 does not match the external Gate snapshot.",
                    agent_run=audit,
                    gate_report=external_report,
                )

            if receipt_decision in {"scientific_rejection", "technical_blocked"}:
                expected_review = "scientific_not_constructible" if receipt_decision == "scientific_rejection" else "technical_blocked"
                if review_decision != expected_review:
                    raise ValueError("workflow review and construction receipt decisions disagree")
                return _publish_scientific_rejection(
                    stage_root=stage_root,
                    run_id=run_id,
                    paper_id=paper_id,
                    candidate_id=candidate_id,
                    outputs=outputs,
                    snapshot=snapshot,
                    audit=audit,
                    paper_info=paper_info,
                    receipt=receipt,
                )

            if review_decision != "candidate_ready" or receipt_decision != "constructed":
                raise ValueError(
                    "candidate-ready synthesis requires matching constructed decisions"
                )
            if review.get("task_archetype") != TASK_ARCHETYPE:
                raise ValueError("workflow_review task_archetype mismatch")
            review_modes = list(review.get("release_modes") or [])
            if review_modes != [mode]:
                raise ValueError("workflow_review must declare the requested task mode")
            if list(receipt.get("release_modes") or []) != review_modes:
                raise ValueError("construction receipt release_modes do not match workflow review")

            staging = prepare_clean_directory(
                stage_root / "staging" / safe_component(paper_id) / uuid.uuid4().hex[:10]
            )
            copytree_exact(outputs, staging)
            make_writable(staging)
            write_json(staging / "paper_info.json", paper_info)
            write_json(staging / "source_manifest.json", snapshot["source_manifest"])
            write_json(
                staging / "stage06_handoff.json",
                {
                    "paper_id": paper_id,
                    "task_type": mode,
                    "task_archetype": TASK_ARCHETYPE,
                    "decision": "provisional_constructed",
                    "handoff_ready": True,
                    "source_snapshot_path": str(snapshot["root"]),
                    "snapshot_hash": snapshot["snapshot_hash"],
                    "synthesis_prompt_version": STAGE06_SYNTHESIS_PROMPT_VERSION,
                    "agent_run": audit,
                    "created_at": now_utc(),
                },
            )
            write_manifest(staging, staging / "candidate_manifest.json")
            target = stage_root / "provisional_tasks" / safe_component(paper_id)
            atomic_commit_tree(staging, target)
            return {
                **record_header(run_id=run_id, stage="stage06", paper_id=paper_id),
                "candidate_id": candidate_id,
                "paper_id": paper_id,
                "pipeline_mode": "autonomous_research",
                "task_type": mode,
                "task_archetype": TASK_ARCHETYPE,
                "processing_status": "completed",
                "decision": "provisional_constructed",
                "scientific_status": "constructed_candidate",
                "contract_status": "complete",
                "handoff_ready": True,
                "passed": False,
                "provisional": True,
                "constructed_path": str(target),
                "handoff_path": str(target),
                "source_snapshot_path": str(snapshot["root"]),
                "source_snapshot_hash": snapshot["snapshot_hash"],
                "source_snapshot_tree_hash": snapshot_sha256(snapshot["root"]),
                "gate_status": "passed",
                "gate_findings": [],
                "gate_diagnostics": gate_report["diagnostics"],
                "agent_harness": harness.name,
                "agent_model": harness.model,
                **_agent_model_fields(audit),
                "mode_generation_strategy": mode + "_with_private_references",
                "release_modes": review_modes,
            }
        except AgentExecutionError as exc:
            return _technical_block(
                run_id,
                paper_id,
                candidate_id,
                exc.failure_class,
                str(exc),
                agent_run=exc.result.audit_record() if exc.result else None,
            )
        except (
            FileNotFoundError,
            OSError,
            ValueError,
            json.JSONDecodeError,
            jsonschema.ValidationError,
        ) as exc:
            return _technical_block(
                run_id,
                paper_id,
                candidate_id,
                "synthesis_processing_error",
                f"{type(exc).__name__}: {exc}",
            )

    records = ordered_parallel_map(
        synthesize,
        sorted(candidates_by_paper.items()),
        max_workers=int(config.get("workers", 1)),
    )
    for record in records:
        record["task_type"] = mode
    write_jsonl(stage_root / "build_results.jsonl", records)
    summary = {
        **record_header(run_id=run_id, stage="stage06"),
        "implementation_version": STAGE06_IMPLEMENTATION_VERSION,
        "mode_generation_strategy": mode + "_with_private_references",
        "papers": len(records),
        "provisional_constructed": sum(
            row.get("decision") == "provisional_constructed" for row in records
        ),
        "scientific_rejection": sum(
            row.get("decision") == "scientific_rejection" for row in records
        ),
        "technical_blocked": sum(row.get("decision") == "technical_blocked" for row in records),
        "paper_ids": sorted(candidates_by_paper),
        "decisions": decision_counts(records),
        "agent_harness": harness.name,
        "agent_model": harness.model,
        "models_returned": sorted(
            {
                str(value)
                for row in records
                for value in (row.get("models_returned") or [])
                if str(value).strip()
            }
        ),
        "fallback_used": any(bool(row.get("fallback_used")) for row in records),
    }
    write_json(stage_root / "stage_summary.json", summary)
    return {"records": records, "summary": summary}


def _run_synthesis_agent(
    *,
    harness,
    stage_root: Path,
    paper_id: str,
    snapshot: dict[str, Any],
    config: dict[str, Any],
    attempt_index: int = 1,
    previous_workspace: Path | None = None,
    previous_result: Any | None = None,
) -> tuple[dict[str, Any], dict[str, Any], Path]:
    mode = config.get("task_mode", "autonomous_research")
    fingerprint = input_fingerprint(
        {
            "snapshot_hash": snapshot["snapshot_hash"],
            "prompt_version": STAGE06_SYNTHESIS_PROMPT_VERSION,
            "schema": canonical_hash(STAGE06_SYNTHESIS_SCHEMA),
            "model": harness.model,
        }
    )
    workspace = prepare_clean_directory(
        stage_root
        / "workspaces"
        / safe_component(paper_id)
        / "final_task_synthesis"
        / f"attempt-{attempt_index:02d}-{fingerprint[:8]}"
    )
    inputs = copytree_exact(snapshot["root"], workspace / "inputs")
    # Immutable snapshots retain their read-only mode through copytree. The
    # Gate is part of workspace setup, so add it to the copy before freezing
    # the complete Agent input tree again.
    make_writable(inputs)
    install_phase_gate_tool(inputs / "tools")
    install_document_query_tool(inputs / "tools")
    make_read_only(inputs)
    (workspace / "outputs").mkdir(parents=True)
    if previous_workspace is not None:
        previous_outputs = previous_workspace / "outputs"
        if previous_outputs.is_dir() and any(previous_outputs.rglob("*")):
            copytree_exact(previous_outputs, workspace / "outputs")
            make_writable(workspace / "outputs")
    recovery = agent_recovery_context(previous_result)
    # A retry caused by a stale self-check must actually revisit the two
    # control-plane files.  Without this barrier, the file-first bridge sees
    # the copied (otherwise complete) artifact tree and immediately asks the
    # Agent to replay its old receipt, so the same stale hash is returned on
    # every retry.  Scientific/task files remain immutable; only the
    # self-check and terminal receipt are required to be refreshed.
    refresh_stale_self_check = _stale_self_check_retry_required(previous_result)
    stale_self_check_instructions = ""
    if refresh_stale_self_check:
        stale_self_check_instructions = """

STALE SELF-CHECK RECOVERY (CONTROL PLANE ONLY)
The prior attempt's scientific artifact is complete, but its
`agent_self_check_report.json` contains an output-tree hash from before the
final `workflow_review.json` was written. Preserve every scientific/task file
and every scientific field byte-for-byte. Run the phase gate again only after
the final workflow review is present, overwrite `outputs/agent_self_check_report.json`
with that fresh passing report, then set only
`construction_receipt.json.output_manifest_sha256` to the fresh report's
`snapshot_sha256`. Keep `external_gate_status=pending`, reread both files, and
return the unchanged receipt object. Do not regenerate or reinterpret the
scientific review.
"""
    receipt_replay = (
        str(getattr(previous_result, "failure_class", "") or "").casefold()
        == "agent_receipt_mismatch"
        and (workspace / "outputs" / "construction_receipt.json").is_file()
    )
    terminal_schema = STAGE06_SYNTHESIS_SCHEMA
    replay_instructions = ""
    if receipt_replay:
        replay_receipt = read_json(workspace / "outputs" / "construction_receipt.json")
        jsonschema.validate(replay_receipt, STAGE06_SYNTHESIS_SCHEMA)
        terminal_schema = exact_receipt_replay_schema(replay_receipt)
        replay_instructions = f"""You are the Stage06 Builder Agent performing a same-input
terminal transport recovery for ChemScientistBench paper `{paper_id}`. The prior
Agent turn already wrote a complete, self-checked scientific artifact under
`outputs/`; do not modify, regenerate, summarize, or reinterpret any file.
Read `outputs/construction_receipt.json` once and return that complete JSON
object exactly. Preserve every key, string, array, nested value, and digest.
Do not return commentary or a Markdown fence. This is still an Agent response;
the orchestrator will reject any object that differs from the Agent-written
receipt.
"""
    recovery_suffix = (
        "\n\nRECOVERY CONTEXT\n"
        "A previous attempt used the same immutable snapshot but failed contract validation. "
        "Inspect the existing outputs once, repair the named problem, and preserve all "
        "source-backed science.\n" + recovery[:6000]
        if recovery
        else ""
    )
    tool_budget = (
        2
        if receipt_replay
        else int(config.get("recovery_max_tool_calls", 8))
        if previous_workspace is not None
        else int(config.get("max_tool_calls", 120))
    )
    finalization_reserve = (
        0 if receipt_replay else min(int(config.get("finalization_reserve", 12)), max(0, tool_budget - 1))
    )
    request = AgentRunRequest(
        phase="stage06_final_task_synthesis",
        record_id=paper_id,
        workspace=workspace,
        instructions=(
            replay_instructions
            if receipt_replay
            else final_task_synthesis_instructions(
                paper_id=paper_id,
                task_mode=mode,
                paired_task=bool(config.get("paired_task")),
                snapshot_hash=snapshot["snapshot_hash"],
                max_tool_calls=tool_budget,
            )
            + recovery_suffix
            + stale_self_check_instructions
        ),
        output_schema=terminal_schema,
        prompt_version=STAGE06_SYNTHESIS_PROMPT_VERSION,
        timeout_seconds=int(config.get("timeout_seconds", 7200)),
        metadata={
            "paper_id": paper_id,
            "input_fingerprint": fingerprint,
            "max_tool_calls": tool_budget,
            "finalization_reserve": finalization_reserve,
            "idle_timeout_seconds": float(config.get("idle_timeout_seconds", 300)),
            "first_milestone_timeout_seconds": float(
                config.get("first_milestone_timeout_seconds", config.get("timeout_seconds", 7200))
            ),
            "post_milestone_timeout_seconds": float(
                config.get("post_milestone_timeout_seconds", config.get("timeout_seconds", 7200))
            ),
            "first_milestone_files": ["workflow_review.json"],
            "activity_path": "_agent_activity.json",
            # The terminal receipt is a file-first control-plane artifact.  It
            # is intentionally not exposed through the retired structured/
            # inline compiler protocol; the bridge only observes the complete
            # output tree below.
            "file_first_artifact_path": "outputs",
            "file_first_required_files": [],
            "file_first_completion_variants": [
                {
                    "required_files": [
                        "workflow_review.json",
                        f"{mode}/task.md",
                        f"{mode}/task_info.json",
                    f"{mode}/submission_schema.json",
                        f"{mode}/submission_guide.md",
                    f"{mode}/data/inputs/system.json",
                    "evaluation/research_contract.json",
                    "paper_route.md",
                        "agent_self_check_report.json",
                        "construction_receipt.json",
                    ],
                    "selectors": [
                        {
                            "file": "construction_receipt.json",
                            "field": "decision",
                            "equals": "constructed",
                        },
                        {
                            "file": "workflow_review.json",
                            "field": "decision",
                            "equals": "candidate_ready",
                        },
                        {
                            "file": "agent_self_check_report.json",
                            "field": "status",
                            "equals": "passed",
                        },
                        {
                            "file": "construction_receipt.json",
                            "field": "external_gate_status",
                            "equals": "pending",
                        },
                    ],

                },
                {
                    "required_files": [
                        "workflow_review.json",
                        "agent_self_check_report.json",
                        "construction_receipt.json",
                    ],
                    "selectors": [
                        {
                            "file": "construction_receipt.json",
                            "field": "decision",
                            "equals": "scientific_rejection",
                        },
                        {
                            "file": "workflow_review.json",
                            "field": "decision",
                            "equals": "scientific_not_constructible",
                        },
                        {
                            "file": "agent_self_check_report.json",
                            "field": "status",
                            "equals": "passed",
                        },
                        {
                            "file": "construction_receipt.json",
                            "field": "external_gate_status",
                            "equals": "pending",
                        },
                    ],
                },
            ],
            # The first attempt starts from an empty output tree, so the
            # complete-file barrier already proves that all artifacts were
            # written in this run.  A retry may inherit a complete tree from
            # the immediately preceding attempt (for example when only the
            # final response transport failed).  Requiring every control file
            # to change on that retry makes a valid candidate impossible to
            # recover when the Agent correctly decides that no repair is
            # needed, and can trap the bridge in repeated tool turns.  The
            # immutable snapshot, complete-file check, self-check report and
            # outer read-only Gate remain authoritative; no cross-attempt tree
            # is accepted unless it is already complete and Gate-valid.
            "file_first_required_modified_files": [],
        },
    )
    # Keep repair tools available until the deterministic finalizer has bound
    # the receipt to the checked output. External validation remains mandatory.
    blocked_variant = json.loads(json.dumps(request.metadata["file_first_completion_variants"][1]))
    for selector in blocked_variant["selectors"]:
        if selector.get("field") == "decision":
            selector["equals"] = "technical_blocked"
    request.metadata["file_first_completion_variants"].append(blocked_variant)
    for variant in request.metadata["file_first_completion_variants"]:
        variant["selectors"].extend([
            {"file": "agent_self_check_report.json", "field": "receipt_finalized", "equals": True},
            {"file": "agent_self_check_report.json", "field": "phase", "equals": "synthesis"},
        ])
        variant["matches"] = [{
            "left_file": "construction_receipt.json", "left_field": "output_manifest_sha256",
            "right_file": "agent_self_check_report.json", "right_field": "snapshot_sha256",
        }]
    if refresh_stale_self_check:
        request.metadata["file_first_required_modified_files"] = [
            "agent_self_check_report.json",
            "construction_receipt.json",
        ]
    result = harness.run(request)
    response = result.response or {}
    jsonschema.validate(response, terminal_schema)
    jsonschema.validate(response, STAGE06_SYNTHESIS_SCHEMA)
    if not (workspace / "outputs" / "workflow_review.json").is_file():
        raise AgentExecutionError(
            "Synthesis Agent did not write workflow_review.json",
            failure_class="missing_agent_artifact",
            retryable=True,
            result=result,
        )
    if not (workspace / "outputs" / "agent_self_check_report.json").is_file():
        raise AgentExecutionError(
            "Synthesis Agent did not write outputs/agent_self_check_report.json",
            failure_class="missing_self_check_report",
            retryable=True,
            result=result,
        )
    receipt_path = workspace / "outputs" / "construction_receipt.json"
    if not receipt_path.is_file():
        raise AgentExecutionError(
            "Synthesis Agent did not write outputs/construction_receipt.json",
            failure_class="missing_agent_artifact",
            retryable=True,
            result=result,
        )
    receipt = read_json(receipt_path)
    jsonschema.validate(receipt, STAGE06_SYNTHESIS_SCHEMA)
    if (
        receipt.get("paper_id") != paper_id
        or receipt.get("pipeline_mode") != "autonomous_research"
        or receipt.get("task_type") != mode
    ):
        raise AgentExecutionError(
            "Stage06 receipt identity does not match the input paper",
            failure_class="receipt_identity_mismatch",
            retryable=True,
            result=result,
        )
    if receipt.get("artifact_path") != "outputs/construction_receipt.json":
        raise AgentExecutionError(
            "Stage06 receipt artifact_path is not the fixed terminal receipt",
            failure_class="receipt_path_mismatch",
            retryable=True,
            result=result,
        )
    if receipt.get("snapshot_hash") != snapshot["snapshot_hash"]:
        raise AgentExecutionError(
            "Stage06 receipt snapshot_hash does not match the immutable input",
            failure_class="snapshot_hash_mismatch",
            retryable=True,
            result=result,
        )
    if receipt.get("self_check_status") != "passed":
        raise AgentExecutionError(
            "Stage06 receipt does not attest a passing self-check",
            failure_class="self_check_not_passed",
            retryable=True,
            result=result,
        )
    if receipt.get("external_gate_status") != "pending":
        raise AgentExecutionError(
            "Stage06 Agent must leave external_gate_status=pending",
            failure_class="external_gate_status_premature",
            retryable=True,
            result=result,
        )
    if receipt.get("decision") == "constructed" and receipt.get("release_modes") != [
        mode
    ]:
        raise AgentExecutionError(
            "Constructed Stage06 receipt must release exactly autonomous_research",
            failure_class="receipt_release_modes_mismatch",
            retryable=False,
            result=result,
        )
    if receipt.get("decision") in {"scientific_rejection", "technical_blocked"} and receipt.get("release_modes") != []:
        raise AgentExecutionError(
            "Nonconstructed Stage06 receipt cannot release a task mode",
            failure_class="receipt_release_modes_mismatch",
            retryable=False,
            result=result,
        )
    post_synthesis_gate = run_shared_phase_gate(
        "synthesis",
        workspace / "outputs",
        mode=mode,
        require_self_check=True,
        require_receipt=True,
        source_evidence_index_path=snapshot["root"] / "evidence_index.json",
    )
    if post_synthesis_gate["status"] != "passed":
        # A scientific-rejection receipt is deliberately written after the
        # self-check report.  Because the receipt itself is excluded from the
        # output digest, an Agent can occasionally copy the pre-receipt digest
        # into the terminal receipt and leave only the mechanical
        # ``construction_receipt_manifest_mismatch`` finding.  This is a
        # deterministic same-input transport defect, not a scientific or
        # task-contract defect.  Repair only that control-plane digest and
        # enter the exact-receipt replay path; never alter scientific fields.
        gate_findings = set(post_synthesis_gate.get("findings") or [])
        if (
            "construction_receipt_manifest_mismatch" in gate_findings
            and receipt.get("decision") == "scientific_rejection"
            and read_json(workspace / "outputs" / "agent_self_check_report.json").get("status")
            == "passed"
        ):
            repaired_receipt = dict(receipt)
            repaired_receipt["output_manifest_sha256"] = post_synthesis_gate["snapshot_sha256"]
            write_json(receipt_path, repaired_receipt)
            repaired_gate = run_shared_phase_gate(
                "synthesis",
                workspace / "outputs",
                mode=mode,
                require_self_check=True,
                require_receipt=True,
                source_evidence_index_path=snapshot["root"] / "evidence_index.json",
            )
            if repaired_gate.get("status") == "passed":
                result.failure_class = "agent_receipt_mismatch"
                result.error = {
                    "error_type": "agent_receipt_mismatch",
                    "message": (
                        "Repaired scientific-rejection receipt digest; replay the "
                        "exact receipt object without changing scientific fields."
                    ),
                }
                raise AgentExecutionError(
                    "Scientific-rejection receipt digest repaired; exact replay required",
                    failure_class="agent_receipt_mismatch",
                    retryable=True,
                    result=result,
                )
        result.failure_class = "invalid_synthesis_contract"
        result.error = {
            "error_type": "invalid_synthesis_contract",
            "message": "; ".join(post_synthesis_gate.get("findings") or [])[:3000],
        }
        raise AgentExecutionError(
            "Synthesis Agent artifact failed the self-check/external Gate",
            failure_class="invalid_synthesis_contract",
            retryable=True,
            result=result,
        )
    if receipt != response:
        result.error = {
            "error_type": "agent_receipt_transport_difference",
            "message": (
                "Agent response differed from the schema-valid on-disk receipt; "
                "the independently Gate-valid file-first receipt was used as the "
                "authoritative control record."
            ),
        }
    response = receipt
    return receipt, result.audit_record(), workspace


def _stale_self_check_retry_required(result: Any | None) -> bool:
    """Whether a recovery Agent must refresh stale self-check control files."""

    if result is None:
        return False
    failure_class = str(getattr(result, "failure_class", "") or "").casefold()
    error = getattr(result, "error", None)
    message = str(error.get("message") or "").casefold() if isinstance(error, dict) else ""
    return (
        failure_class == "invalid_synthesis_contract" and "agent_self_check_report_stale" in message
    )


def _prepare_input_snapshot(
    *,
    stage_root: Path,
    paper_id: str,
    candidates: list[dict[str, Any]],
    stage02: dict[str, Any] | None,
    stage03: dict[str, Any] | None,
    stage04: dict[str, Any],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    run_id: str,
) -> dict[str, Any]:
    from src.stages.submission_contract import submission_contract, SUBMISSION_GUIDE
    from src.stages.task_definition import COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION
    mode = config.get("task_mode", "autonomous_research")
    external_asset_contract = {
        "status": str(stage04.get("external_assets_status") or "none_required"),
        "assets": [
            {
                key: asset.get(key)
                for key in (
                    "asset_id",
                    "role",
                    "task_defining",
                    "sha256",
                    "bytes",
                    "license_or_source",
                    "path",
                    "relative_path",
                )
                if key in asset
            }
            for asset in (stage04.get("external_assets") or [])
            if isinstance(asset, dict)
        ],
    }
    source_facts = {
        "paper_id": paper_id,
        "candidates": candidates,
        "task_mode": mode,
        "paired_task": bool(config.get("paired_task")),
        "submission_template_hash": canonical_hash({"schema": submission_contract(), "guide": SUBMISSION_GUIDE}),
        "stage02": stage02 or {},
        "stage03": stage03 or {},
        "stage04": stage04,
        "documents": [
            {
                key: row.get(key)
                for key in (
                    "document_id",
                    "document_role",
                    "file_name",
                    "sha256",
                    "source_path",
                    "normalized_markdown_path",
                    "content_blocks_path",
                    "title",
                    "doi",
                    "journal_name",
                    "publication_date",
                )
            }
            for row in documents
        ],
        "implementation_version": STAGE06_IMPLEMENTATION_VERSION,
        "prompt_version": STAGE06_SYNTHESIS_PROMPT_VERSION,
        "layout_extractor_version": LAYOUT_EXTRACTOR_VERSION,
        "snapshot_contract_version": SOURCE_ONLY_VERSION,
        "task_scope_policy": COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION,
        "digest_config": {
            "version": "source-excerpts/v2",
            "max_blocks": int(config.get("digest_max_evidence_blocks", 96)),
            "max_characters": int(config.get("digest_max_evidence_characters", 50000)),
        },
        "external_asset_contract": external_asset_contract,
        "resource_policy": {},
    }
    snapshot_hash = input_fingerprint(source_facts)
    root = stage_root / "input_snapshots" / safe_component(paper_id) / snapshot_hash[:16]
    complete = root / "snapshot_complete.json"
    if complete.is_file() and (root / "mechanism_evidence_digest.json").is_file():
        return {
            "root": root,
            "snapshot_hash": snapshot_hash,
            "source_manifest": read_json(root / "source_manifest.json"),
        }
    prepare_clean_directory(root)
    write_json(root / "submission_schema.template.json", submission_contract())
    (root / "submission_guide.template.md").write_text(SUBMISSION_GUIDE, encoding="utf-8")
    # These are the canonical names consumed by the file-first Agent. Keep the
    # Stage05 handoff separate from the private document/evidence packet. The
    # handoff contains identity/provenance only. Stage06 independently owns the
    # question, inputs, references, task instructions and evaluation.
    frozen_contract = _canonical_frozen_contract(
        paper_id=paper_id,
        candidates=candidates,
        stage02=stage02,
        stage03=stage03,
        stage04=stage04,
        documents=documents,
    )
    write_json(root / "frozen_upstream_contract.json", frozen_contract)
    write_json(
        root / "builder_payload.json",
        {
            "schema_version": "experiment-validation-stage06-builder-payload/v1",
            "paper_id": paper_id,
            "paper": canonical_paper_metadata(paper_id=paper_id, documents=documents),
            "pipeline_mode": "autonomous_research",
            "task_type": mode,
            "task_modes": list(TASK_MODES) if config.get("paired_task") else [mode],
            "task_scope_policy": COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION,
            "frozen_contract_path": "frozen_upstream_contract.json",
            "resource_policy": {},
            "public_resource_statement": "",
            "mechanism_evidence_digest_path": "mechanism_evidence_digest.json",
            "evidence_index_path": "evidence_index.json",
            "source_manifest_path": "source_manifest.json",
            "external_assets_manifest_path": "external_assets_manifest.json",
            "stage06_owned_fields": [
                "research_contract",
                "scientific_question",
                "public_inputs",
                "reference_conclusions",
                "task",
                "task_info",
                "task_markdown",
                "neutral_scientific_inputs",
                "submission_schema",
                "private_evaluation",
                "paper_route",
            ],
        },
    )
    evidence_index: list[dict[str, Any]] = []
    source_manifest: list[dict[str, Any]] = []
    for document in sorted(documents, key=lambda row: str(row.get("document_id") or "")):
        document_id = str(document.get("document_id") or uuid.uuid4().hex[:12])
        document_root = root / "documents" / safe_component(document_id)
        document_root.mkdir(parents=True)
        materials: list[dict[str, Any]] = []
        for key, name in (
            ("normalized_markdown_path", "document.md"),
            ("content_blocks_path", "content_blocks.jsonl"),
            ("layout_text_path", "layout_text.txt"),
            ("tables_path", "tables.json"),
        ):
            source_value = document.get(key)
            if not source_value:
                continue
            source = Path(str(source_value)).expanduser().resolve()
            if not source.is_file():
                continue
            target = document_root / name
            shutil.copy2(source, target)
            materials.append({"kind": key, "path": target.relative_to(root).as_posix()})
        source_value = document.get("source_path")
        layout_status = "unavailable"
        layout_error = ""
        if source_value:
            source = Path(str(source_value)).expanduser().resolve()
            if source.is_file() and source.suffix.casefold() == ".pdf":
                # The PDF/SI is private source material for the Builder and
                # Judge.  Keep a content-addressed snapshot beside the derived
                # text so a source-grounded Agent can inspect raster figures
                # and coordinate tables that extraction cannot represent.  It
                # never enters the public solver package.
                private_pdf = document_root / "source.pdf"
                shutil.copy2(source, private_pdf)
                materials.append({"kind": "private_source_pdf",
                                  "path": private_pdf.relative_to(root).as_posix(),
                                  "sha256": sha256_file(private_pdf)})
                layout_path = document_root / "layout_blocks.jsonl"
                try:
                    evidence_index.extend(private_pdf_page_evidence(private_pdf, document_id, document.get("document_role")))
                    block_count = write_layout_blocks(source, layout_path)
                except (OSError, RuntimeError, ValueError, ImportError) as exc:
                    layout_error = f"{type(exc).__name__}: {exc}"
                else:
                    layout_status = "available" if block_count else "empty"
                    if block_count:
                        evidence_index.extend(materialize_layout_evidence(
                            source, document_root, document_id, document.get("document_role")
                        ))
                        materials.append(
                            {
                                "kind": "pdf_layout_blocks",
                                "path": layout_path.relative_to(root).as_posix(),
                                "records": block_count,
                                "extractor_version": LAYOUT_EXTRACTOR_VERSION,
                            }
                        )
            elif source.is_file():
                # Recovered evidence may originate in DOCX, XLSX, structure
                # files or author code. Preserve those private originals too:
                # text transcriptions alone lose embedded figures and tables.
                private_original = document_root / ("source" + source.suffix.casefold())
                shutil.copy2(source, private_original)
                materials.append({"kind": "private_source_original",
                                  "path": private_original.relative_to(root).as_posix(),
                                  "sha256": sha256_file(private_original)})
        blocks = document_root / "content_blocks.jsonl"
        if blocks.is_file():
            for row in read_jsonl(blocks):
                evidence_id = str(row.get("evidence_id") or row.get("block_id") or "")
                if evidence_id:
                    evidence_index.append(
                        {
                            "evidence_id": evidence_id,
                            "document_id": document_id,
                            "document_role": document.get("document_role"),
                            "page": row.get("page"),
                            "section_path": row.get("section_path") or [],
                            "text": row.get("text"),
                            "source_ref": row.get("source_ref"),
                        }
                    )
        source_manifest.append(
            {
                "document_id": document_id,
                "document_role": document.get("document_role"),
                "file_name": document.get("file_name"),
                "sha256": document.get("sha256"),
                "source_document_available": bool(
                    source_value and Path(str(source_value)).expanduser().resolve().is_file()
                ),
                "materials": materials,
                "layout_status": layout_status,
                "layout_error": layout_error,
            }
        )
    external_assets_manifest = _materialize_external_assets_snapshot(
        root=root,
        stage04=stage04,
        paper_id=paper_id,
    )
    # Asset captions and nearby-text blocks are first-class source evidence in
    # Stage05.  They are not necessarily present in the parsed content-block
    # JSONL, so carry their bounded provenance into the immutable index.  This
    # lets the external Gate validate an asset-caption evidence ID without
    # exposing the original asset path to the Builder.
    mechanism_packet = stage04.get("mechanism_asset_packet")
    if isinstance(mechanism_packet, dict):
        for block in mechanism_packet.get("mechanism_evidence_blocks") or []:
            if not isinstance(block, dict):
                continue
            evidence_id = str(block.get("evidence_id") or "").strip()
            if not evidence_id or any(
                str(row.get("evidence_id") or "") == evidence_id for row in evidence_index
            ):
                continue
            evidence_index.append(
                {
                    "evidence_id": evidence_id,
                    "document_id": block.get("document_id"),
                    "document_role": block.get("document_role"),
                    "page": block.get("page"),
                    "section_path": block.get("section_path") or [],
                    "text": block.get("text"),
                    "source_ref": block.get("source_ref"),
                    "source_kind": "stage04_mechanism_asset_packet",
                }
            )
    source_manifest.append(
        {
            "document_id": "external_assets",
            "document_role": "optional_upstream_asset_context",
            "file_name": "external_assets_manifest.json",
            "sha256": sha256_file(root / "external_assets_manifest.json"),
            "source_document_available": bool(external_assets_manifest.get("assets")),
            "materials": [
                {
                    "kind": "external_assets_manifest",
                    "path": "external_assets_manifest.json",
                },
                *[
                    {
                        "kind": "external_asset",
                        "path": asset["path"],
                        "asset_id": asset["asset_id"],
                        "sha256": asset["sha256"],
                    }
                    for asset in external_assets_manifest.get("assets") or []
                    if asset.get("path")
                ],
            ],
            "layout_status": "not_applicable",
            "layout_error": "",
        }
    )
    write_json(
        root / "source_packet.json",
        {
            "schema_version": "experiment-validation-source-packet/v1",
            "paper_id": paper_id,
            "pipeline_mode": "autonomous_research",
            "task_type": mode,
            "mechanism_evidence_digest_path": "mechanism_evidence_digest.json",
            "evidence_index_path": "evidence_index.json",
            "external_assets_manifest_path": "external_assets_manifest.json",
            "external_assets_status": external_assets_manifest.get("status"),
            "external_assets": external_assets_manifest.get("assets") or [],
            "document_ids": [row["document_id"] for row in source_manifest],
            "paper_evidence_ids": sorted({row["evidence_id"] for row in evidence_index}),
            "private_source_pdfs_available": any(item["kind"] == "private_source_pdf" for row in source_manifest for item in row["materials"]),
            "private_source_originals_available": any(item["kind"] in {"private_source_pdf", "private_source_original"} for row in source_manifest for item in row["materials"]),
            "raw_source_documents_exposed_to_solver": False,
        },
    )
    if not evidence_index:
        raise FileNotFoundError(f"no evidence blocks available for {paper_id}")
    write_json(root / "evidence_index.json", evidence_index)
    write_json(
        root / "mechanism_evidence_digest.json",
        _build_mechanism_evidence_digest(
            paper_id=paper_id,
            candidates=candidates,
            stage04=stage04,
            evidence_index=evidence_index,
            max_blocks=int(config.get("digest_max_evidence_blocks", 96)),
            max_characters=int(config.get("digest_max_evidence_characters", 50000)),
        ),
    )
    write_json(root / "source_manifest.json", source_manifest)
    write_json(
        complete,
        {
            "paper_id": paper_id,
            "snapshot_hash": snapshot_hash,
            "run_id": run_id,
            "created_at": now_utc(),
        },
    )
    make_read_only(root)
    return {"root": root, "snapshot_hash": snapshot_hash, "source_manifest": source_manifest}


def _canonical_frozen_contract(
    *,
    paper_id: str,
    candidates: list[dict[str, Any]],
    stage02: dict[str, Any] | None,
    stage03: dict[str, Any] | None,
    stage04: dict[str, Any],
    documents: list[dict[str, Any]],
) -> dict[str, Any]:
    """Expose only paper identity and source integrity; never upstream model judgments.

    This allowlist also applies to historical candidates. No recursive copying of
    Stage02–05 rows, evidence selections, task proposals or toolbox plans is allowed.
    """
    del stage02, stage03, stage04
    fields = ("candidate_id", "paper_id", "stage04_packet_hash", "stage04_asset_manifest_hash",
              "evidence_packet_hash", "upstream_stage03_contract_version", "upstream_stage04_contract_version")
    return {
        "schema_version": SOURCE_ONLY_VERSION, "paper_id": paper_id,
        "pipeline_mode": "autonomous_research", "task_type": "autonomous_research",
        "task_archetype": TASK_ARCHETYPE,
        "task_design_origin": "stage06_original_sources",
        "candidates": [{k: c.get(k) for k in fields} for c in candidates],
        "documents": [{k: d.get(k) for k in ("document_id", "document_role", "file_name", "sha256")}
                      for d in documents],
        "stage06_owns": ["research_contract", "scientific_question", "public_inputs", "reference_conclusions",
                         "scoring_rules", "task", "task_info", "task_markdown"],
    }


def _collect_evidence_ids(value: Any, output: set[str] | None = None) -> set[str]:
    """Collect source evidence IDs from nested Stage05 projections."""

    output = output if output is not None else set()
    if isinstance(value, dict):
        for key, child in value.items():
            if str(key).casefold() in {"evidence_id", "evidence_ids", "text_evidence_ids"}:
                if isinstance(child, list):
                    output.update(str(item) for item in child if str(item).strip())
                elif isinstance(child, str) and child.strip():
                    output.add(child)
            _collect_evidence_ids(child, output)
    elif isinstance(value, list):
        for child in value:
            _collect_evidence_ids(child, output)
    return output



def _build_mechanism_evidence_digest(
    *,
    paper_id: str,
    candidates: list[dict[str, Any]],
    stage04: dict[str, Any],
    evidence_index: list[dict[str, Any]],
    max_blocks: int,
    max_characters: int,
) -> dict[str, Any]:
    """Present direct source excerpts, never promote a screening model to author.

    No upstream screening selection is used. Source-based search cues provide
    navigation only; all original evidence remains available in the full index.
    The limit applies to the entire serialized digest, including metadata.
    """
    del stage04, candidates
    budget = max(1500, max_characters)
    hints = set()
    indexed = {str(row.get("evidence_id")): row for row in evidence_index if row.get("evidence_id")}
    cue = re.compile(r"(?:comput|DFT|barrier|energy|selectiv|mechanism|molecular dynamics|free energy|band structure|phonon|docking|polymer|simulation|excited state|machine learning)", re.I)
    ranked = sorted(indexed.values(), key=lambda row: (
        0 if row.get("source_asset") else
        1 if cue.search(str(row.get("text") or "")) and row.get("document_role") == "main_paper" else
        2 if row["evidence_id"] in hints else 3,
        str(row["evidence_id"]),
    ))
    selected = [row for row in ranked if row["evidence_id"] in hints or cue.search(str(row.get("text") or ""))]
    result = {
        "schema_version": "experiment-validation-mechanism-evidence-digest/v2-direct-sources",
        "paper_id": paper_id,
        "task_archetype": TASK_ARCHETYPE,
        "authority": "Direct original-source excerpts only; independently read the complete article and SI.",
        "reading_rule": "Verify focal mechanism and every numerical anchor against full source rows. Caption text does not transcribe arrows. Do not infer attack sites, intermediates or rate-limiting steps from electronic design rationale.",
        "availability_rule": "Omitted/truncated here does not mean unreported in the paper. Query the full index and layout. Referenced source_asset pages preserve diagram evidence; text-only readers must not claim to have visually verified them.",
        "evidence": [],
        "evidence_selection": {
            "indexed_count": len(indexed), "hint_count": len(hints),
            "missing_hint_count": len(hints - indexed.keys()),
            "eligible_count": len(selected), "included_count": 0,
            "omitted_count": len(selected), "text_truncated_count": 0,
            "max_blocks": max_blocks, "max_characters": budget,
        },
    }
    stats = result["evidence_selection"]
    for row in selected:
        if len(result["evidence"]) >= max(1, max_blocks):
            break
        view = {key: row.get(key) for key in (
            "evidence_id", "document_id", "document_role", "page", "source_ref", "source_kind"
        )}
        source_text = str(row.get("text") or "")
        view["text"] = source_text[:2400]
        view["text_truncated"] = len(source_text) > 2400
        if row.get("source_asset"):
            view["source_asset"] = row["source_asset"]
            view["figure_interpretation"] = "not_transcribed"
        result["evidence"].append(view)
        stats["included_count"] += 1
        stats["omitted_count"] -= 1
        stats["text_truncated_count"] += int(view["text_truncated"])
        if len(json.dumps(result, ensure_ascii=False, indent=2)) > budget:
            result["evidence"].pop()
            stats["included_count"] -= 1
            stats["omitted_count"] += 1
            stats["text_truncated_count"] -= int(view["text_truncated"])
            continue
    return result


def _materialize_external_assets_snapshot(
    *,
    root: Path,
    stage04: dict[str, Any],
    paper_id: str,
) -> dict[str, Any]:
    """Record optional upstream assets in the immutable Stage06 snapshot.

    Stage04/selection rows may contain absolute source paths.  Those paths are
    control-plane metadata and must never be handed to the Agent as an
    executable dependency.  The Agent receives only snapshot-relative paths,
    source hashes, roles and task-defining flags. Missing declared files are
    recorded as unresolved context; they never prevent construction because
    Stage05 is a screening stage.
    """

    status = str(stage04.get("external_assets_status") or "none_required").strip()
    if status not in {"none_required", "frozen", "unresolved"}:
        status = "unresolved"
    assets = stage04.get("external_assets") or []
    if not isinstance(assets, list):
        raise ValueError(f"external asset contract is not a list for {paper_id}")
    destination_root = root / "external_assets"
    destination_root.mkdir(parents=True, exist_ok=True)
    materialized: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for index, asset in enumerate(assets):
        if not isinstance(asset, dict):
            raise ValueError(f"external asset {index} is not an object for {paper_id}")
        asset_id = str(asset.get("asset_id") or f"asset-{index + 1:03d}").strip()
        if not asset_id or asset_id in seen_ids:
            raise ValueError(f"external asset id is missing or duplicated for {paper_id}")
        seen_ids.add(asset_id)
        source_value = asset.get("path") or asset.get("source_path")
        source = Path(str(source_value)).expanduser().resolve() if source_value else None
        if source is None or not source.is_file():
            materialized.append(
                {
                    "asset_id": asset_id,
                    "role": str(asset.get("role") or "upstream_context_asset"),
                    "task_defining": False,
                    "status": "unavailable",
                    "path": None,
                    "sha256": str(asset.get("sha256") or ""),
                    "bytes": None,
                    "license_or_source": str(asset.get("license_or_source") or ""),
                }
            )
            status = "unresolved"
            continue
        suffix = source.suffix.casefold()
        destination = destination_root / f"{safe_component(asset_id)}{suffix}"
        shutil.copy2(source, destination)
        digest = sha256_file(destination)
        declared_hash = str(asset.get("sha256") or "").strip()
        if declared_hash and declared_hash != digest:
            raise ValueError(f"external asset hash mismatch for {paper_id}: {asset_id}")
        materialized.append(
            {
                "asset_id": asset_id,
                "role": str(asset.get("role") or "task_defining_external_asset"),
                "task_defining": bool(asset.get("task_defining", True)),
                "path": destination.relative_to(root).as_posix(),
                "sha256": digest,
                "bytes": destination.stat().st_size,
                "license_or_source": str(asset.get("license_or_source") or ""),
            }
        )
    if status == "none_required" and materialized:
        status = "frozen"
    manifest = {
        "schema_version": "experiment-validation-stage06-external-assets/v1",
        "paper_id": paper_id,
        "status": status,
        "assets": materialized,
    }
    write_json(root / "external_assets_manifest.json", manifest)
    return manifest


def _paper_info(
    paper_id: str,
    documents: list[dict[str, Any]],
    *,
    metadata: dict[str, Any] | None = None,
    paper_records: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    canonical = metadata or canonical_paper_metadata(
        paper_id=paper_id,
        paper_records=paper_records or [],
        documents=documents,
    )
    return {
        **canonical,
        "documents": [
            {
                "document_id": row.get("document_id"),
                "document_type": row.get("document_role"),
                "original_filename": row.get("file_name"),
                "sha256": row.get("sha256"),
                "source_path": row.get("source_path"),
            }
            for row in documents
        ],
    }


def _publish_scientific_rejection(
    *,
    stage_root: Path,
    run_id: str,
    paper_id: str,
    candidate_id: str,
    outputs: Path,
    snapshot: dict[str, Any],
    audit: dict[str, Any],
    paper_info: dict[str, Any],
    receipt: dict[str, Any],
) -> dict[str, Any]:
    staging = prepare_clean_directory(
        stage_root / "staging" / safe_component(paper_id) / f"rejected-{uuid.uuid4().hex[:8]}"
    )
    copytree_exact(outputs, staging)
    make_writable(staging)
    # A scientific rejection is a terminal receipt, not a candidate handoff.
    # Do not append post-Gate metadata here: ``paper_info.json`` would change
    # the output-tree digest after the Agent self-check and make the persisted
    # rejection artifact fail the same synthesis Gate that already passed.
    technical = receipt["decision"] == "technical_blocked"
    target = stage_root / ("technical_blocks" if technical else "provisional_rejections") / safe_component(paper_id)
    atomic_commit_tree(staging, target)
    terminal = receipt
    return {
        **record_header(run_id=run_id, stage="stage06", paper_id=paper_id),
        "candidate_id": candidate_id,
        "paper_id": paper_id,
        "pipeline_mode": "autonomous_research",
        "task_type": receipt.get("task_type", "autonomous_research"),
        "processing_status": "failed" if technical else "completed",
        "decision": receipt["decision"],
        "scientific_status": "not_evaluated" if technical else "scientific_not_constructible",
        "contract_status": "not_applicable",
        "handoff_ready": False,
        "passed": False,
        "retryable": False,
        "failure_code": terminal.get("failure_code"),
        "failure_class": terminal.get("failure_code") if technical else None,
        "failure_reasons": terminal.get("failure_reasons") or [],
        "constructed_path": str(target),
        "source_snapshot_path": str(snapshot["root"]),
        "source_snapshot_hash": snapshot["snapshot_hash"],
        "source_snapshot_tree_hash": snapshot_sha256(snapshot["root"]),
        "agent_run": audit,
        **_agent_model_fields(audit),
        "gate_status": "passed",
    }


def _persist_agent_workspace(workspace: Path, stage_root: Path, paper_id: str) -> None:
    target = stage_root / "phase_artifacts" / safe_component(paper_id) / "final_task_synthesis"
    if target.exists():
        shutil.rmtree(target)
    copytree_exact(workspace, target)


def _technical_block(
    run_id: str,
    paper_id: str,
    candidate_id: str,
    failure_class: str,
    message: str,
    *,
    agent_run: dict[str, Any] | None = None,
    gate_report: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        **record_header(run_id=run_id, stage="stage06", paper_id=paper_id),
        "candidate_id": candidate_id,
        "paper_id": paper_id,
        "pipeline_mode": "autonomous_research",
        "task_type": "autonomous_research",
        "release_modes": [],
        "processing_status": "failed",
        "decision": "technical_blocked",
        "handoff_ready": False,
        "passed": False,
        "retryable": False,
        "failure_class": failure_class,
        "error": {"error_type": failure_class, "message": message[:4000]},
        "agent_run": agent_run,
        **_agent_model_fields(agent_run),
        "gate_report": gate_report or {},
    }


def _agent_model_fields(agent_run: dict[str, Any] | None) -> dict[str, Any]:
    """Expose only model/fallback metadata needed for the run audit."""

    usage = agent_run.get("usage") if isinstance(agent_run, dict) else None
    usage = usage if isinstance(usage, dict) else {}
    return {
        "model_returned": usage.get("model_returned"),
        "models_returned": usage.get("models_returned") or [],
        "fallback_used": bool(usage.get("fallback_used")),
    }
