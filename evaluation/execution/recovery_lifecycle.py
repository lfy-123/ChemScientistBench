"""RunController for persistent jobs and exact provider-session recovery."""
from __future__ import annotations

import json
import os
import queue
import sqlite3
import subprocess
import threading
import time
from datetime import datetime, timezone

from chemistry_toolbox.mcp.job_manager import JobManager, ensure_manager
from chemistry_toolbox.src.recovery_io import process_identity
from chemistry_toolbox.src.execution_states import TERMINAL_STATES

TERMINAL_SHUTDOWN_GRACE_SECONDS = 10
from .recovery import ControllerLock, RunRecoveryError, runner_store, validate_session
from .progress import LiveProgressReporter
from ..provenance.results import write_workspace_results
from ..provenance.execution_audit import execution_submission_audit
from .usage_accounting import refresh_usage, record_turn
from .provider_errors import ProviderFailure, is_encrypted_history_error, normalize_error
from .codex_history import activate_plaintext_fallback, history_metadata, session_home
from .resume_policy import configure, retry_delay, track_outage, outage_expired
from .agent_supervision import AgentSupervision
from .report_budget import prepare as prepare_reporting, due as reporting_due
from .completion_check import prepare as prepare_completion_check, append_notice as completion_check_notice
from . import completion_guard
from chemistry_toolbox.src.research_time import NATIVE_BUDGET_AGENTS, TimingUnavailable
from .timing_recovery import TimingRecovery


class _FinalizeOnly(Exception):
    pass


def record_usage(runner, event):
    if runner.agent.get("kind") in {"claude", "antigravity"}: return  # Native per-response accounting.
    if event.get("type") != "turn.completed": return
    runner._turn_sequence += 1
    event_id = event.get("turn_id") or event.get("id") or (runner.attempt_id + ":" + str(runner._turn_sequence))
    record_turn(runner_store(runner), runner._resume_session_id, event_id, event)


from .output_contract import validate_submission


def _run_attempt(runner):
    store = runner_store(runner)
    reporter = None
    history_transport = None
    attempt = None
    notice_pending = False
    started = time.time()
    exit_code, termination, error = -1, "infrastructure_exit", None
    failures = ProviderFailure()
    last_model_event = None
    timing_recovery = TimingRecovery(store)
    timing = None
    try:
        current = store.get_record("run", "manifest", {})
        if current.get("run_state") in {"completed", "failed", "cancelled", "budget_exhausted"}:
            raise RunRecoveryError("run_is_terminal")
        control = store.get_record("control", "current", {})
        if control.get("command") == "cancel":
            termination = "budget_exhausted" if control.get("reason") in {"research_time", "usage_budget"} else "cancelled"
            raise RunRecoveryError("run_cancelled")
        if control.get("command") == "pause":
            termination = "pause"
            raise RunRecoveryError("run_paused")
        if runner._stop_requested:
            termination = "cancelled"
            raise RunRecoveryError("run_cancelled")
        if current.get('timing_finalization_pending'):
            if runner._restored:
                from .recovery import verify_frozen_runner
                verify_frozen_runner(runner)
                validate_session(runner)
            attempt = store.get_record('attempt', current['attempt_id'])
            runner.attempt_id = attempt['attempt_id']
            started, exit_code, termination = attempt['start_at'], attempt['exit_code'], 'agent_completed'
            raise _FinalizeOnly()
        timing = timing_recovery.wait(runner, checkpoint=True)
        if timing is None:
            termination = 'pause' if store.get_record('control', 'current', {}).get('command') == 'pause' else 'cancelled'
            raise RunRecoveryError('run_stopped_during_timing_recovery')
        runner.remaining_run_timeout_seconds(timing=timing)
        if runner._restored:
            from .recovery import verify_frozen_runner
            verify_frozen_runner(runner, refresh_probe=runner._attempt_start_reason in {"automatic_resume", "plaintext_history_resume"})
            validate_session(runner)
        store.put_record("manager", "config", {"environment": {
            **runner._mcp_environment(),
            "CSB_GLOBAL_RESOURCE_ALLOCATION_ROOT": os.environ.get("CSB_GLOBAL_RESOURCE_ALLOCATION_ROOT", str(store.directory.parent / ("host_" + __import__('socket').gethostname())))
        }}, immutable=True)
        manager = JobManager(runner.workspace, run_id=runner.run_id)
        reconciliation = manager.reconcile()
        if reconciliation["summary"]["needs_reconciliation"]:
            raise RunRecoveryError("job_identity_requires_reconciliation")
        refresh_usage(runner, force=True)
        totals = store.usage()
        if totals["turns"] >= runner.max_turns or (runner.max_tokens and totals["input_tokens"] + totals["output_tokens"] >= runner.max_tokens):
            raise RunRecoveryError("run_usage_budget_exhausted")
        reconciliation = completion_guard.wait_for_jobs(runner, store, manager, timing_recovery, reconciliation)
        timing = timing_recovery.wait(runner)
        if timing is None:
            control = store.get_record('control', 'current', {})
            termination = ('budget_exhausted' if control.get('reason') in {'research_time', 'usage_budget'}
                           else 'pause' if control.get('command') == 'pause' else 'cancelled')
            raise RunRecoveryError('run_stopped_during_timing_recovery')
        runner.remaining_run_timeout_seconds(timing=timing)
        if runner._restored:
            runner._recovery_notice = (
                ("Continue the original research after context compaction. Reuse saved evidence and computations. "
                 if runner._attempt_start_reason == 'context_compacted' else
                 "Resume this original session and run. Query saved submissions and jobs before further work. "
                 "Infrastructure interruption does not authorize resubmission. ")
                + "\nConfirmed job summary: "
                + json.dumps(reconciliation["summary"])
                + "\nRemaining effective research time (seconds): " + str(runner.remaining_run_timeout_seconds(timing=timing)))
            if getattr(runner, "_resumed_cancelled", False):
                runner._recovery_notice += (
                    "\nThe operator explicitly reopened this cancelled run. Saved cancelled or timed-out jobs remain terminal; "
                    "inspect their artifacts before deciding whether a new computation is necessary.")
            unavailable = [{"job_id": item["entity_id"], "diagnostic": item["result_diagnostic"]}
                           for item in reconciliation["results"] if item.get("result_diagnostic")]
            if unavailable:
                runner._recovery_notice += (
                    "\nSome saved result indexes are unavailable; this does not change the recorded job outcomes. "
                    "Do not treat inaccessible evidence as validated or resubmit merely to repair an index. "
                    "Inspect the saved jobs and accessible evidence before deciding what research remains.\n"
                    + json.dumps(unavailable[:20]))
            prior = store.get_record('supervision_failure', current.get('attempt_id', ''), {})
            if prior:
                runner._recovery_notice += (
                    '\nExecution recovery reason: ' + prior['reason']
                    + '. Original computations and results were retained. Inspect saved job results and the last tool return before continuing.')
            if store.get_record("history_recovery", "active"):
                runner._recovery_notice += (
                    "\nCompatibility recovery: the provider rejected the historical encrypted reasoning. "
                    "That internal reasoning was removed from a separate copy of this same session. "
                    "Subsequent requests also omit encrypted reasoning for provider compatibility. "
                    "Readable messages, tool calls/results, files and saved jobs are retained; the original history is backed up. "
                    "Recheck relevant evidence as needed and query existing jobs before submitting anything.")
        completion_guard.append_notice(runner, store, timing)
        completion_check_notice(runner, store, timing=timing)
        prepare_reporting(runner, store, totals['turns'], timing=timing)
        ensure_manager(store)
        runner.attempt_id = f"attempt_{len(store.records('attempt')) + 1:04d}"
        attempt_directory = store.directory / "attempts" / runner.attempt_id
        runner.final_message_path = attempt_directory / "final_message.txt"
        provider_home = session_home(store)
        if runner.agent.get("kind") == "antigravity":
            from .antigravity_adapter import session_home as antigravity_home
            provider_home = antigravity_home(runner)
        elif runner.agent.get("kind") == "claude":
            from .claude_adapter import session_home as claude_home
            provider_home = claude_home(runner)
        attempt = {"attempt_id": runner.attempt_id, "start_at": started, "start_reason": runner._attempt_start_reason,
                   "recovery_source_attempt": current.get("attempt_id") if runner._restored else None,
                   "provider_session_id": runner._resume_session_id, "log_path": str(attempt_directory / "agent.jsonl"),
                   "raw_event_offset": runner.output_path.stat().st_size if runner.output_path.exists() else 0,
                   "cwd": str(runner.workspace), "provider_cli_version": runner._provider_cli_version, "startup_status": "prepared",
                   "session_store_path": str(provider_home), **history_metadata(store),
                   "failure_source": current.get("error") or current.get("last_failure")}
        runner._persist_run_manifest(run_state="running", phase="agent_running", error=None, provider_diagnostics=runner._provider_diagnostics, _attempt_record=attempt)
        attempt_directory.mkdir(parents=True, exist_ok=False)
        if runner.agent.get("kind") == "codex" and store.get_record("history_recovery", "active"):
            from .codex_history_transport import CodexHistoryTransport
            history_transport = CodexHistoryTransport(runner, store).start()
            runner._codex_history_transport = history_transport
        from .sandbox import prepare as prepare_sandbox, launch as launch_sandbox
        prepare_sandbox(runner)
        argv = runner.build_agent_argv()
        runner._write_meta("running", {"recovery_enabled": True, "agent_command": runner.command_preview()})
        reporter = LiveProgressReporter(runner.workspace, enabled=runner.live_progress, console=runner.progress_console, max_chars=runner.progress_max_chars)
        reporter.emit("ATTEMPT_START", attempt_id=runner.attempt_id, resumed=runner._restored)
        reporting = store.get_record('reporting', 'active')
        notice_start_turns = totals['turns']
        notice_pending = bool(reporting and not store.get_record('reporting', 'delivered'))
        if reporting:
            reporter.emit('REPORTING', reason=reporting.get('reason', 'responses'),
                          used=totals['turns'], remaining=runner.max_turns - totals['turns'])
        supervision = AgentSupervision(runner, store)
        runner.process = launch_sandbox(runner, argv, runner._agent_environment(), stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", bufsize=1, start_new_session=True)
        attempt.update(startup_status="started", process_started_at=time.time(), pid=runner.process.pid)
        store.put_record("attempt", runner.attempt_id, attempt)
        runner.process_group_id = runner.process.pid
        store.put_record("agent", "identity", {**process_identity(runner.process.pid), "agent_token": runner._mcp_environment()["CSB_AGENT_RUN_TOKEN"]})
        lines = queue.Queue()
        def reader():
            try:
                for line in runner.process.stdout: lines.put(line)
            finally: lines.put(None)
        thread = threading.Thread(target=reader, daemon=True)
        thread.start()
        final_event, drain_deadline = False, None
        terminal_since, terminal_cleanup = None, False
        response_limit_since = None
        with runner.output_path.open("a") as combined, (attempt_directory / "agent.jsonl").open("a") as output:
            while True:
                control = store.get_record("control", "current", {})
                refresh_usage(runner)
                from ..provenance.progress_snapshot import write_progress_snapshot
                write_progress_snapshot(runner)
                totals = store.usage()
                if notice_pending and totals['turns'] > notice_start_turns:
                    store.put_record('reporting', 'delivered', {'attempt_id': runner.attempt_id,
                        'responses': totals['turns'], 'at': time.time()})
                    reporter.emit('REPORTING_NOTICE_DELIVERED', attempt_id=runner.attempt_id)
                    notice_pending = False
                if runner._stop_requested or control.get('command') in {'pause', 'cancel'}:
                    termination = ('budget_exhausted' if control.get('reason') in {'research_time', 'usage_budget'}
                                   else 'pause' if control.get('command') == 'pause' else 'cancelled')
                    runner._terminate_process_tree()
                    break
                timing = timing_recovery.poll()
                if timing_recovery.recovered_at is not None:
                    supervision.infrastructure_recovered_at = timing_recovery.recovered_at
                expired = timing is not None and timing['remaining_seconds'] == 0
                gateway = getattr(runner, '_network_gateway', None)
                if getattr(gateway, 'compaction_requested', False):
                    termination = 'context_compaction'
                    runner._terminate_process_tree()
                    break
                blocked = getattr(gateway, 'response_limit_reached', False)
                turn_limit = totals["turns"] >= runner.max_turns or blocked
                if turn_limit and runner.agent.get("kind") in NATIVE_BUDGET_AGENTS:
                    # Counting a content block does not finish its response or tools.
                    # Refuse new requests, but let accepted work drain under supervision.
                    pending = bool((gateway and gateway.activity()['requests']) or supervision.calls)
                    response_limit_since = None if pending else response_limit_since or time.monotonic()
                    turn_limit = not pending and not final_event and (
                        blocked or time.monotonic() - response_limit_since >= TERMINAL_SHUTDOWN_GRACE_SECONDS)
                budget_used = turn_limit or (runner.max_tokens and totals["input_tokens"] + totals["output_tokens"] >= runner.max_tokens)
                if expired or budget_used or runner._stop_requested or control.get("command") in {"pause", "cancel"}:
                    termination = "budget_exhausted" if expired or budget_used else "pause" if control.get("command") == "pause" else "cancelled"
                    runner._terminate_process_tree()
                    break
                model_event = getattr(getattr(runner, '_network_gateway', None), 'model_event', None)
                if model_event and model_event != last_model_event:
                    last_model_event = model_event
                    transport_error = normalize_error(model_event['error'], source='model_gateway') if model_event.get('error') else None
                    track_outage(store, transport_error, started_at=model_event.get('started_at'),
                                 recovered=model_event.get('recovered', False), recovered_at=model_event.get('recovered_at'))
                    if transport_error and transport_error['category'] in {'quota', 'authentication', 'permission'}:
                        error = transport_error
                        runner._terminate_process_tree()
                        break
                outage = store.get_record('resume', 'state', {})
                if outage_expired(outage, store.get_record('resume', 'policy')):
                    error = {**outage['outage_error'], 'outage_limit_reached': True}
                    runner._terminate_process_tree()
                    break
                try: line = lines.get(timeout=0.2)
                except queue.Empty:
                    gateway = getattr(runner, '_network_gateway', None)
                    report_now = timing is not None and (getattr(gateway, 'reporting_requested', False) or (
                        gateway is None and reporting_due(runner, totals['turns'], timing=timing)
                        and not store.get_record('reporting', 'active')))
                    if report_now and not final_event:
                        termination = 'reporting'
                        runner._terminate_process_tree()
                        break
                    # A CLI can emit its definitive terminal event yet hang in
                    # shutdown with stdout open. Never infer failure from silence.
                    if terminal_since is not None and time.monotonic() - terminal_since >= TERMINAL_SHUTDOWN_GRACE_SECONDS and runner.process.poll() is None:
                        active = any(j["state"] not in TERMINAL_STATES for j in store.list_jobs())
                        supervision.check()
                        pending = bool(supervision.calls or (gateway and gateway.activity()['requests']))
                        if failures.final or (final_event and not active and not pending):
                            terminal_cleanup = True
                            runner._terminate_process_tree()
                            break
                    if runner.process.poll() is not None:
                        if drain_deadline is None: drain_deadline = time.time() + 1
                        if time.time() > drain_deadline:
                            runner._terminate_process_tree()
                            break
                    line = ""
                if line is None: break
                if line:
                    combined.write(line); combined.flush()
                    output.write(line); output.flush()
                    event = runner.capture_provider_event(line)
                    supervision.observe(event)
                    failures.observe(event, {"path": str(attempt_directory / "agent.jsonl"), "offset": output.tell() - len(line.encode("utf-8"))})
                    if event.get('type') in {'error', 'turn.failed'}:
                        track_outage(store, failures.latest)
                    elif event.get('type') == 'turn.completed' or (
                            event.get('type') in {'item.completed', 'item.updated'}
                            and event.get('item', {}).get('type') in {'agent_message', 'reasoning'}):
                        track_outage(store, recovered=True)
                    record_usage(runner, event)
                    if runner.agent.get("kind") == "claude" and event.get("subtype") == "error_max_turns":
                        termination = "budget_exhausted"
                    if event.get("type") in {"turn.completed", "turn.failed"}:
                        final_event = event.get("type") == "turn.completed"
                        terminal_since = time.monotonic()
                    elif event.get("type") in {"turn.started", "item.started", "item.updated", "item.completed",
                                              "assistant", "user", "tool_use", "tool_result", "tool_progress"}:
                        final_event, terminal_since = False, None
                        supervision.terminal = False
                    if runner.agent.get("kind") == "antigravity" and event:
                        reporter.handle_agent_line(json.dumps(event))
                    else:
                        reporter.handle_agent_line(line)
                    if failures.latest and failures.latest["category"] == "quota":
                        failures.final = failures.latest
                        runner._terminate_process_tree()
                        break
                if timing is not None and terminal_since is None and runner.process.poll() is None:
                    stalled = supervision.check()
                    if supervision.terminal:
                        final_event, terminal_since = True, time.monotonic()
                    if stalled:
                        control = store.get_record('control', 'current', {})
                        latest_timing = timing_recovery.poll()
                        if (runner._stop_requested or control.get('command') in {'pause', 'cancel'}
                                or latest_timing is None or latest_timing['remaining_seconds'] == 0):
                            continue
                        error = stalled
                        reporter.emit('AGENT_RECOVERY_REQUIRED', reason=stalled['code'])
                        runner._terminate_process_tree()
                        break
            os.fsync(output.fileno()); os.fsync(combined.fileno())
        try: exit_code = runner.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            runner._terminate_process_tree(force=True)
            # The launcher may still be inside runsc delete (bounded at 15s).
            exit_code = runner.process.wait(timeout=20)
        control = store.get_record("control", "current", {})
        # A terminal event can arrive between the final check and SIGTERM.
        # A successful terminal event remains authoritative even if our stop
        # interrupted the CLI's shutdown after it emitted that event.
        if error and error.get('category') == 'execution_stalled':
            while not lines.empty():
                line = lines.get_nowait()
                if line is None:
                    continue
                with runner.output_path.open('a') as output, (attempt_directory / 'agent.jsonl').open('a') as attempt_output:
                    output.write(line); attempt_output.write(line)
                event = runner.capture_provider_event(line)
                record_usage(runner, event)
                if event.get('type') == 'turn.completed':
                    final_event, terminal_cleanup, error = True, True, None
                elif event.get('type') == 'turn.failed':
                    failures.observe(event, {'path': str(attempt_directory / 'agent.jsonl')})
                    error = failures.final
        if termination in {'infrastructure_exit', 'reporting'} and control.get("command") in {"pause", "cancel"}:
            termination = "pause" if control["command"] == "pause" else "budget_exhausted" if control.get("reason") in {"research_time", "usage_budget"} else "cancelled"
        if termination == "infrastructure_exit" and (exit_code == 0 or terminal_cleanup or
                getattr(runner, '_antigravity_stale_error', False)) and final_event and not failures.final:
            termination = "agent_completed"
        if (termination == 'infrastructure_exit' and not final_event
                and getattr(getattr(runner, '_network_gateway', None), 'reporting_requested', False)):
            termination, error = 'reporting', None
        if (termination == 'infrastructure_exit' and not final_event
                and getattr(getattr(runner, '_network_gateway', None), 'response_limit_reached', False)):
            termination, error = 'budget_exhausted', None
        if termination == "infrastructure_exit":
            error = error or failures.failure(exit_code)
            error["event_ref"] = error.get("event_ref") or {"path": str(attempt_directory / "agent.jsonl")}
    except _FinalizeOnly:
        pass
    except Exception as exc:
        error = None if termination in {"pause", "cancelled"} else error or normalize_error(exc, source="controller")
        runner._terminate_process_tree()
        if runner.process and runner.process.poll() is None:
            try: runner.process.wait(timeout=5)
            except subprocess.TimeoutExpired: runner._terminate_process_tree(force=True)
        if isinstance(exc, RunRecoveryError) and termination not in {"pause", "cancelled", "budget_exhausted"}:
            termination = "budget_exhausted" if "expired" in str(exc) or "budget_exhausted" in str(exc) else "recovery_blocked"
    finally:
        try:
            from .sandbox import close as close_sandbox
            if (termination in {'infrastructure_exit', 'agent_completed'} and
                    getattr(getattr(runner, '_network_gateway', None), 'compaction_requested', False)):
                termination, error = 'context_compaction', None
            cleanup_error = close_sandbox(runner)
            if runner.process and runner.process.poll() is None:
                cleanup_error = cleanup_error or {'source': 'agent_shutdown', 'message': 'Old Agent process has not exited; recovery is blocked.'}
            if runner._stop_requested and termination in {'infrastructure_exit', 'reporting'}:
                termination, error = "cancelled", None
            if history_transport:
                history_transport.close()
                runner._codex_history_transport = None
            refresh_usage(runner, force=True)
            if notice_pending and store.usage()['turns'] > notice_start_turns:
                # Fast CLIs may flush their native response record only when exiting.
                store.put_record('reporting', 'delivered', {'attempt_id': runner.attempt_id,
                    'responses': store.usage()['turns'], 'at': time.time()})
                reporter.emit('REPORTING_NOTICE_DELIVERED', attempt_id=runner.attempt_id)
                notice_pending = False
            timing_pending = False
            try:
                timing = timing_recovery.wait(runner, checkpoint=True)
                if timing is None:
                    from chemistry_toolbox.src.research_time import snapshot
                    timing = snapshot(store, cached=True)
            except TimingUnavailable as exc:
                timing = timing_recovery.unavailable(exc)
                if termination not in {'pause', 'cancelled', 'budget_exhausted'}:
                    error = normalize_error(exc, source='accounting')
                    timing_pending = termination == 'agent_completed'
                    termination = 'timing_finalization' if timing_pending else 'infrastructure_exit'
            manager = JobManager(runner.workspace, run_id=runner.run_id)
            facts = manager.reconcile()
            submission_validation = validate_submission(runner) if termination == 'agent_completed' else None
            if termination == 'agent_completed' and getattr(runner, '_antigravity_compacting', False):
                store.put_record('antigravity', 'compaction', {'phase': 'done'})
                termination = 'context_compacted'
            if termination == 'agent_completed':
                if cleanup_error:
                    termination = 'recovery_blocked'
                elif prepare_completion_check(runner, store, timing=timing):
                    termination = 'completion_check'
                else:
                    termination = completion_guard.prepare(runner, store, submission_validation, facts, timing) or termination
            status = {"context_compaction": "suspended_infrastructure", "context_compacted": "suspended_infrastructure", "infrastructure_exit": "suspended_infrastructure", "timing_finalization": "suspended_infrastructure", "reporting": "suspended_infrastructure", "completion_check": "suspended_infrastructure", "completion_pending": "suspended_infrastructure", "completion_stalled": "suspended_infrastructure", "pause": "suspended_infrastructure", "cancelled": "cancelled",
                      "budget_exhausted": "budget_exhausted", "recovery_blocked": "recovery_blocked"}.get(termination, "finalizing")
            if termination in {"agent_completed", "cancelled", "budget_exhausted"}:
                store.put_record("control", "current", {"command": "finalize" if termination == "agent_completed" else "cancel", "reason": termination})
                ensure_manager(store)
                for job in store.list_jobs():
                    manager.cancel_entity(job["entity_id"], job["entity_type"], reason="research_time" if termination == "budget_exhausted" else "cancel")
                finish_deadline = time.time() + 8
                while time.time() < finish_deadline:
                    facts = manager.reconcile()
                    if not facts["summary"]["active"]: break
                    time.sleep(0.2)
            facts = manager.reconcile()
            # Computations may have finished during terminal job reconciliation.
            if timing.get('available') is not False and termination in {'agent_completed', 'cancelled', 'budget_exhausted'}:
                try:
                    from chemistry_toolbox.src.research_time import ledger
                    timing = ledger(store).checkpoint()
                except TimingUnavailable as exc:
                    timing = timing_recovery.unavailable(exc)
                    if termination == 'agent_completed':
                        error = normalize_error(exc, source='accounting')
                        timing_pending, termination, status = True, 'timing_finalization', 'suspended_infrastructure'
            deliverables = submission_validation["checked_files"] if submission_validation else []
            report_exists = any(v["file"] == "report/report.md" and v["satisfied"] for v in deliverables)
            submission_findings = submission_validation["errors"] if submission_validation else []
            if termination == "agent_completed":
                if facts["summary"]["needs_reconciliation"] or facts["summary"]["active"]:
                    status = "recovery_blocked"
                else:
                    status = "completed" if submission_validation["valid"] else "failed"
            if attempt:
                if attempt["startup_status"] == "prepared":
                    attempt["startup_status"] = "launch_failed"
                attempt.update(end_at=time.time(), end_reason=termination, provider_session_id=runner._resume_session_id,
                               exit_code=exit_code, usage_total=store.usage(), error=error, cleanup_error=cleanup_error, **history_metadata(store))
                store.put_record("attempt", runner.attempt_id, attempt)
            from ..provenance.trace import load_tool_trace, process_metrics
            from ..provenance.model_io import export_model_io_trace
            metrics = process_metrics(load_tool_trace(runner.workspace), workspace=runner.workspace)
            try:
                model_io = export_model_io_trace(runner.workspace)
            except Exception as exc:
                model_io = {"error": str(exc)}
            if cleanup_error:
                status = "recovery_blocked"
            metadata = {**metrics, "model_io_trace": model_io, "termination": termination, "exit_code": exit_code, "error": error, "cleanup_error": cleanup_error, "recovery_enabled": True,
                        "execution_submission_audit": execution_submission_audit(runner.workspace, store),
                        "report_exists": report_exists, "required_deliverable_status": deliverables, "submission_findings": submission_findings, "submission_validation": submission_validation, "execution_reconciliation": facts,
                        "usage": store.usage(), "usage_details": store.usage_details(), "attempts": list(store.records("attempt").values()),
                        "completion_check": store.get_record('completion_check', 'once'),
                        "completion_guard": store.get_record('completion_guard', 'pending'),
                        "recovery_count": max(0, len(store.records("attempt")) - 1),
                        "timing_finalization_pending": timing_pending,
                        "attempt_wall_seconds": round(time.time() - started, 3), "duration_seconds": timing.get('used_seconds'), "run_elapsed_seconds": timing.get('used_seconds'), "research_time": timing}
            last = error or store.get_record("run", "manifest", {}).get("last_failure")
            if last and termination == "agent_completed":
                last = {**last, "resolved_at": datetime.now(timezone.utc).isoformat()}
            metadata["last_failure"] = last
            runner._persist_run_manifest(run_state=status, phase=status, **metadata)
            runner._write_meta(status, metadata)
            write_workspace_results(runner.workspace)
            runner._finalize_evidence(status, metadata)
            if reporter: reporter.emit("ATTEMPT_END", status=status, termination=termination)
        finally:
            if reporter: reporter.close()
    return json.loads(runner.meta_path.read_text())


def _cooldown(runner, state, *, research=True):
    """Host-only wait: persist progress and honor controls without model requests."""
    from ..provenance.progress_snapshot import write_progress_snapshot
    store = runner_store(runner)
    timing_recovery = TimingRecovery(store)
    until = state["next_retry_at"]
    while time.time() < until:
        control = store.get_record("control", "current", {})
        event = getattr(runner, 'stop_event', None)
        if runner._stop_requested or (event is not None and event.is_set()) or control.get("command") in {"pause", "cancel"}:
            return False
        if research:
            try:
                timing = timing_recovery.poll()
            except TimingUnavailable:
                timing = None  # Preserve the scheduled cooldown; prechecks record the failure.
            if timing is not None and timing['remaining_seconds'] == 0:
                return False
        write_progress_snapshot(runner)
        time.sleep(min(0.5, max(0, until - time.time())))
    return True


def run_managed(runner):
    if not runner.workspace.exists():
        runner.setup_workspace()
    store = runner_store(runner)
    lock = runner._controller_lock or ControllerLock(store.directory / "controller.lock")
    if runner._controller_lock is None:
        lock.acquire()
    runner._controller_lock = lock
    store.put_record("controller", "identity", process_identity(os.getpid()))
    try:
        current = store.get_record("run", "manifest", {})
        if current.get("run_state") in {"completed", "failed", "cancelled", "budget_exhausted"}:
            raise RunRecoveryError("run_is_terminal")
        policy = configure(store, runner.resume_enabled, runner.resume_policy)
        state = store.get_record("resume", "state", {})
        if runner._restored:
            state = track_outage(store, recovered=True)  # An explicit operator resume starts a new outage window.
        if not policy["enabled"] and state.get("next_retry_at"):
            state.update(next_retry_at=None, stop_reason="disabled_by_operator")
            store.put_record("resume", "state", state)
        runner._attempt_start_reason = (current['termination'] if current.get('termination') in {'completion_check', 'completion_pending', 'context_compaction', 'context_compacted'}
                                        else "manual_resume" if runner._restored else "create")
        # An interrupted cooling interval cannot be bypassed or charged twice.
        pending = bool(policy["enabled"] and state.get("next_retry_at"))
        while True:
            if pending:
                runner._persist_run_manifest(run_state="suspended_infrastructure", phase="waiting_for_provider")
                if not _cooldown(runner, state):
                    state.update(next_retry_at=None, stop_reason="control_or_time_budget")
                    store.put_record("resume", "state", state)
                    return _run_attempt(runner)  # prechecks finalize without launching a provider
                state.update(automatic_attempts=state.get("automatic_attempts", 0) + 1, next_retry_at=None)
                store.put_record("resume", "state", state)
                pending = False
                runner._restored = True
                runner._attempt_start_reason = "automatic_resume"
            result = _run_attempt(runner)
            if result['status'] == 'suspended_infrastructure' and result.get('termination') in {'context_compaction', 'context_compacted'}:
                runner._attempt_start_reason = result['termination']
                runner._restored = True
                continue
            if not getattr(runner, "_antigravity_compacting", False):
                runner._resumed_cancelled = False
            if result['status'] == 'suspended_infrastructure' and result.get('termination') in {'reporting', 'completion_check', 'completion_pending'}:
                runner._restored = True
                runner._attempt_start_reason = result['termination']
                pending = False
                continue
            state = store.get_record('resume', 'state', {})
            if result["status"] != "suspended_infrastructure" or result.get("termination") not in {"infrastructure_exit", "timing_finalization"}:
                return result
            failure = result.get("error") or {}
            state = track_outage(store, failure)
            if (policy["enabled"] and runner.agent.get("kind") == "codex"
                    and failure.get("source") == "agent" and is_encrypted_history_error(failure)):
                try:
                    activate_plaintext_fallback(runner, failure, policy, state)
                except (RunRecoveryError, OSError, ValueError, sqlite3.Error) as exc:
                    # Preserve the API failure as well as the reason a safe copy
                    # could not be activated. Never turn this into a retry loop.
                    reason = normalize_error(exc, source="history_recovery")
                    state.update(next_retry_at=None, stop_reason=reason["message"])
                    store.put_records([("history_recovery", "error", reason), ("resume", "state", state)])
                    result.update(history_metadata(store))
                    runner._persist_run_manifest(run_state=result["status"], **history_metadata(store))
                    runner._write_meta(result["status"], result)
                    write_workspace_results(runner.workspace)
                    runner._finalize_evidence(result["status"], result)
                    return result
                runner._restored = True
                runner._attempt_start_reason = "plaintext_history_resume"
                pending = False
                continue
            delay, reason = retry_delay(result.get("error"), policy, state)
            if delay is None:
                state.update(next_retry_at=None, stop_reason=reason)
                store.put_record("resume", "state", state)
                return result
            # Refuse a retry before sleeping if no original conversation can be verified.
            try:
                validate_session(runner)
            except RunRecoveryError as exc:
                error = normalize_error(exc, source="controller")
                runner._persist_run_manifest(run_state="recovery_blocked", error=error)
                runner._write_meta("recovery_blocked", {**result, "status": "recovery_blocked", "error": error})
                return {**result, "status": "recovery_blocked", "error": error}
            # Reserve the entire scheduled delay durably. A crash or manual restart
            # never replenishes the wait budget or shortens Retry-After.
            state.update(stage="agent", next_retry_at=time.time() + delay,
                         wait_budget_used_seconds=state.get("wait_budget_used_seconds", 0) + delay,
                         stop_reason=None)
            store.put_record("resume", "state", state)
            pending = True
    finally:
        store.put_record("controller", "identity", {})
        lock.release()
        runner._controller_lock = None
        from ..provenance.progress_snapshot import write_progress_snapshot
        from chemistry_toolbox.src.research_time import close
        try:
            write_progress_snapshot(runner, force=True)
        finally:
            close(store)
