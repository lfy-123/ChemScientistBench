from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path
from typing import Any

import jsonschema

from src.agents import AgentExecutionError, AgentRunRequest, create_agent_harness
from src.agents.schemas import (
    STAGE07_SINGLE_MODE_AUDIT_SCHEMA,
)
from src.agents.workspace import (
    agent_recovery_context,
    atomic_commit_tree,
    copytree_exact,
    input_fingerprint,
    make_read_only,
    make_writable,
    prepare_clean_directory,
    write_manifest,
)
from src.contracts import (
    TASK_TYPE,
    TASK_MODES,
    TASK_ARCHETYPE,
    assert_pipeline_contract,
    canonical_hash,
    decision_counts,
    now_utc,
    read_json,
    record_header,
    safe_component,
    write_json,
    write_jsonl,
)
from src.core.concurrency import ordered_parallel_map
from src.stages.pdf_layout import install_document_query_tool
from src.stages.phase_gate import install_phase_gate_tool, snapshot_sha256
from src.stages.stage07_task_judge.package import (
    assemble_release_pair,
    preflight_release_validator,
    write_release_manifest,
)
from src.stages.stage07_task_judge.prompts import (
    STAGE07_AUDIT_PROMPT_VERSION,
    final_task_audit_instructions,
)
from src.stages.stage07_task_judge.validation import (
    APPROVED_AUDIT_DECISIONS,
    external_audit_gate,
    validate_audit_receipt,
)

STAGE07_IMPLEMENTATION_VERSION = "author-computation-stage07/v7-chemistry-scope-20261103"
STAGE07_DIRECTORY = "stage_07_task_audit"
ELIGIBLE_STAGE06_DECISIONS = {"provisional_constructed"}


def run_stage07(**kwargs):
    from src.core.stage0607_exclusions import filter_stage_rows, excluded_stage_result
    records, exclusion = filter_stage_rows(
        kwargs["build_records"], workspace=kwargs["workspace"], stage="stage07_entry",
    )
    if not records:
        return excluded_stage_result(exclusion)
    kwargs = {**kwargs, "build_records": records}
    preflight_release_validator()
    config = kwargs["config"]
    if config.get("task_mode"):
        return _run_stage07_mode(**kwargs)
    from src.stages.paired_tasks import audit_paired_tasks
    return audit_paired_tasks(kwargs)


def _run_stage07_mode(*, build_records, documents, config, model, workspace: Path, run_id: str,
                resume_workspace_by_paper=None):
    """Audit complete Stage06 pairs; never rebuild a missing or failed task."""

    del documents  # The immutable Stage06 source snapshot is the audit authority.
    config = dict(config)
    mode = config.get("task_mode", TASK_TYPE)
    if mode not in TASK_MODES:
        raise ValueError("unsupported task mode")
    assert_pipeline_contract(config, stage="Stage07")
    if str(config.get("harness") or "codex").strip().casefold() != "codex":
        raise ValueError("Stage07 autonomous_research audit requires the Codex Agent harness")
    config["harness"] = "codex"
    stage_root = workspace / STAGE07_DIRECTORY
    stage_root.mkdir(parents=True, exist_ok=True)
    release_root = Path(config.get("_release_root") or (workspace / "release"))
    release_root.mkdir(parents=True, exist_ok=True)
    eligible = [
        row
        for row in build_records
        if row.get("decision") in ELIGIBLE_STAGE06_DECISIONS and row.get("handoff_ready") is True
    ]
    harness = create_agent_harness(
        str(config.get("harness") or "codex"),
        config=config,
        model_config=dict(getattr(model, "config", {}) or {}),
        model_client=None,
    )

    def audit(record: dict[str, Any]) -> dict[str, Any]:
        paper_id = str(record.get("paper_id") or "")
        try:
            candidate = Path(str(record.get("handoff_path") or "")).expanduser().resolve()
            source = Path(str(record.get("source_snapshot_path") or "")).expanduser().resolve()
            if not candidate.is_dir() or not source.is_dir():
                return _technical_block(
                    run_id,
                    paper_id,
                    "stage06_handoff_missing",
                    "Stage07 requires the complete candidate and immutable source snapshot.",
                )
            handoff_check = _validate_stage06_handoff(
                candidate=candidate,
                source=source,
                record=record,
                paper_id=paper_id,
                mode=mode,
            )
            if handoff_check:
                return _technical_block(
                    run_id,
                    paper_id,
                    handoff_check,
                    "Stage07 received an invalid or stale Stage06 handoff.",
                )
            declared_source_tree_hash = str(record.get("source_snapshot_tree_hash") or "")
            actual_source_tree_hash = snapshot_sha256(source)
            if declared_source_tree_hash and declared_source_tree_hash != actual_source_tree_hash:
                return _technical_block(
                    run_id,
                    paper_id,
                    "source_snapshot_hash_mismatch",
                    "Stage06 source snapshot changed before Stage07 audit.",
                )
            response = None
            agent_audit = None
            agent_workspace = None
            last_agent_error: AgentExecutionError | None = None
            resume = (resume_workspace_by_paper or {}).get(paper_id)
            previous_workspace = Path(resume).resolve() if resume else None
            max_attempts = max(1, int(config.get("max_attempts", 3)))
            for attempt_index in range(1, max_attempts + 1):
                try:
                    response, agent_audit, agent_workspace = _run_audit_agent(
                        harness=harness,
                        stage_root=stage_root,
                        paper_id=paper_id,
                        candidate=candidate,
                        source=source,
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
                    wrapped = AgentExecutionError(
                        f"Stage07 Agent contract processing failed: {type(exc).__name__}: {exc}",
                        failure_class="invalid_agent_output",
                        retryable=True,
                    )
                    last_agent_error = wrapped
                    if attempt_index >= max_attempts:
                        raise wrapped from exc
            if last_agent_error is not None or response is None or agent_workspace is None:
                raise AgentExecutionError(
                    "Stage07 Agent exhausted its retry budget",
                    failure_class="agent_retry_exhausted",
                    retryable=False,
                    result=last_agent_error.result if last_agent_error else None,
                )
            artifact = validate_audit_receipt(
                response, paper_id=paper_id, workspace=agent_workspace, mode=mode
            )
            decision = str(response["audit_decision"])
            if decision == "technical_blocked":
                return _technical_block(
                    run_id,
                    paper_id,
                    "agent_audit_incomplete",
                    str(response.get("summary") or "The audit Agent could not complete its work."),
                    agent_run=agent_audit,
                )
            # Run the same external read-only Gate for every audit decision.
            # A mechanical failure is technical_blocked even when the Agent
            # attempted to describe it as a scientific rejection.
            gate = external_audit_gate(artifact, source_root=source, mode=mode)
            write_json(
                agent_workspace / "external_phase_gate_report.json",
                {**gate, "authority": "orchestrator_external_read_only", "created_at": now_utc()},
            )
            if gate["status"] != "passed":
                _persist_failed_audit(stage_root, paper_id, agent_workspace)
                return _technical_block(
                    run_id,
                    paper_id,
                    "audit_contract_mismatch",
                    "; ".join(gate["findings"]),
                    agent_run=agent_audit,
                    gate_report=gate,
                )
            if response.get("output_manifest_sha256") != gate.get("snapshot_sha256"):
                return _technical_block(
                    run_id,
                    paper_id,
                    "output_manifest_mismatch",
                    "Stage07 receipt output_manifest_sha256 does not match the external Gate snapshot.",
                    agent_run=agent_audit,
                    gate_report=gate,
                )

            if decision not in APPROVED_AUDIT_DECISIONS:
                rejection = _publish_rejection(
                    stage_root=stage_root,
                    paper_id=paper_id,
                    receipt=response,
                    agent_workspace=agent_workspace,
                )
                return {
                    **record_header(run_id=run_id, stage="stage07", paper_id=paper_id),
                    "paper_id": paper_id,
                    "pipeline_mode": "autonomous_research",
                    "task_type": mode,
                    "task_archetype": TASK_ARCHETYPE,
                    "release_modes": [],
                    "processing_status": "completed",
                    "decision": decision,
                    "passed": False,
                    "publish_ready": False,
                    "audit_path": str(rejection),
                    "repair_count": len(response.get("repairs") or []),
                    "agent_run": agent_audit,
                    "source_snapshot_hash": record.get("source_snapshot_hash"),
                    "source_snapshot_tree_hash": actual_source_tree_hash,
                    **_agent_model_fields(agent_audit),
                }

            assert artifact is not None
            audited_staging = prepare_clean_directory(
                stage_root / "staging" / safe_component(paper_id) / uuid.uuid4().hex[:8]
            )
            copytree_exact(artifact, audited_staging)
            make_writable(audited_staging)
            # The Judge receives a path-sanitized paper_info copy.  Restore
            # the orchestrator-only source pointers after the external Gate
            # so release assembly can reference the private source store without ever
            # exposing absolute filesystem paths to the Agent.
            if (candidate / "paper_info.json").is_file():
                shutil.copy2(candidate / "paper_info.json", audited_staging / "paper_info.json")
            shutil.copy2(candidate / "stage06_handoff.json", audited_staging / "stage06_handoff.json")
            write_json(audited_staging / "stage07_audit.json", response)
            write_json(audited_staging / "external_phase_gate_report.json", gate)
            if config.get("paired_task"):
                write_json(audited_staging / "paired_blind_reviews.json", {
                    "autonomous_research": read_json(agent_workspace / "final_blind_review.json"),
                    "paper_reproduction": read_json(agent_workspace / "final_paired_blind_review.json"),
                })
            write_manifest(audited_staging, audited_staging / "audit_manifest.json")
            audited = stage_root / "audited_tasks" / safe_component(paper_id)
            atomic_commit_tree(audited_staging, audited)
            if config.get("defer_publication"):
                return {
                    **record_header(run_id=run_id, stage="stage07", paper_id=paper_id),
                    "paper_id": paper_id, "task_type": mode, "pipeline_mode": TASK_TYPE,
                    "task_archetype": TASK_ARCHETYPE, "decision": decision,
                    "scientific_audit_decision": decision, "processing_status": "completed",
                    "audit_ready": True, "publish_ready": False, "passed": False, "release_modes": [],
                    "audited_task_path": str(audited), "agent_run": agent_audit,
                    "source_snapshot_hash": record.get("source_snapshot_hash"),
                    "source_snapshot_tree_hash": actual_source_tree_hash,
                    **_agent_model_fields(agent_audit),
                }
            release = assemble_release_pair(
                pair_root=audited,
                release_root=release_root,
                paper_id=paper_id,
                release_modes=[mode],
            )
            publish_ready = release["status"] == "passed"
            return {
                **record_header(run_id=run_id, stage="stage07", paper_id=paper_id),
                "paper_id": paper_id,
                "pipeline_mode": "autonomous_research",
                "task_type": mode,
                "task_archetype": TASK_ARCHETYPE,
                "release_modes": [mode],
                "processing_status": "completed" if publish_ready else "failed",
                "decision": decision if publish_ready else "technical_blocked",
                "scientific_audit_decision": decision,
                "passed": publish_ready,
                "publish_ready": publish_ready,
                "publication_state": "approved_ready" if publish_ready else "technical_blocked",
                "failure_class": "" if publish_ready else "release_assembly_failed",
                "gate_status": gate["status"],
                "gate_findings": gate["findings"],
                "gate_diagnostics": gate["diagnostics"],
                "repair_count": len(response.get("repairs") or []),
                "audited_task_path": str(audited),
                "source_snapshot_hash": record.get("source_snapshot_hash"),
                "source_snapshot_tree_hash": actual_source_tree_hash,
                "release_report": release,
                "final_task_paths": {
                    mode: report["path"]
                    for mode, report in release.get("tasks", {}).items()
                    if report.get("status") == "passed"
                },
                "agent_run": agent_audit,
                **_agent_model_fields(agent_audit),
                "agent_harness": harness.name,
                "agent_model": harness.model,
            }
        except AgentExecutionError as exc:
            blocked = _technical_block(
                run_id,
                paper_id,
                exc.failure_class,
                str(exc),
                agent_run=exc.result.audit_record() if exc.result else None,
            )
            if exc.failure_class == "public_review_failed_after_repair":
                blocked.update(decision="rejected_scientific_unrepairable", processing_status="completed",
                               scientific_audit_decision="rejected_scientific_unrepairable",
                               publication_state="rejected_scientific_unrepairable",
                               release_modes=[], publish_ready=False, task_type=mode,
                               rejection_basis="Independent public review still failed after bounded Stage07 repairs")
            return blocked
        except (
            FileNotFoundError,
            OSError,
            ValueError,
            json.JSONDecodeError,
            jsonschema.ValidationError,
        ) as exc:
            return _technical_block(
                run_id, paper_id, "audit_processing_error", f"{type(exc).__name__}: {exc}"
            )

    records = ordered_parallel_map(audit, eligible, max_workers=int(config.get("workers", 1)))
    for record in records:
        record["task_type"] = mode
    write_jsonl(stage_root / "audit_results.jsonl", records)
    write_release_manifest(release_root=release_root, run_id=run_id, records=records)
    summary = {
        **record_header(run_id=run_id, stage="stage07"),
        "implementation_version": STAGE07_IMPLEMENTATION_VERSION,
        "papers": len(records),
        "approved": sum(row.get("decision") == "approved" for row in records),
        "approved_with_repairs": sum(
            row.get("scientific_audit_decision") == "approved_with_repairs" for row in records
        ),
        "rejected_scientific_unrepairable": sum(
            row.get("decision") == "rejected_scientific_unrepairable" for row in records
        ),
        "scientific_rejection": sum(
            row.get("decision") in {"scientific_rejection"} for row in records
        ),
        "technical_blocked": sum(row.get("decision") == "technical_blocked" for row in records),
        "mechanical_publish_blocked": sum(
            row.get("failure_class") in {"audit_contract_mismatch", "release_assembly_failed"}
            for row in records
        ),
        "publish_ready": sum(bool(row.get("publish_ready")) for row in records),
        "decisions": decision_counts(records),
        "release_path": str(release_root),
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


def _run_audit_agent(
    *,
    harness,
    stage_root: Path,
    paper_id: str,
    candidate: Path,
    source: Path,
    config: dict[str, Any],
    attempt_index: int = 1,
    previous_workspace: Path | None = None,
    previous_result: Any | None = None,
) -> tuple[dict[str, Any], dict[str, Any], Path]:
    mode = config.get("task_mode", TASK_TYPE)
    fingerprint = input_fingerprint(
        {
            "candidate": str(candidate),
            "source": str(source),
            "prompt": STAGE07_AUDIT_PROMPT_VERSION,
            "schema": canonical_hash(STAGE07_SINGLE_MODE_AUDIT_SCHEMA),
            "model": harness.model,
        }
    )
    workspace = prepare_clean_directory(
        stage_root
        / "workspaces"
        / safe_component(paper_id)
        / f"attempt-{attempt_index:02d}-{fingerprint[:8]}"
    )
    from src.stages.stage07_task_judge.blind import run_blind_review, public_file_rows
    blind_target = candidate
    if previous_workspace is not None:
        repaired = previous_workspace / "outputs" / "audited_task"
        if (repaired / mode / "task.md").is_file():
            blind_target = repaired
    blind_review = run_blind_review(harness=harness, candidate=blind_target, stage_root=stage_root,
                                   paper_id=paper_id, config=config)
    copytree_exact(candidate, workspace / "inputs" / "candidate")
    _sanitize_agent_candidate(workspace / "inputs" / "candidate")
    copytree_exact(source, workspace / "inputs" / "source")
    if previous_workspace is not None:
        for name in ("candidate", "source"):
            if snapshot_sha256(previous_workspace / "inputs" / name) != snapshot_sha256(workspace / "inputs" / name):
                raise ValueError(f"Stage07 recovery requires identical immutable {name} input")
    (workspace / "inputs" / "tools").mkdir(parents=True)
    install_phase_gate_tool(workspace / "inputs" / "tools")
    install_document_query_tool(workspace / "inputs" / "tools")
    if config.get("paired_task"):
        from src.stages.task_pair import reproduction_text
        (workspace / "inputs" / "paired_reproduction_preview.md").write_text(reproduction_text(blind_target))
    (workspace / "outputs").mkdir()
    # Seed the writable audit tree before the Agent starts.  The Agent edits
    # this copy in place; it never needs broad deletion permissions or a
    # destructive re-copy command.
    copytree_exact(candidate, workspace / "outputs" / "audited_task")
    _sanitize_agent_candidate(workspace / "outputs" / "audited_task")
    make_writable(workspace / "outputs" / "audited_task")
    if previous_workspace is not None:
        previous_audited = previous_workspace / "outputs" / "audited_task"
        if previous_audited.is_dir() and any(previous_audited.rglob("*")):
            copytree_exact(previous_audited, workspace / "outputs" / "audited_task")
            make_writable(workspace / "outputs" / "audited_task")
        previous_receipt = previous_workspace / "outputs" / "audit_receipt.json"
        if (previous_workspace / "scratch").is_dir():
            copytree_exact(previous_workspace / "scratch", workspace / "scratch")
            make_writable(workspace / "scratch")
        if previous_receipt.is_file():
            # Prior output is recovery context, not this turn's completion.
            # Keeping it in outputs starts the 180s terminal watchdog before
            # the Judge can address the current repair or changed prompt.
            (workspace / "scratch").mkdir(exist_ok=True)
            shutil.copy2(previous_receipt, workspace / "scratch" / "previous_audit_receipt.json")
    write_json(workspace / "inputs" / "blind_review.json", blind_review)
    reviewed_root = workspace / "inputs" / "candidate" / mode
    if blind_target != candidate:
        reviewed_root = workspace / "inputs" / "reviewed_public"
        for relative, _ in public_file_rows(blind_target / mode):
            target = reviewed_root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(blind_target / mode / relative, target)
    write_json(workspace / "inputs" / "solver_input_manifest.json", {
        "public_root": reviewed_root.relative_to(workspace).as_posix(),
        "public_files": [{"path": path, "sha256": digest} for path, digest
                         in public_file_rows(reviewed_root)],
        "public_tree_hash": blind_review["public_tree_hash"],
        "private_metadata": [f"inputs/candidate/{mode}/task_info.json"],
        "release_projection": "Only task.md, submission_guide.md, submission_schema.json and data/ are copied to agent_input; task_info.json stays outside agent_input.",
    })
    make_read_only(workspace / "inputs")
    source_snapshot_hash = snapshot_sha256(workspace / "inputs" / "source")
    recovery = agent_recovery_context(previous_result)
    if previous_workspace is not None and not recovery:
        recovery = ("Resume the copied audit artifacts for the identical verified input. "
                    "Inspect scratch/previous_audit_receipt.json when present and the actual changed files; otherwise the "
                    "scientific audit is incomplete and must still be performed. A prior timeout is not "
                    "scientific approval or rejection. Preserve source-verified content and finish the audit.")
    if previous_workspace is not None and (workspace / "scratch").is_dir():
        recovery += ("\nScratch contains prior working files for the same verified source/candidate. "
                     "The prior receipt, if available, is scratch/previous_audit_receipt.json. "
                     "Reuse retrieved evidence and rendered pages where useful. These files are working "
                     "notes, not authoritative evidence or a substitute for verifying scientific claims.")
    terminal_schema = STAGE07_SINGLE_MODE_AUDIT_SCHEMA
    recovery_suffix = (
        "\n\nRECOVERY CONTEXT\n"
        "A previous attempt used the same candidate and immutable source snapshot but failed "
        "contract validation. Inspect the existing audited_task once, repair only the named "
        "problem, preserving the frozen science. Public wording repairs require another blind review.\n" + recovery[:6000]
        if recovery
        else ""
    )
    tool_budget = (
        int(config.get("audit_repair_recovery_max_tool_calls", 160))
        if previous_workspace is not None
        else int(config.get("audit_repair_max_tool_calls", 120))
    )
    finalization_reserve = min(
        int(config.get("audit_repair_finalization_reserve", 16)),
        max(0, tool_budget - 1),
    )
    request = AgentRunRequest(
        phase="final_task_scientific_audit",
        record_id=paper_id,
        workspace=workspace,
        instructions=(
            final_task_audit_instructions(
                paper_id=paper_id,
                task_mode=mode,
                paired_task=bool(config.get("paired_task")),
                source_snapshot_hash=source_snapshot_hash,
                max_tool_calls=tool_budget,
            )
            + recovery_suffix
        ),
        output_schema=terminal_schema,
        prompt_version=STAGE07_AUDIT_PROMPT_VERSION,
        timeout_seconds=int(config.get("timeout_seconds", 7200)),
        metadata={
            "paper_id": paper_id,
            "input_fingerprint": fingerprint,
            "source_snapshot_hash": source_snapshot_hash,
            "max_tool_calls": tool_budget,
            "finalization_reserve": finalization_reserve,
            "idle_timeout_seconds": float(config.get("idle_timeout_seconds", 300)),
            "first_milestone_timeout_seconds": float(
                config.get("first_milestone_timeout_seconds", config.get("timeout_seconds", 7200))
            ),
            "post_milestone_timeout_seconds": float(
                config.get("post_milestone_timeout_seconds", config.get("timeout_seconds", 7200))
            ),
            "first_milestone_files": ["audit_receipt.json"],
            "activity_path": "_agent_activity.json",
            # Stage07 audits an already materialized task tree in place.  The
            # terminal receipt is part of the file-first control plane; the
            # retired structured/inline compiler protocol is not configured.
            "file_first_artifact_path": "outputs",
            "file_first_required_files": [],
            "file_first_completion_variants": [
                {
                    "required_files": [
                        "audited_task/agent_self_check_report.json",
                        "audit_receipt.json",
                    ],
                    "selectors": [
                        {
                            "file": "audit_receipt.json",
                            "field": "audit_decision",
                            "in": [
                                "approved",
                                "approved_with_repairs",
                                "rejected_scientific_unrepairable",
                                "technical_blocked",
                            ],
                        },
                        {
                            "file": "audit_receipt.json",
                            "field": "external_gate_status",
                            "equals": "pending",
                        },
                        {
                            "file": "audited_task/agent_self_check_report.json",
                            "field": "status",
                            "equals": "passed",
                        },
                    ],

                }
            ],
            # The prior receipt lives in scratch, not this completion tree.
            # No byte-change requirement: a valid unchanged task can be
            # finalized again. The external Gate still validates the binding.
            "file_first_required_modified_files": [],
        },
    )
    # Keep repair tools available until the deterministic finalizer has bound
    # the receipt to the checked output. External validation remains mandatory.
    for variant in request.metadata["file_first_completion_variants"]:
        variant["selectors"].extend([
            {"file": "audited_task/agent_self_check_report.json", "field": "receipt_finalized", "equals": True},
            {"file": "audited_task/agent_self_check_report.json", "field": "phase", "equals": "audit"},
        ])
        variant["matches"] = [{
            "left_file": "audit_receipt.json", "left_field": "output_manifest_sha256",
            "right_file": "audited_task/agent_self_check_report.json", "right_field": "snapshot_sha256",
        }]
    result = harness.run(request)
    response = result.response or {}
    jsonschema.validate(response, terminal_schema)
    jsonschema.validate(response, STAGE07_SINGLE_MODE_AUDIT_SCHEMA)
    if not (workspace / "outputs" / "audited_task" / "agent_self_check_report.json").is_file():
        raise AgentExecutionError(
            "Audit Agent did not write audited_task/agent_self_check_report.json",
            failure_class="missing_self_check_report",
            retryable=True,
            result=result,
        )
    receipt_path = workspace / "outputs" / "audit_receipt.json"
    if not receipt_path.is_file():
        raise AgentExecutionError(
            "Audit Agent did not write outputs/audit_receipt.json",
            failure_class="missing_agent_artifact",
            retryable=False,
            result=result,
        )
    receipt = read_json(receipt_path)
    jsonschema.validate(receipt, STAGE07_SINGLE_MODE_AUDIT_SCHEMA)
    if receipt.get("external_gate_status") != "pending":
        raise AgentExecutionError(
            "Stage07 Agent must leave external_gate_status=pending",
            failure_class="external_gate_status_premature",
            retryable=True,
            result=result,
        )
    # The file-first contract makes the receipt written in the Agent workspace
    # authoritative.  Codex may return a semantically equivalent JSON summary
    # whose evidence wording, repair records, or digest differs from the file
    # it just wrote.  Treating that transport-level discrepancy as a technical
    # failure used to exhaust all retries even though the audited artifact was
    # complete and independently verifiable.  Validate the on-disk receipt
    # above, then continue with that exact object; this preserves the
    # scientific/audit content and keeps response formatting from controlling
    # publication.  The final response is still schema-validated, so malformed
    # or identity-mismatched receipts cannot pass.
    if receipt != response:
        result.error = {
            "error_type": "agent_receipt_transport_difference",
            "message": (
                "Agent response differed from the schema-valid on-disk receipt; "
                "the file-first receipt was used as the authoritative control record."
            ),
        }
    response = receipt
    post_audit_gate = external_audit_gate(
        workspace / "outputs" / "audited_task", source_root=source, mode=mode
    )
    if post_audit_gate["status"] != "passed":
        result.failure_class = "audit_contract_mismatch"
        result.error = {
            "error_type": "audit_contract_mismatch",
            "message": "; ".join(post_audit_gate.get("findings") or [])[:3000],
        }
        raise AgentExecutionError(
            "Audit Agent artifact failed the self-check/external Gate",
            failure_class="audit_contract_mismatch",
            retryable=True,
            result=result,
        )
    if receipt.get("output_manifest_sha256") != post_audit_gate.get("snapshot_sha256"):
        result.failure_class = "output_manifest_mismatch"
        result.error = {
            "error_type": "output_manifest_mismatch",
            "message": (
                "audit_receipt.output_manifest_sha256 must exactly equal "
                "audited_task/agent_self_check_report.json snapshot_sha256"
            ),
        }
        raise AgentExecutionError(
            "Stage07 receipt output_manifest_sha256 does not match the audited artifact",
            failure_class="output_manifest_mismatch",
            retryable=True,
            result=result,
        )
    # Validate the semantic receipt inside the retryable Agent-attempt
    # boundary.  A malformed lineage/decision receipt should give the Agent a
    # same-input recovery attempt, not be converted directly into a terminal
    # technical block by the outer stage loop.
    if response["audit_decision"] in APPROVED_AUDIT_DECISIONS:
        from src.stages.stage07_task_judge.blind import public_tree_hash
        artifact = workspace / "outputs" / "audited_task"
        final_blind = blind_review
        if (blind_review.get("status") != "passed" or
                blind_review.get("public_tree_hash") != public_tree_hash(artifact / mode)):
            final_blind = run_blind_review(harness=harness, candidate=artifact,
                                           stage_root=stage_root, paper_id=paper_id, config=config)
        write_json(workspace / "final_blind_review.json", final_blind)
        if final_blind.get("status") != "passed":
            result.failure_class = "public_review_failed_after_repair"
            result.error = {"error_type": result.failure_class,
                            "message": "; ".join(final_blind.get("findings") or ["Public review failed"])}
            raise AgentExecutionError("Repaired public task still fails independent review",
                                      failure_class=result.failure_class, retryable=True, result=result)
        if config.get("paired_task"):
            from src.stages.paired_tasks import derive_reproduction
            peer = derive_reproduction(artifact, workspace / "paired_projection")
            paired_blind = run_blind_review(harness=harness, candidate=peer,
                stage_root=stage_root, paper_id=paper_id, config={**config, "task_mode": "paper_reproduction"})
            write_json(workspace / "final_paired_blind_review.json", paired_blind)
            if paired_blind.get("status") != "passed":
                result.failure_class = "public_review_failed_after_repair"
                result.error = {"error_type": result.failure_class,
                                "message": "Paired reproduction task: " + "; ".join(paired_blind.get("findings") or [])}
                raise AgentExecutionError("Paired task requires a shared-core Stage07 repair",
                                          failure_class=result.failure_class, retryable=True, result=result)
    try:
        validate_audit_receipt(response, paper_id=paper_id, workspace=workspace, mode=mode)
    except (
        FileNotFoundError,
        OSError,
        ValueError,
        json.JSONDecodeError,
        jsonschema.ValidationError,
    ) as exc:
        raise AgentExecutionError(
            f"Stage07 audit receipt failed contract validation: {type(exc).__name__}: {exc}",
            failure_class="invalid_agent_output",
            retryable=True,
            result=result,
        ) from exc
    return receipt, result.audit_record(), workspace


def _publish_rejection(
    *, stage_root: Path, paper_id: str, receipt: dict[str, Any], agent_workspace: Path
) -> Path:
    staging = prepare_clean_directory(
        stage_root / "staging" / safe_component(paper_id) / f"rejected-{uuid.uuid4().hex[:8]}"
    )
    write_json(staging / "audit_receipt.json", receipt)
    source = agent_workspace / "outputs" / "audited_task"
    if source.is_dir():
        copytree_exact(source, staging / "audited_candidate")
    target = stage_root / "rejections" / safe_component(paper_id)
    atomic_commit_tree(staging, target)
    return target


def _validate_stage06_handoff(
    *, candidate: Path, source: Path, record: dict[str, Any], paper_id: str, mode: str = TASK_TYPE
) -> str | None:
    """Validate the immutable Stage06 handoff before invoking the Judge Agent."""

    try:
        handoff = read_json(candidate / "stage06_handoff.json")
    except (OSError, ValueError, json.JSONDecodeError):
        return "stage06_handoff_invalid"
    if not isinstance(handoff, dict):
        return "stage06_handoff_invalid"
    if (
        handoff.get("paper_id") != paper_id
        or handoff.get("task_type") != mode
        or handoff.get("task_archetype") != TASK_ARCHETYPE
        or handoff.get("decision") != "provisional_constructed"
        or handoff.get("handoff_ready") is not True
    ):
        return "stage06_handoff_identity_mismatch"
    try:
        complete = read_json(source / "snapshot_complete.json")
    except (OSError, ValueError, json.JSONDecodeError):
        return "source_snapshot_complete_missing"
    if not isinstance(complete, dict) or complete.get("paper_id") != paper_id:
        return "source_snapshot_identity_mismatch"
    declared = str(record.get("source_snapshot_hash") or handoff.get("snapshot_hash") or "")
    if declared and complete.get("snapshot_hash") != declared:
        return "source_snapshot_hash_mismatch"
    task_info_path = candidate / mode / "task_info.json"
    try:
        task_info = read_json(task_info_path)
    except (OSError, ValueError, json.JSONDecodeError):
        return "stage06_task_info_missing"
    if (
        not isinstance(task_info, dict)
        or task_info.get("paper_id") != paper_id
        or task_info.get("task_type") != mode
    ):
        return "stage06_task_identity_mismatch"
    return None


def _persist_failed_audit(stage_root: Path, paper_id: str, workspace: Path) -> None:
    target = stage_root / "phase_artifacts" / safe_component(paper_id)
    if target.exists():
        make_writable(target)
        shutil.rmtree(target)
    copytree_exact(workspace, target)


def _technical_block(
    run_id: str,
    paper_id: str,
    failure_class: str,
    message: str,
    *,
    agent_run: dict[str, Any] | None = None,
    gate_report: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        **record_header(run_id=run_id, stage="stage07", paper_id=paper_id),
        "paper_id": paper_id,
        "pipeline_mode": "autonomous_research",
        "task_type": "autonomous_research",
        "task_archetype": TASK_ARCHETYPE,
        "release_modes": [],
        "processing_status": "failed",
        "decision": "technical_blocked",
        "passed": False,
        "publish_ready": False,
        "publication_state": "technical_blocked",
        "failure_class": failure_class,
        "error": {"error_type": failure_class, "message": message[:4000]},
        "agent_run": agent_run,
        **_agent_model_fields(agent_run),
        "gate_report": gate_report or {},
    }


def _agent_model_fields(agent_run: dict[str, Any] | None) -> dict[str, Any]:
    """Expose provider-returned model and fallback status without secrets."""

    usage = agent_run.get("usage") if isinstance(agent_run, dict) else None
    usage = usage if isinstance(usage, dict) else {}
    return {
        "model_returned": usage.get("model_returned"),
        "models_returned": usage.get("models_returned") or [],
        "fallback_used": bool(usage.get("fallback_used")),
    }


_PRIVATE_PATH_KEYS = frozenset(
    {
        "source_path",
        "source_root",
        "file_path",
        "workspace",
        "config_path",
        "asset_root",
        "source_snapshot_path",
        "stdout_path",
        "stderr_path",
        "final_message_path",
        "agent_run",
    }
)


def _sanitize_agent_candidate(root: Path) -> None:
    """Remove orchestrator-only absolute paths from the Judge's writable copy."""

    def strip(value: Any) -> Any:
        if isinstance(value, dict):
            return {
                str(key): strip(child)
                for key, child in value.items()
                if str(key) not in _PRIVATE_PATH_KEYS
            }
        if isinstance(value, list):
            return [strip(child) for child in value]
        return value

    for name in ("paper_info.json", "stage06_handoff.json"):
        path = root / name
        if not path.is_file():
            continue
        try:
            payload = read_json(path)
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        write_json(path, strip(payload))


__all__ = ["run_stage07"]
