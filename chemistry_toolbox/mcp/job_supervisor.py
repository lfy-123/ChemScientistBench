"""Standalone persistent supervisor for one chemistry execution job.

This module intentionally uses only the Python standard library.  The MCP server
starts it in a detached process group and passes a trusted, server-generated JSON
specification.  It never parses shell syntax and always launches an argv vector.
"""

from __future__ import annotations

from chemistry_toolbox.src.recovery_io import write_status_json as _atomic_json
from chemistry_toolbox.src.execution_states import TERMINAL_STATES

import json
import os
import resource
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from chemistry_toolbox.src.remote_scratch import (
    cleanup_remote_scratch,
    prepare_remote_scratch,
)

from chemistry_toolbox.mcp.execution_store import ExecutionStore


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _preexec(
    resources: dict[str, Any],
    resource_allocation: dict[str, Any],
):
    def configure() -> None:
        # Gaussian can emit multi-gigabyte ELF core images when a native
        # process aborts (for example after a filesystem write failure).  Core
        # images are not part of the scientific evidence contract: input,
        # stdout, stderr, checkpoint, status, and cancellation/recovery
        # records are retained separately.  Disable only core dumping for the
        # child process group so a crash cannot consume the user's quota and
        # prevent subsequent author-route retries.  This does not impose a
        # wall-clock limit or alter Gaussian's numerical calculation.
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        except (AttributeError, OSError, ValueError):
            # Platforms without RLIMIT_CORE (or restrictive launchers) keep
            # the prior behavior; supervision must still proceed.
            pass
        # The supervisor enforces walltime for the complete process group.
        # RLIMIT_CPU counts aggregate thread CPU time for one process and can
        # terminate a valid parallel calculation well before its walltime.
        # RLIMIT_AS is also unsuitable here because scientific executables may
        # reserve a large virtual address space while using little resident
        # memory. The parent supervisor monitors process-group RSS instead.
        allocated_cpu_ids = [
            int(item) for item in resource_allocation.get("cpu_ids") or []
        ]
        cpu_cores = resources.get("cpu_cores")
        if allocated_cpu_ids and hasattr(os, "sched_setaffinity"):
            allowed = set(os.sched_getaffinity(0))
            selected = set(allocated_cpu_ids)
            if not selected <= allowed:
                raise RuntimeError(
                    "Allocated CPU ids are outside the job affinity: "
                    f"allocated={sorted(selected)}, allowed={sorted(allowed)}"
                )
            os.sched_setaffinity(0, selected)
        elif cpu_cores is not None and hasattr(os, "sched_getaffinity"):
            allowed = sorted(os.sched_getaffinity(0))
            if allowed:
                os.sched_setaffinity(0, set(allowed[: max(1, int(cpu_cores))]))

    return configure


def _memory_limit_mb(
    resources: dict[str, Any], evaluation_budget: dict[str, Any]
) -> int | None:
    candidates = [
        int(value)
        for value in (
            resources.get("memory_mb"),
            evaluation_budget.get("memory_mb"),
        )
        if value is not None
    ]
    return min(candidates) if candidates else None


def supervise(spec_path: Path) -> int:
    specification = json.loads(spec_path.read_text(encoding="utf-8"))
    job_directory = Path(specification["job_directory"]).resolve()
    status_path = Path(specification["status_path"]).resolve()
    stdout_path = Path(specification["stdout_path"]).resolve()
    stderr_path = Path(specification["stderr_path"]).resolve()
    command = [str(item) for item in specification["command"]]
    resources = dict(specification.get("resource_limits") or {})
    resource_allocation = dict(specification.get("resource_allocation") or {})
    evaluation_budget = dict(specification.get("evaluation_resource_budget") or {})
    raw_walltime = resources.get("walltime_seconds")
    # ``None`` is an explicit evaluator policy for a native job that must be
    # allowed to finish naturally (for example a long Gaussian optimization).
    # Resource and cancellation supervision remain active in this mode.
    walltime = max(1, int(raw_walltime)) if raw_walltime is not None else None
    memory_limit_mb = _memory_limit_mb(resources, evaluation_budget)
    clock = None
    store = None
    if specification.get('recovery_managed'):
        from chemistry_toolbox.src.research_time import Activity, exhausted, snapshot as time_snapshot, flush, TimingUnavailable
        store = ExecutionStore(Path(specification['workspace']), run_id=specification['run_id'])
    started_at = _now()
    started_monotonic = time.monotonic()
    job_deadline = time.time() + walltime if walltime is not None else float("inf")
    job_deadline_at = datetime.fromtimestamp(job_deadline, timezone.utc).isoformat() if job_deadline != float("inf") else None
    child: subprocess.Popen[bytes] | None = None
    sandbox = None
    cancellation_signal: int | None = None
    cancellation_path = job_directory / "cancel_requested"
    reservation_path_raw = str(
        specification.get("distributed_reservation_path") or ""
    )
    reservation_path = Path(reservation_path_raw) if reservation_path_raw else None
    scratch_directory: Path | None = None
    last_reservation_heartbeat = 0.0
    last_activity_at, activity = 0.0, None
    last_memory_at, guest_memory_kb, peak_guest_memory_kb = 0.0, None, 0
    cpu_samples = {}
    last_state = None

    def heartbeat_reservation(*, force: bool = False) -> None:
        nonlocal last_reservation_heartbeat
        if reservation_path is None:
            return
        now = time.monotonic()
        if not force and now - last_reservation_heartbeat < 5.0:
            return
        try:
            value = json.loads(reservation_path.read_text(encoding="utf-8"))
            value["heartbeat_at"] = _now()
            value["heartbeat_unix"] = time.time()
            _atomic_json(reservation_path, value)
            last_reservation_heartbeat = now
        except (FileNotFoundError, OSError, json.JSONDecodeError):
            pass

    def status(state: str, **extra: Any) -> None:
        nonlocal last_state
        value = {
            "schema_version": 1,
            "job_id": specification["job_id"],
            "job_type": specification["job_type"],
            "status": state,
            "supervisor_pid": os.getpid(),
            "command": command,
            "job_directory": specification["relative_job_directory"],
            "stdout_path": specification["relative_stdout_path"],
            "stderr_path": specification["relative_stderr_path"],
            "resource_limits": resources,
            "resource_allocation": resource_allocation,
            "submitted_at": specification["submitted_at"],
            "started_at": started_at,
            "process_started": child is not None,
            "child_pid": child.pid if child is not None else None,
            "deadline_at": job_deadline_at,
            "metadata": specification.get("metadata") or {},
            "execution_mode": specification.get("execution_mode", "local"),
            "compute_worker_id": specification.get("compute_worker_id"),
            "scratch_isolation": os.environ.get(
                "RESEARCHCHEM_DISTRIBUTED_SCRATCH_ISOLATION"
            ),
            **extra,
        }
        _atomic_json(status_path, value)
        last_state = state
        if specification.get("recovery_managed"):
            from chemistry_toolbox.src.recovery_io import atomic_json, process_identity
            value["launch_token"] = specification["launch_token"]
            value["recovery_managed"] = True
            if state in TERMINAL_STATES:
                atomic_json(store.directory / "terminal" / (specification["job_id"] + ".json"), value)
            _atomic_json(status_path, value)
            try:
                store.record_job_state(specification["job_id"], state, wait_for_lock=False, state_payload={
                    "status": value, "supervisor_identity": process_identity(os.getpid()),
                    **({"child_identity": process_identity(extra["child_pid"])} if extra.get("child_pid") else {})})
            except Exception as exc:
                # Keep supervising the child; the trusted terminal fact above
                # can be reconciled even if SQLite was temporarily unavailable.
                print(f"execution_store_write_failed: {type(exc).__name__}: {exc}", file=sys.stderr, flush=True)

    def stop_child(sig):
        try:
            if sandbox is not None:
                sandbox.stop(force=sig == signal.SIGKILL)
            elif specification.get('recovery_managed'):
                from chemistry_toolbox.src.sandbox import stop_owned
                stop_owned(store.directory,
                           specification.get('launch_token'))
        except (subprocess.TimeoutExpired, OSError) as exc:
            print(f'sandbox_control_failed: {exc}', file=sys.stderr, flush=True)
        os.killpg(child.pid, sig)

    def stop_managed_descendants():
        if not specification.get('recovery_managed'):
            return []
        from chemistry_toolbox.src.recovery_io import token_processes, signal_identity
        def survivors():
            return [p for p in token_processes(specification['launch_token']) if p['pid'] != os.getpid()]
        for sig in (signal.SIGTERM, signal.SIGKILL):
            remaining = survivors()
            if not remaining:
                return []
            for item in remaining:
                signal_identity(item, sig)
            time.sleep(.2)
        return survivors()

    def terminate_child(sig: int) -> None:
        nonlocal cancellation_signal
        cancellation_signal = sig
        if child is not None and child.poll() is None:
            try:
                stop_child(signal.SIGTERM)
            except ProcessLookupError:
                pass

    signal.signal(signal.SIGTERM, lambda signum, _frame: terminate_child(signum))
    signal.signal(signal.SIGINT, lambda signum, _frame: terminate_child(signum))

    stdin_handle = None
    try:
        if specification.get("execution_mode") == "distributed":
            try:
                scratch_directory = prepare_remote_scratch(
                    os.environ, job_token=str(specification["job_id"])
                )
            except (OSError, ValueError) as exc:
                status(
                    "failed",
                    finished_at=_now(),
                    duration_seconds=0.0,
                    return_code=None,
                    error={"code": "remote_scratch_setup_failed", "message": str(exc)},
                )
                return 6
        heartbeat_reservation(force=True)
        remaining = time_snapshot(store, cached=True)["remaining_seconds"] if store is not None else None
        if remaining == 0:
            status("timeout", finished_at=_now(), duration_seconds=0, return_code=None,
                   error={"code": "research_time_exhausted", "message": "Effective research time exhausted before launch"})
            return 3
        if cancellation_path.is_file():
            status(
                "cancelled",
                finished_at=_now(),
                duration_seconds=0.0,
                return_code=None,
                error={"code": "cancelled", "message": "Job cancellation was requested"},
            )
            return 2
        if specification.get("stdin_path"):
            stdin_handle = Path(specification["stdin_path"]).open("rb")
        with stdout_path.open("ab", buffering=0) as stdout_handle, stderr_path.open(
            "ab", buffering=0
        ) as stderr_handle:
            try:
                launch_command = command
                if specification['job_type'] != 'predefined_action':
                    from chemistry_toolbox.src.sandbox import calculation
                    writable = [job_directory, *([scratch_directory] if scratch_directory else [])]
                    if specification['runtime'] == 'gaussian':
                        # _job_environment/prepare_remote_scratch already created
                        # this job's private directory, including operator overrides.
                        writable.append(Path(os.environ['GAUSS_SCRDIR']))
                    sandbox = calculation(command, runtime=specification['runtime'], cwd=job_directory,
                        env=os.environ, cpu_ids=resource_allocation.get('cpu_ids', []),
                        writable=writable)
                    # Supervisor records are host-owned, even when software writes beside its input.
                    config = json.loads((sandbox.directory / 'config.json').read_text())
                    for name in ('request.json', 'status.json', 'stdout.log', 'stderr.log', 'activity.json', 'supervisor_spec.json'):
                        path = job_directory / name
                        if not path.exists():
                            path.touch()
                        config['mounts'].append({'destination': str(path), 'type': 'bind', 'source': str(path),
                                                  'options': ['bind', 'ro', 'nosuid', 'nodev']})
                    sandbox._write('config.json', config)
                    launch_command = sandbox.command()
                child = subprocess.Popen(
                    launch_command,
                    cwd=job_directory,
                    stdin=stdin_handle if stdin_handle is not None else subprocess.DEVNULL,
                    stdout=stdout_handle,
                    stderr=stderr_handle,
                    env=os.environ.copy(),
                    shell=False,
                    start_new_session=True,
                    close_fds=True,
                    preexec_fn=_preexec(
                        resources, resource_allocation
                    ),
                )
            except Exception as exc:
                status(
                    "failed",
                    finished_at=_now(),
                    duration_seconds=round(time.monotonic() - started_monotonic, 6),
                    return_code=None,
                    error={"code": "process_start_failed", "message": str(exc)},
                )
                return 1
            if store is not None:
                clock = Activity(store, 'job:' + specification['job_id'], 'compute')
            status("running", child_pid=child.pid, return_code=None)
            timed_out = False
            research_exhausted = False
            memory_exceeded = False
            peak_process_group_rss_kb = 0
            while child.poll() is None:
                heartbeat_reservation()
                if clock:
                    clock.confirm()
                    # This computation alone cannot consume less than its own
                    # elapsed interval; no shared I/O is needed for this bound.
                    research_exhausted = remaining is not None and time.monotonic() - clock.origin >= remaining
                    if not research_exhausted:
                        try:
                            research_exhausted = exhausted(store)
                        except TimingUnavailable:
                            pass  # Existing work retains its independent hard limits.
                if time.monotonic() - last_activity_at >= 30:
                    last_activity_at = time.monotonic()
                    try:
                        from chemistry_toolbox.src.process_activity import process_activity
                        activity = process_activity(child.pid, (stdout_path, stderr_path), activity, tree=True)
                        _atomic_json(job_directory / "activity.json", activity)
                    except Exception:
                        pass  # Observability must never change process supervision.
                if cancellation_path.is_file() and cancellation_signal is None:
                    cancellation_signal = signal.SIGTERM
                    try:
                        stop_child(signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                if cancellation_signal is not None:
                    break
                if (walltime is not None and time.monotonic() - started_monotonic > walltime) or research_exhausted:
                    timed_out = True
                    try:
                        stop_child(signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                    break
                from chemistry_toolbox.src.process_activity import process_tree_usage
                try:
                    host_usage = process_tree_usage(child.pid)
                except OSError:
                    host_usage = None  # Missing telemetry is not a computation failure.
                process_group_rss_kb = host_usage['rss_bytes'] // 1024 if host_usage else None
                if host_usage:
                    cpu_samples.update(host_usage['process_cpu'])
                if time.monotonic() - last_memory_at >= 1:
                    from chemistry_toolbox.src.sandbox import Sandbox
                    paths = []
                    if sandbox is not None:
                        paths = [sandbox.directory]
                    elif specification.get('recovery_managed'):
                        root = store.directory
                        paths = [p.parent for p in (root / 'sandboxes' / specification['launch_token']).glob('sandbox-*/launch.json')]
                    samples = [value for path in paths if (value := Sandbox.load(path).memory_usage()) is not None]
                    guest_memory_kb = sum(samples) // 1024 if samples else None
                    peak_guest_memory_kb = max(peak_guest_memory_kb, guest_memory_kb or 0)
                    last_memory_at = time.monotonic()
                if process_group_rss_kb is not None:
                    peak_process_group_rss_kb = max(
                        peak_process_group_rss_kb, process_group_rss_kb
                    )
                    if (
                        memory_limit_mb is not None
                        and (guest_memory_kb if guest_memory_kb is not None else process_group_rss_kb) > memory_limit_mb * 1024
                    ):
                        memory_exceeded = True
                        try:
                            stop_child(signal.SIGTERM)
                        except ProcessLookupError:
                            pass
                        break
                time.sleep(0.2)
            if child.poll() is None:
                try:
                    child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    try:
                        stop_child(signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    child.wait()
            if clock:
                clock.finish()
            background_process_cleanup = "none_detected"
            if sandbox is not None:
                try:
                    deleted = sandbox.control('delete', '--force')
                    background_process_cleanup = 'sandbox_deleted' if deleted.returncode == 0 else 'sandbox_delete_failed'
                except (subprocess.TimeoutExpired, OSError) as exc:
                    background_process_cleanup = 'sandbox_control_failed'
                    print(f'sandbox_control_failed: {exc}', file=sys.stderr, flush=True)
            try:
                os.killpg(child.pid, 0)
            except ProcessLookupError:
                pass
            else:
                background_process_cleanup = "terminated_remaining_process_group"
                try:
                    stop_child(signal.SIGTERM)
                    time.sleep(0.2)
                    stop_child(signal.SIGKILL)
                except ProcessLookupError:
                    pass
            usage = resource.getrusage(resource.RUSAGE_CHILDREN)
            sampled_cpu = (sum(v[0] for v in cpu_samples.values()), sum(v[1] for v in cpu_samples.values()))
            cpu = max((usage.ru_utime, usage.ru_stime), sampled_cpu, key=sum)
            if stop_managed_descendants():
                status("needs_reconciliation", error={"code": "surviving_descendants", "message": "Managed descendants could not be stopped"})
                return 7
            common = {
                "finished_at": _now(),
                "duration_seconds": round(time.monotonic() - started_monotonic, 6),
                "return_code": child.returncode,
                "background_process_cleanup": background_process_cleanup,
                "resource_usage": {
                    'coverage': 'sampled_host_process_tree_including_runtime',
                    "user_cpu_seconds": round(cpu[0], 6),
                    "system_cpu_seconds": round(cpu[1], 6),
                    "max_rss_kb": usage.ru_maxrss,
                    "peak_process_group_rss_kb": peak_process_group_rss_kb,
                    'peak_guest_memory_kb': peak_guest_memory_kb,
                    "memory_limit_mb": memory_limit_mb,
                },
            }
            if cancellation_signal is not None:
                cancel_reason = None
                if cancellation_path.is_file():
                    try: cancel_reason = json.loads(cancellation_path.read_text()).get("reason")
                    except (OSError, ValueError): pass
                if cancel_reason == "research_time":
                    status("timeout", **common, error={"code": "research_time_exhausted", "message": "Effective research time exhausted"})
                    return 3
                status(
                    "cancelled",
                    **common,
                    error={"code": "cancelled", "message": "Job cancellation was requested"},
                )
                return 2
            if timed_out:
                status(
                    "timeout",
                    **common,
                    error={
                        "code": "research_time_exhausted" if research_exhausted else "walltime_exceeded",
                        "message": "Effective research time exhausted" if research_exhausted else f"Job exceeded {walltime} seconds",
                    },
                )
                return 3
            if memory_exceeded:
                status(
                    "failed",
                    **common,
                    error={
                        "code": "memory_limit_exceeded",
                        "message": (
                            f"Process group exceeded the {memory_limit_mb} MB job memory limit"
                        ),
                    },
                )
                return 5
            if specification.get("recovery_managed") and specification["job_type"] == "predefined_action":
                from .action_result_io import read_action_result
                result, problem = read_action_result(store, specification["job_id"], launch_token=specification["launch_token"])
                if problem:
                    status("failed", **common, error=problem)
                    return 4
                if child.returncode < 0 or (child.returncode != 0 and result["status"] in {"success", "partial_success"}):
                    status("failed", **common, error={"code": "result_process_conflict", "message": "Action result conflicts with abnormal worker termination"})
                    return 4
                status(result["status"], **common, error=result.get("error"))
                return 0 if result["status"] in {"success", "partial_success"} else 4
            if child.returncode == 0:
                status("success", **common, error=None)
                return 0
            status(
                "failed",
                **common,
                error={
                    "code": "nonzero_exit",
                    "message": f"Program exited with status {child.returncode}",
                },
            )
            return 4
    except Exception as exc:
        error = {"code": "supervisor_error", "category": "infrastructure", "message": f"{type(exc).__name__}: {exc}"}
        try:
            if child is not None:
                try:
                    stop_child(signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait(timeout=10)
            if stop_managed_descendants():
                raise RuntimeError('Managed descendants could not be stopped')
        except Exception as cleanup_error:
            status("needs_reconciliation", error={**error, "cleanup_error": str(cleanup_error)})
        else:
            status("failed", finished_at=_now(), return_code=child.returncode if child else None,
                   duration_seconds=round(time.monotonic() - started_monotonic, 6), error=error)
        return 7
    finally:
        if clock:
            clock.finish()
            try:
                flush(store)
            except TimingUnavailable as exc:
                print(f'research_time_unsaved: {exc}', file=sys.stderr, flush=True)
                # Scientific completion and accounting completeness are separate.
                value = json.loads(status_path.read_text())
                value['time_accounting_error'] = str(exc)
                _atomic_json(status_path, value)
                if last_state in TERMINAL_STATES:
                    _atomic_json(store.directory / 'terminal' / (specification['job_id'] + '.json'), value)
        if stdin_handle is not None:
            stdin_handle.close()
        if reservation_path is not None and last_state in TERMINAL_STATES:
            reservation_path.unlink(missing_ok=True)
        cleanup_remote_scratch(scratch_directory)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: job_supervisor.py JOB_SPEC.json", file=sys.stderr)
        return 64
    return supervise(Path(sys.argv[1]).resolve())


if __name__ == "__main__":
    raise SystemExit(main())
