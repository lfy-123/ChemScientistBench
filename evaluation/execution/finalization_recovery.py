"""Recover a completed native handoff without restarting the research."""
from __future__ import annotations

import json
import os
import signal
import socket
import time
from datetime import datetime, timezone
from pathlib import Path
from chemistry_toolbox.src.research_time import snapshot as time_snapshot

from chemistry_toolbox.mcp.execution_store import ExecutionStore
from chemistry_toolbox.src.execution_states import TERMINAL_STATES
from chemistry_toolbox.src.recovery_io import atomic_json, file_hash, process_identity, signal_identity
from .codex_history import session_home, session_rollout
from .output_contract import validate_saved_submission
from .recovery import ControllerLock, RunRecoveryError, write_run_manifest
from ..contracts.task_package import task_mode_directory


def _prepare(workspace, store, *, require_terminal=True):
    meta = json.loads((workspace / "_meta.json").read_text())
    manifest = store.get_record("run", "manifest", {})
    if manifest.get("agent_kind") not in {"codex", "claude"} or manifest.get("run_state") not in {
            "running", "finalizing", "suspended_infrastructure", "recovery_blocked", "failed"}:
        raise RunRecoveryError("finalization_requires_unfinished_native_handoff")
    if store.get_record("control", "current", {}).get("command") in {"pause", "cancel"}:
        raise RunRecoveryError("run_explicitly_stopped")
    live = []
    for namespace in ("controller", "agent", "manager"):
        saved = store.get_record(namespace, "identity", {})
        if not saved and namespace != "agent":
            continue  # Normal controller/dispatcher shutdown clears its identity.
        owner = {key: saved[key] for key in ("host", "boot_id", "pid", "start_ticks", "pgid") if key in saved}
        # Shared files and locally absent PIDs do not prove remote process exit.
        if owner.get("host") != socket.gethostname():
            raise RunRecoveryError(f"original_{namespace}_host_unverified: {owner.get('host')}")
        if not all(key in owner for key in ("pid", "boot_id", "start_ticks")):
            raise RunRecoveryError(f"original_{namespace}_identity_incomplete")
        if process_identity(owner.get("pid"), owner)["verified"]:
            if owner["pid"] == os.getpid():
                raise RunRecoveryError("cannot_retire_current_process")
            live.append({"role": namespace, "identity": owner})
    pending = [{"entity_id": j["entity_id"], "state": j["state"]}
               for j in store.list_jobs() if j["state"] not in TERMINAL_STATES]
    if pending and require_terminal:
        raise RunRecoveryError("jobs_not_terminal")
    frozen = store.get_record("frozen", "files", {})
    if not frozen:
        raise RunRecoveryError("frozen_inputs_missing")
    for name, digest in frozen.items():
        if file_hash(workspace / name) != digest:
            raise RunRecoveryError(f"frozen_input_modified: {name}")
    attempt = store.get_record("attempt", manifest["attempt_id"], {})
    claude = manifest["agent_kind"] == "claude"
    path = (store.directory / "attempts" / manifest["attempt_id"] / "agent.jsonl" if claude else
            session_rollout(session_home(store), manifest.get("provider_session_id"), workspace))
    completion, previous, line_number = None, None, 0
    with path.open() as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip() or (claude and not line.lstrip().startswith("{")):
                continue  # Claude stdout also contains plain diagnostic messages.
            try:
                previous = completion
                completion = json.loads(line)
            except ValueError as exc:
                raise RunRecoveryError("native_session_event_invalid") from exc
            line_number = number
    if claude:
        # -1 is the controller's unset exit status when sandbox shutdown raises.
        # A paired native final answer can prove completion despite that cleanup
        # failure; an observed nonzero CLI exit still cannot.
        cleanup_failed = (attempt.get("exit_code") == -1
                          and attempt.get("end_reason") == "infrastructure_exit"
                          and (attempt.get("cleanup_error") or {}).get("source") == "sandbox_delete")
        if (not completion or completion.get("type") != "result" or completion.get("subtype") != "success"
                or (completion.get("origin") or {}).get("kind") == "task-notification"
                or completion.get("is_error") is not False
                or not manifest.get("provider_session_id")
                or completion.get("session_id") != manifest.get("provider_session_id")
                or attempt.get("provider_session_id") not in {None, manifest.get("provider_session_id")}
                or (not cleanup_failed and (attempt.get("exit_code") not in {None, 0}
                    or attempt.get("end_reason") not in {None, "agent_completed"}))):
            raise RunRecoveryError("native_session_has_no_final_completion")
        ended = None if cleanup_failed else attempt.get("end_at")
        if not ended:
            # Sandbox cleanup can fail before the attempt's end is persisted.
            # Recover from the timestamped final answer paired with native success;
            # never invent a process exit code or use a mutable file's mtime.
            previous = previous or {}
            texts = [c.get("text", "") for c in previous.get("message", {}).get("content", [])
                     if c.get("type") == "text"]
            if (previous.get("type") != "assistant" or previous.get("session_id") != completion["session_id"]
                    or not completion.get("result") or "\n".join(texts) != completion["result"]
                    or not previous.get("timestamp")):
                raise RunRecoveryError("native_session_has_no_final_completion")
            ended = datetime.fromisoformat(previous["timestamp"].replace("Z", "+00:00")).timestamp()
    else:
        if not completion or completion.get("type") != "event_msg" or completion.get("payload", {}).get("type") != "task_complete":
            raise RunRecoveryError("native_session_has_no_final_completion")
        ended = datetime.fromisoformat(completion["timestamp"].replace("Z", "+00:00")).timestamp()
    if ended < attempt["start_at"] or ended > datetime.now(timezone.utc).timestamp():
        raise RunRecoveryError("completion_outside_recorded_attempt_budget")
    task = task_mode_directory(store.directory / "task_snapshot", meta["task_type"]) / meta["paper_id"]
    if not task.is_dir():
        raise RunRecoveryError("original_task_snapshot_unavailable")
    validation = validate_saved_submission(workspace, task)
    result = {"status": "completed" if validation["valid"] else "failed", "applied": False,
              "submission_validation": validation, "remaining_processes": live, "pending_jobs": pending,
              "automatic_restart": False,
              "completion_source": {"path": str(path), "line": line_number,
                                    "timestamp": datetime.fromtimestamp(ended, timezone.utc).isoformat(), "sha256": file_hash(path)}}
    return meta, manifest, attempt, ended, result


def finalize_completed(workspace, *, apply=False, stop_completed_processes=False):
    workspace = Path(workspace).resolve()
    store = ExecutionStore.open_existing(workspace)
    if store is None:
        raise RunRecoveryError("finalization_requires_saved_control_records")
    previous = store.get_record("repair", "native_completion")
    if not previous and store.get_record("run", "manifest", {}).get("run_state") == "completed" and json.loads(
            (workspace / "_meta.json").read_text()).get("status") == "completed":
        return {"status": "completed", "applied": False, "already_finalized": True, "automatic_restart": False}
    if not previous:
        meta, manifest, attempt, ended, result = _prepare(workspace, store, require_terminal=not apply)
        if not apply:
            return result
        live = result["remaining_processes"]
        if live and not stop_completed_processes:
            raise RunRecoveryError("completed_processes_still_running; inspect preview and use --stop-completed-processes")
        if live:
            store = ExecutionStore(workspace, run_id=store.run_id)
            store.put_record("repair", "completed_process_retirement", result)
            # Retire only verified controller/CLI/dispatcher remnants. Scientific
            # processes are handled separately through JobManager cancellation.
            for owner in live:
                identity = owner["identity"]
                if process_identity(identity["pid"], identity)["verified"] and not signal_identity(identity, signal.SIGKILL):
                    raise RunRecoveryError("completed_process_retirement_failed")
            deadline = time.monotonic() + 3
            while any(process_identity(x["identity"]["pid"], x["identity"])["verified"] for x in live):
                if time.monotonic() >= deadline:
                    raise RunRecoveryError("completed_processes_not_stopped")
                time.sleep(0.05)
            result["retired_processes"] = live
            result["remaining_processes"] = []
    with ControllerLock(store.directory / "controller.lock"):
        previous = store.get_record("repair", "native_completion")
        if previous:
            meta = json.loads((workspace / "_meta.json").read_text())
            manifest = store.get_record("run", "manifest", {})
            if meta not in (previous["before_meta"], previous["after_meta"]) or manifest not in (
                    previous["before_manifest"], previous["after_manifest"]):
                raise RunRecoveryError("run_changed_since_finalization")
            updated, updated_manifest = previous["after_meta"], previous["after_manifest"]
        else:
            checked = _prepare(workspace, store, require_terminal=False)
            if checked[4]["remaining_processes"] or checked[:3] != (meta, manifest, attempt) or checked[4]["completion_source"] != result["completion_source"]:
                raise RunRecoveryError("run_changed_during_finalization")
            store = ExecutionStore(workspace, run_id=store.run_id)
            from chemistry_toolbox.mcp.job_manager import JobManager
            manager = JobManager(workspace, run_id=store.run_id)
            for job in store.list_jobs():
                if job["state"] not in TERMINAL_STATES:
                    manager.cancel_entity(job["entity_id"], job["entity_type"], reason="completed_handoff")
            deadline = time.monotonic() + 8
            while True:
                facts = manager.reconcile()
                if not facts["summary"]["active"] and not facts["summary"]["needs_reconciliation"]:
                    break
                if time.monotonic() >= deadline:
                    raise RunRecoveryError("jobs_not_terminal")
                time.sleep(.2)
            checked = _prepare(workspace, store)
            if checked[4]["completion_source"] != result["completion_source"]:
                raise RunRecoveryError("run_changed_during_finalization")
            result.update(cleaned_jobs=result["pending_jobs"], pending_jobs=[])
            from .usage_accounting import ingest_file
            from ..provenance.trace import load_tool_trace, process_metrics
            from ..provenance.execution_audit import execution_submission_audit
            path = Path(result["completion_source"]["path"])
            if manifest["agent_kind"] == "codex":
                ingest_file(store, path, session_id=manifest["provider_session_id"], max_bytes=max(1, path.stat().st_size))
            attempt_id = manifest["attempt_id"]
            finished = {**attempt, "end_at": ended, "end_reason": "agent_completed", "exit_code": attempt.get("exit_code"),
                        "completion_source": result["completion_source"], "usage_total": store.usage()}
            validation, status = result["submission_validation"], result["status"]
            updated = {**meta, **process_metrics(load_tool_trace(workspace), workspace=workspace),
                       "status": status, "termination": "agent_completed", "exit_code": attempt.get("exit_code"), "error": None,
                       "execution_reconciliation": facts,
                       "execution_submission_audit": execution_submission_audit(workspace, store),
                       "submission_validation": validation, "submission_findings": validation["errors"],
                       "required_deliverable_status": validation["checked_files"],
                       "report_exists": (workspace / "report/report.md").is_file(),
                       "usage": store.usage(), "usage_details": store.usage_details(),
                       "attempt_wall_seconds": ended - attempt["start_at"],
                       "duration_seconds": time_snapshot(store, until=ended)["used_seconds"],
                       "run_elapsed_seconds": time_snapshot(store, until=ended)["used_seconds"],
                       "attempts": [finished if key == attempt_id else value for key, value in store.records("attempt").items()],
                       "status_correction": "recorded_native_completion", "completion_source": result["completion_source"]}
            updated_manifest = {**manifest, **updated, "run_state": status, "phase": status}
            previous = {"at": datetime.now(timezone.utc).isoformat(), "before_meta": meta, "after_meta": updated,
                        "before_manifest": manifest, "after_manifest": updated_manifest, "before_attempt": attempt,
                        "before_control": store.get_record("control", "current"), "result": result}
            store.put_records([("repair", "native_completion", previous), ("attempt", attempt_id, finished)])
        if apply:
            store = ExecutionStore(workspace, run_id=store.run_id)
            store.put_records([("run", "manifest", updated_manifest),
                               ("control", "current", {"command": "finalize", "reason": "recorded_native_completion"})])
            atomic_json(workspace / "_meta.json", updated)
            write_run_manifest(workspace, updated_manifest)
            from ..provenance.results import write_workspace_results
            from .control import refresh_batch
            write_workspace_results(workspace)
            refresh_batch(workspace, store)
        return {**previous["result"], "applied": apply}
