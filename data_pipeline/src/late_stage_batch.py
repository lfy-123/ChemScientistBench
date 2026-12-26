"""Run Stage06/07 with bounded local dispatch and resumable cohort receipts."""

from __future__ import annotations

import argparse
import json
import os
import random
import signal
import subprocess
import sys
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.config import load_config
from src.core.io import write_json
from src.core.stage0607_exclusions import (
    filter_paper_ids, load_exclusions, require_unused, PreviouslyUsedPaperError,
)

from src.stages.stage06_task_builder.handoff import (
    PIPELINE_MODE,
    TASK_TYPE,
    discover_canonical_stage05_candidates,
)

DEFAULT_MAX_PARALLEL = 5
_ACTIVE_PROCESSES: dict[int, subprocess.Popen[str]] = {}
_ACTIVE_PROCESSES_LOCK = threading.Lock()


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _descendant_pids(pid: int) -> set[int]:
    """Return descendants using procfs, including helpers in a new session."""

    if os.name != "posix":
        return set()
    parent_of: dict[int, int] = {}
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            status = (entry / "status").read_text(encoding="utf-8", errors="replace")
            parent = next(
                int(line.split("\t", 1)[1])
                for line in status.splitlines()
                if line.startswith("PPid:\t")
            )
            parent_of[int(entry.name)] = parent
        except (OSError, ValueError, StopIteration):
            continue
    descendants: set[int] = set()
    frontier = [pid]
    while frontier:
        current = frontier.pop()
        for child, parent in parent_of.items():
            if parent == current and child not in descendants:
                descendants.add(child)
                frontier.append(child)
    return descendants


def _terminate_process_tree(process: subprocess.Popen[str], *, grace_seconds: float = 5.0) -> None:
    """Terminate a timed-out paper and all namespace/launcher descendants."""

    descendants = _descendant_pids(process.pid)
    if process.poll() is not None and not descendants:
        return
    if os.name == "posix":
        if process.poll() is None:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        for child in descendants:
            try:
                os.kill(child, signal.SIGTERM)
            except ProcessLookupError:
                pass
    else:
        process.terminate()
    try:
        process.wait(timeout=max(0.1, grace_seconds))
    except subprocess.TimeoutExpired:
        descendants.update(_descendant_pids(process.pid))
        if os.name == "posix":
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            for child in descendants:
                try:
                    os.kill(child, signal.SIGKILL)
                except ProcessLookupError:
                    pass
        else:
            process.kill()
        try:
            process.wait(timeout=5)
        except (subprocess.TimeoutExpired, ChildProcessError):
            pass


def _run_paper_command(
    command: list[str],
    *,
    cwd: Path,
    env: dict[str, str],
    log,
    timeout_seconds: float | None,
) -> tuple[int, bool]:
    """Run one paper with an optional hard wall clock deadline."""

    if timeout_seconds is None:
        completed = subprocess.run(
            command,
            cwd=str(cwd),
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
        return int(completed.returncode), False
    process = subprocess.Popen(
        command,
        cwd=str(cwd),
        env=env,
        stdout=log,
        stderr=subprocess.STDOUT,
        text=True,
        start_new_session=os.name == "posix",
    )
    with _ACTIVE_PROCESSES_LOCK:
        _ACTIVE_PROCESSES[process.pid] = process
    deadline = time.monotonic() + max(0.1, float(timeout_seconds))
    try:
        while True:
            returncode = process.poll()
            if returncode is not None:
                return int(returncode), False
            if time.monotonic() >= deadline:
                _terminate_process_tree(process)
                return int(process.returncode if process.returncode is not None else -signal.SIGKILL), True
            time.sleep(min(0.25, max(0.02, deadline - time.monotonic())))
    finally:
        with _ACTIVE_PROCESSES_LOCK:
            _ACTIVE_PROCESSES.pop(process.pid, None)


def _resume_cohort_papers(
    output_root: Path,
    selected: list[str],
    *,
    force: bool,
    source_run: Path | None = None,
    stage05_source_run: Path | None = None,
) -> list[str]:
    """Return the complete immutable cohort when a paper-level retry resumes a batch.

    A retry is commonly invoked with ``--paper`` for just the technical failure.
    The selection manifest remains the authority for that batch, so the status
    report must continue to describe all sampled papers instead of collapsing to
    the one retried paper.  ``--force`` intentionally starts a fresh report.
    """

    if force:
        return list(selected)
    manifest_path = output_root / "selection_manifest.json"
    if not manifest_path.is_file():
        return list(selected)
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("existing selection manifest is unreadable") from exc
    if source_run is not None and str(manifest.get("source_run") or "") != str(source_run):
        raise ValueError("selection manifest source_run differs from retry input")
    if stage05_source_run is not None and str(manifest.get("stage05_source_run") or "") != str(
        stage05_source_run
    ):
        raise ValueError("selection manifest stage05_source_run differs from retry input")
    manifest_ids = manifest.get("selected_paper_ids")
    if not isinstance(manifest_ids, list) or not manifest_ids:
        return list(selected)
    cohort = [str(value) for value in manifest_ids if str(value).strip()]
    if cohort and set(selected).issubset(set(cohort)):
        return cohort
    return list(selected)


def _prior_result_rows(
    output_root: Path, cohort_papers: list[str], *, exclude: set[str]
) -> dict[str, dict[str, Any]]:
    """Load per-paper status rows for a resumable cohort without trusting batch status."""

    rows: dict[str, dict[str, Any]] = {}
    for paper in cohort_papers:
        if paper in exclude:
            continue
        path = output_root / "papers" / paper / "run_status.json"
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(value, dict) and str(value.get("state") or "").upper() != "RUNNING":
            rows[paper] = value
    return rows


def _merge_ordered_results(
    report_papers: list[str],
    prior_rows: dict[str, dict[str, Any]],
    current_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Merge prior and current paper rows in manifest order."""

    merged = [*prior_rows.values(), *current_rows]
    return sorted(merged, key=lambda row: report_papers.index(row["paper_id"]))


def discover_papers(source_root: Path) -> list[str]:
    """Discover authoritative Stage05 candidates through the canonical adapter."""

    return [
        str(candidate["paper_id"])
        for candidate in discover_canonical_stage05_candidates(source_root)
    ]


def _exclude_previously_used(discovered, *, requested, output_root, fixed_ids=None):
    eligible, receipt = filter_paper_ids(
        discovered, workspace=output_root, entrypoint="batch_before_sampling",
    )
    excluded = set(receipt["excluded_paper_ids"])
    if fixed_ids and excluded.intersection(fixed_ids):
        raise SystemExit("formal immutable cohort contains previously used papers; rebuild the bundle; "
                         + receipt["receipt_path"])
    blocked = sorted(set(requested or []) & excluded)
    if blocked:
        raise SystemExit(f"explicit --paper contains previously used paper IDs: {blocked}; "
                         f"--force cannot bypass exclusion; {receipt['receipt_path']}")
    return eligible, receipt


def _selection_manifest_payload(
    *,
    source_run: Path,
    stage05_source_run: Path,
    discovered: list[str],
    sampling_frame: list[str],
    selected: list[str],
    seed: int | None,
    requested_count: int | None,
) -> dict[str, Any]:
    """Describe both the authoritative eligible set and the actual sample frame."""

    return {
        "schema_version": "experiment-validation-selection-manifest/v2",
        "algorithm_version": "sorted_ids_random_sample_without_replacement/v2",
        "sampling_without_replacement": True,
        "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE,
        "task_archetype": "author_computation_grounded_research",
        "source_run": str(source_run),
        "stage05_source_run": str(stage05_source_run),
        "eligible_total": len(discovered),
        "sampling_frame_total": len(sampling_frame),
        "sampling_frame_paper_ids": sampling_frame,
        "excluded_from_sampling_paper_ids": sorted(set(discovered) - set(sampling_frame)),
        "seed": seed,
        "requested_count": requested_count,
        "selected_paper_ids": selected,
    }


def _summary_terminal_and_metrics(summary: dict[str, Any]) -> tuple[str, dict[str, int], str]:
    """Derive a paper's terminal state from its immutable late-stage summary."""

    stage06_decisions = (summary.get("stage06") or {}).get("decisions") or {}
    stage07_summary = summary.get("stage07") or {}
    stage06_summary = summary.get("stage06") or {}
    metrics = {
        "constructed": int(stage06_summary.get("provisional_constructed") or 0),
        "audited": int(stage07_summary.get("approved") or 0)
        + int(stage07_summary.get("approved_with_repairs") or 0),
        "published": int(stage07_summary.get("publish_ready") or 0),
        "scientific_rejection": int(stage06_summary.get("scientific_rejection") or 0)
        + int(stage07_summary.get("scientific_rejection") or 0),
        "rejected_scientific_unrepairable": int(
            stage07_summary.get("rejected_scientific_unrepairable") or 0
        ),
        "technical_blocked": int(stage06_summary.get("technical_blocked") or 0)
        + int(stage07_summary.get("technical_blocked") or 0),
    }
    if stage07_summary.get("publication_status") == "withdrawn_by_user":
        metrics["published"] = 0
        return "withdrawn_by_user", metrics, "WITHDRAWN"
    if int(stage06_decisions.get("processing_failed") or 0):
        return "technical_blocked", metrics, "FAILED"
    if stage07_summary.get("status") == "not_run" and int(
        stage06_decisions.get("provisional_constructed") or 0
    ):
        return "technical_blocked", metrics, "FAILED"
    if metrics["technical_blocked"] or int(stage06_decisions.get("technical_blocked") or 0):
        return "technical_blocked", metrics, "FAILED"
    if int(stage06_decisions.get("scientific_rejection") or 0):
        return "scientific_rejection", metrics, "COMPLETED"
    if int(stage07_summary.get("rejected_scientific_unrepairable") or 0):
        return "rejected_scientific_unrepairable", metrics, "COMPLETED"
    if int(stage07_summary.get("scientific_rejection") or 0):
        return "scientific_rejection", metrics, "COMPLETED"
    if int(stage07_summary.get("publish_ready") or 0):
        return "published", metrics, "COMPLETED"
    return "completed", metrics, "COMPLETED"


def _agent_log_offsets(paper_root: Path) -> dict[Path, int]:
    return {path: path.stat().st_size for path in paper_root.rglob("_agent_stdout.jsonl")}


def _has_new_quota_error(paper_root: Path, offsets: dict[Path, int]) -> bool:
    """Inspect only new agent error events, never historical errors or task text."""
    for path in paper_root.rglob("_agent_stdout.jsonl"):
        try:
            with path.open("rb") as handle:
                offset = offsets.get(path, 0)
                handle.seek(offset if path.stat().st_size >= offset else 0)
                for line in handle:
                    try:
                        event = json.loads(line)
                    except (ValueError, UnicodeDecodeError):
                        continue
                    if not isinstance(event, dict) or event.get("type") not in {"error", "turn.failed"}:
                        continue
                    message = json.dumps(event).lower()
                    if any(code in message for code in (
                        "insufficient_user_quota", "insufficient_quota", "insufficient user quota",
                    )):
                        return True
        except OSError:
            continue
    return False


def _run_one(
    *,
    paper: str,
    args: argparse.Namespace,
    output_root: Path,
    environment: dict[str, str],
) -> dict[str, Any]:
    paper_root = output_root / "papers" / paper
    # Refresh after queueing, including forced retries. Preserve old artifacts
    # and statuses when a newly listed paper is skipped.
    try:
        require_unused([paper], workspace=paper_root, entrypoint="batch_worker_resume")
    except PreviouslyUsedPaperError as exc:
        return {"paper_id": paper, "state": "EXCLUDED", "skipped": True,
                "exit_code": 0, "terminal_state": "previously_used",
                "reason": str(exc), "metrics": {}}
    status_path = paper_root / "run_status.json"
    log_path = paper_root / "runner.log"
    paper_root.mkdir(parents=True, exist_ok=True)
    prior_status: dict[str, Any] = {}
    if status_path.is_file():
        try:
            prior_status = json.loads(status_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            prior_status = {}
    late_summary_path = paper_root / "late_stage_run_summary.json"
    late_summary: dict[str, Any] = {}
    if late_summary_path.is_file():
        try:
            loaded_summary = json.loads(late_summary_path.read_text(encoding="utf-8"))
            if isinstance(loaded_summary, dict):
                late_summary = loaded_summary
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            late_summary = {}
    derived_terminal = ""
    derived_metrics: dict[str, int] = {}
    derived_state = "COMPLETED"
    if late_summary:
        derived_terminal, derived_metrics, derived_state = _summary_terminal_and_metrics(
            late_summary
        )
    if (paper_root / "release_withdrawal.json").is_file():
        # A forced resume must not resurrect an explicitly removed task.
        # Regeneration uses a new attempt root, with the old withdrawal intact.
        result = {
            "paper_id": paper, "state": "WITHDRAWN", "skipped": True,
            "exit_code": 0, "terminal_state": "withdrawn_by_user",
            "metrics": {**derived_metrics, "published": 0},
            "requires_new_synthesis": True,
        }
        write_json(status_path, {**result, "updated_at": _now()})
        return result
    if (
        late_summary
        and not args.force
        and derived_terminal not in {"technical_blocked", "mechanical_publish_blocked"}
    ):
        # Preserve the terminal classification and artifact metrics from the
        # prior immutable run.  A resume batch must not replace eight already
        # completed papers with zero-valued ``skipped`` rows merely because a
        # second worker was needed for the remaining technical retries.
        previous = prior_status
        result = {
            "paper_id": paper,
            "state": derived_state,
            "skipped": True,
            "exit_code": 0,
            "terminal_state": previous.get("terminal_state") or derived_terminal,
            "metrics": (
                previous.get("metrics")
                if isinstance(previous.get("metrics"), dict) and previous.get("metrics")
                else derived_metrics
            ),
        }
        write_json(status_path, {**result, "updated_at": _now()})
        return result

    log_offsets = _agent_log_offsets(paper_root)
    started = _now()
    write_json(status_path, {"paper_id": paper, "state": "RUNNING", "started_at": started})
    command = [
        sys.executable,
        "-m",
        "src.cli",
        "run-stage06-07",
        "--source-run",
        str(args.source_run),
        "--stage05-source-run",
        str(getattr(args, "stage05_source_run", args.source_run)),
        "--paper",
        paper,
        "--output",
        str(paper_root),
    ]
    if args.config:
        command.extend(["--config", str(args.config)])
    expected_bundle_hash = getattr(args, "expected_bundle_manifest_sha256", None)
    if expected_bundle_hash:
        command.extend(
            [
                "--expected-bundle-manifest-sha256",
                expected_bundle_hash,
            ]
        )
    timed_out = False
    try:
        with log_path.open("a", encoding="utf-8") as log:
            log.write(f"[{started}] command started for {paper}\n")
            returncode, timed_out = _run_paper_command(
                command,
                cwd=str(args.pipeline_root),
                env=environment,
                log=log,
                timeout_seconds=getattr(args, "paper_timeout_seconds", None),
            )
    except Exception as exc:
        # A worker must never leave its paper in RUNNING when process creation,
        # logging, or the child command fails before it returns a CompletedProcess.
        finished = _now()
        result = {
            "paper_id": paper,
            "state": "FAILED",
            "started_at": started,
            "finished_at": finished,
            "exit_code": None,
            "skipped": False,
            "error": {"type": type(exc).__name__, "message": str(exc)[:4000]},
        }
        write_json(status_path, result)
        return result
    finished = _now()
    state = "COMPLETED" if returncode == 0 and not timed_out else "FAILED"
    terminal_state = "completed" if state == "COMPLETED" else "technical_blocked"
    result_metrics: dict[str, int] = {}
    summary_path = paper_root / "late_stage_run_summary.json"
    if timed_out:
        result_metrics = {
            "constructed": 0,
            "audited": 0,
            "published": 0,
            "scientific_rejection": 0,
            "rejected_scientific_unrepairable": 0,
            "technical_blocked": 1,
        }
    elif returncode == 0 and summary_path.is_file():
        try:
            late_summary = json.loads(summary_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            state = "FAILED"
            terminal_state = "technical_blocked"
        else:
            stage06_decisions = (late_summary.get("stage06") or {}).get("decisions") or {}
            stage07_summary = late_summary.get("stage07") or {}
            stage06_summary = late_summary.get("stage06") or {}
            result_metrics = {
                "constructed": int(stage06_summary.get("provisional_constructed") or 0),
                "audited": int(stage07_summary.get("approved") or 0)
                + int(stage07_summary.get("approved_with_repairs") or 0),
                "published": int(stage07_summary.get("publish_ready") or 0),
                "scientific_rejection": int(stage06_summary.get("scientific_rejection") or 0)
                + int(stage07_summary.get("scientific_rejection") or 0),
                "rejected_scientific_unrepairable": int(
                    stage07_summary.get("rejected_scientific_unrepairable") or 0
                ),
                "technical_blocked": int(stage06_summary.get("technical_blocked") or 0)
                + int(stage07_summary.get("technical_blocked") or 0),
            }
            if int(stage06_decisions.get("processing_failed") or 0):
                state = "FAILED"
                terminal_state = "technical_blocked"
            elif stage07_summary.get("status") == "not_run" and int(
                stage06_decisions.get("provisional_constructed") or 0
            ):
                state = "FAILED"
                terminal_state = "technical_blocked"
            elif int(stage06_decisions.get("scientific_rejection") or 0):
                # A scientific rejection is a valid Stage06 terminal outcome;
                # it is not a technical failure and does not enter Stage07.
                terminal_state = "scientific_rejection"
            elif int(stage06_decisions.get("technical_blocked") or 0):
                state = "FAILED"
                terminal_state = "technical_blocked"
            elif int((stage07_summary.get("technical_blocked") or 0)):
                state = "FAILED"
                terminal_state = "technical_blocked"
            elif int(stage07_summary.get("rejected_scientific_unrepairable") or 0):
                terminal_state = "rejected_scientific_unrepairable"
            elif int(stage07_summary.get("scientific_rejection") or 0):
                terminal_state = "scientific_rejection"
            elif int(stage07_summary.get("publish_ready") or 0):
                terminal_state = "published"
    result = {
        "paper_id": paper,
        "state": state,
        "started_at": started,
        "finished_at": finished,
        "exit_code": returncode,
        "skipped": False,
        "terminal_state": terminal_state,
        "metrics": result_metrics,
    }
    if timed_out:
        result["error"] = {
            "type": "paper_timeout",
            "message": f"paper exceeded --paper-timeout-seconds={getattr(args, 'paper_timeout_seconds', None)}",
        }
    # A child can be terminated or fail before it writes a late-stage summary
    # (for example while a Codex process is hung after producing partial
    # artifacts).  Keep the batch accounting closed: this is one technical
    # blocked paper, not an uncounted zero-metric row.  Do not synthesize any
    # scientific artifact or alter a parsed summary's detailed metrics.
    if state != "COMPLETED" and not result_metrics:
        result["metrics"] = {
            "constructed": 0,
            "audited": 0,
            "published": 0,
            "scientific_rejection": 0,
            "rejected_scientific_unrepairable": 0,
            "technical_blocked": 1,
        }
    if _has_new_quota_error(paper_root, log_offsets):
        result["global_block_reason"] = "api_quota_exhausted"
    write_json(status_path, result)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Batch Stage06/07 synthesis for papers with Stage05 candidates."
    )
    parser.add_argument("--source-run", type=Path, required=True)
    parser.add_argument(
        "--stage05-source-run",
        type=Path,
        help=("Stage05 final-decision source; defaults to --source-run."),
    )
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--config", type=Path, help="Use a saved run configuration")
    parser.add_argument(
        "--paper", action="append", help="Paper ID; repeat to select specific papers"
    )
    parser.add_argument("--limit", type=int, help="Maximum discovered papers to run")
    parser.add_argument(
        "--random-seed",
        type=int,
        help="Sample --limit papers reproducibly from the discovered Stage05 set",
    )
    parser.add_argument(
        "--max-parallel",
        type=int,
        default=DEFAULT_MAX_PARALLEL,
        help="Concurrent papers (default: 5; lower this if the endpoint rate-limits)",
    )
    parser.add_argument(
        "--max-consecutive-technical-failures", type=int, default=5,
        help="Pause dispatch after this many consecutive technical failures (default: 5)",
    )
    parser.add_argument(
        "--paper-timeout-seconds",
        type=float,
        default=7200.0,
        help="Hard wall-clock limit for one paper, including Stage06 and Stage07 (default: 7200)",
    )
    parser.add_argument(
        "--expected-bundle-manifest-sha256",
        help="External trust root recorded for a formal immutable cohort bundle",
    )
    parser.add_argument(
        "--force", action="store_true", help="Rerun papers with an existing summary"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    load_exclusions()  # Fail closed before preflight, profiles or dispatch.
    from src.stages.stage07_task_judge.package import preflight_release_validator
    preflight_release_validator()
    args.pipeline_root = Path(__file__).resolve().parents[1]
    args.source_run = args.source_run.expanduser().resolve()
    args.stage05_source_run = (
        Path(args.stage05_source_run or args.source_run).expanduser().resolve()
    )
    args.output_root = args.output_root.expanduser().resolve()
    if args.config:
        args.config = args.config.expanduser().resolve()
    models = load_config(args.config)["models"]
    for role in ("builder", "judge"):
        model = models[role]
        if ".invalid/" in model["base_url"] or not os.getenv(model["api_key_env"]):
            raise SystemExit(f"Set the {role} API URL and key in scripts/run_pipeline.sh or the environment")
    if not args.source_run.is_dir():
        raise SystemExit(f"source run does not exist: {args.source_run}")
    if not args.stage05_source_run.is_dir():
        raise SystemExit(f"Stage05 source run does not exist: {args.stage05_source_run}")
    if args.max_parallel < 1:
        raise SystemExit("--max-parallel must be at least 1")
    if args.max_consecutive_technical_failures < 1:
        raise SystemExit("--max-consecutive-technical-failures must be at least 1")
    if args.paper_timeout_seconds <= 0:
        raise SystemExit("--paper-timeout-seconds must be greater than 0")

    bundle_manifest = None
    bundle_manifest_path = args.source_run / "bundle_manifest.json"
    if bundle_manifest_path.is_file():
        if args.stage05_source_run != args.source_run:
            raise SystemExit(
                "formal cohort bundle is self-contained; --stage05-source-run must equal --source-run"
            )
        if not args.expected_bundle_manifest_sha256:
            raise SystemExit("formal cohort bundle requires --expected-bundle-manifest-sha256")
        from src.late_stage_bundle import verify_late_stage_bundle

        try:
            bundle_manifest = verify_late_stage_bundle(
                args.source_run,
                expected_manifest_sha256=args.expected_bundle_manifest_sha256,
            )
        except (OSError, TypeError, ValueError) as exc:
            raise SystemExit(f"late-stage bundle verification failed: {exc}") from exc
        if int(bundle_manifest.get("expected_papers") or 0) < 1:
            raise SystemExit("formal Stage06/07 bundle has an invalid cohort size")
    elif args.expected_bundle_manifest_sha256:
        raise SystemExit(
            "--expected-bundle-manifest-sha256 was supplied but source has no bundle manifest"
        )

    discovered = sorted(set(discover_papers(args.stage05_source_run)))
    if (
        bundle_manifest is None
        and not args.paper
        and (args.limit is None or args.limit < 1 or args.random_seed is None)
    ):
        raise SystemExit(
            "a new Stage06/07 batch round must use a positive --limit and a new --random-seed; "
            "explicit --paper is reserved for same-cohort retry/resume"
        )
    unknown = sorted(set(args.paper or []) - set(discovered))
    if unknown:
        raise SystemExit(f"selected papers have no Stage05 candidate: {unknown}")
    discovered, exclusion = _exclude_previously_used(
        discovered, requested=args.paper, output_root=args.output_root,
        fixed_ids=(bundle_manifest or {}).get("paper_ids"),
    )
    selected = sorted(set(args.paper or discovered))
    sampling_frame = list(selected)
    if args.limit is not None:
        if args.limit < 1:
            raise SystemExit("--limit must be at least 1")
        if args.random_seed is None:
            selected = selected[: args.limit]
        else:
            if args.limit > len(selected):
                raise SystemExit("--limit cannot exceed the eligible paper count after previously-used exclusion")
            selected = random.Random(args.random_seed).sample(selected, args.limit)
    if not selected:
        raise SystemExit("no papers selected")
    # Freeze every random cohort before any worker starts.  The manifest is the
    # authoritative sampling receipt and is never rewritten on resume unless
    # --force is explicitly used for a new output directory.
    if args.random_seed is not None or args.limit is not None:
        selection_manifest = _selection_manifest_payload(
            source_run=args.source_run,
            stage05_source_run=args.stage05_source_run,
            discovered=discovered,
            sampling_frame=sampling_frame,
            selected=selected,
            seed=args.random_seed,
            requested_count=args.limit,
        )
        selection_manifest["previously_used_exclusion"] = exclusion
        selection_path = args.output_root / "selection_manifest.json"
        if selection_path.is_file() and not args.force:
            try:
                previous = json.loads(selection_path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise SystemExit(f"existing selection manifest is unreadable: {exc}") from exc
            if (
                previous.get("selected_paper_ids") != selected
                or previous.get("seed") != args.random_seed
            ):
                raise SystemExit("selection manifest differs; use a new output root or --force")
        else:
            write_json(selection_path, selection_manifest)
    if bundle_manifest is not None:
        fixed_ids = [str(value) for value in bundle_manifest.get("paper_ids") or []]
        expected = int(bundle_manifest.get("expected_papers") or 0)
        if len(fixed_ids) != expected or len(set(fixed_ids)) != expected:
            raise SystemExit("formal bundle paper IDs are missing or duplicated")
        if set(selected) != set(fixed_ids) or len(selected) != expected:
            raise SystemExit("formal batch must run the complete immutable cohort")

    # Keep the status/audit report cohort-wide when a caller retries only one
    # technical paper from an existing sampling manifest.  Workers still run
    # only ``selected``; the untouched terminal rows are merged back below.
    try:
        report_papers = _resume_cohort_papers(
            args.output_root,
            selected,
            force=bool(args.force),
            source_run=args.source_run,
            stage05_source_run=args.stage05_source_run,
        )
    except ValueError as exc:
        raise SystemExit(f"cannot resume existing Stage06/07 cohort: {exc}") from exc
    prior_rows = _prior_result_rows(args.output_root, report_papers, exclude=set(selected))

    environment = os.environ.copy()
    args.output_root.mkdir(parents=True, exist_ok=True)
    batch = {
        "state": "RUNNING",
        "started_at": _now(),
        "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE,
        "task_archetype": "author_computation_grounded_research",
        "source_run": str(args.source_run),
        "stage05_source_run": str(args.stage05_source_run),
        "harness": "codex",
        "model": models["builder"]["model"],
        "judge_model": models["judge"]["model"],
        "reasoning_effort": models["builder"].get("reasoning_effort"),
        "judge_reasoning_effort": models["judge"].get("reasoning_effort"),
        "max_parallel": args.max_parallel,
        "max_consecutive_technical_failures": args.max_consecutive_technical_failures,
        "paper_timeout_seconds": args.paper_timeout_seconds,
        "bundle_manifest_sha256": args.expected_bundle_manifest_sha256,
        "papers": report_papers,
        "previously_used_exclusion": exclusion,
    }
    write_json(args.output_root / "batch_status.json", batch)
    results: list[dict[str, Any]] = []
    executor = ThreadPoolExecutor(max_workers=args.max_parallel)
    futures: dict[Any, str] = {}
    pending = list(selected)
    pause_reason = None
    consecutive_technical_failures = 0
    try:
        while futures or (pending and not pause_reason):
            # Keep only actual running work in the executor. A global quota
            # failure must leave unstarted papers pending, not fail the cohort.
            while pending and len(futures) < args.max_parallel and not pause_reason:
                paper = pending.pop(0)
                futures[executor.submit(
                    _run_one, paper=paper, args=args,
                    output_root=args.output_root, environment=environment,
                )] = paper
            batch.update(pending_papers=list(pending), pending_count=len(pending),
                         active_papers=list(futures.values()))
            write_json(args.output_root / "batch_status.json", batch)
            done, _ = wait(futures, return_when=FIRST_COMPLETED)
            for future in done:
                paper = futures.pop(future)
                try:
                    result = future.result()
                except Exception as exc:
                    result = {
                        "paper_id": paper, "state": "FAILED", "finished_at": _now(),
                        "exit_code": None, "skipped": False,
                        "error": {"type": type(exc).__name__, "message": str(exc)[:4000]},
                    }
                    write_json(args.output_root / "papers" / paper / "run_status.json", result)
                results.append(result)
                if result.get("state") == "FAILED":
                    consecutive_technical_failures += 1
                elif result.get("state") == "COMPLETED":
                    consecutive_technical_failures = 0
                batch["consecutive_technical_failures"] = consecutive_technical_failures
                if result.get("global_block_reason") == "api_quota_exhausted":
                    pause_reason = "api_quota_exhausted"
                    batch.update(state="DRAINING_API_QUOTA", pause_reason=pause_reason,
                                 resume_required=True)
                elif not pause_reason and consecutive_technical_failures >= args.max_consecutive_technical_failures:
                    pause_reason = "consecutive_technical_failures"
                    batch.update(state="DRAINING_TECHNICAL_FAILURES", pause_reason=pause_reason,
                                 resume_required=True)
            merged = _merge_ordered_results(report_papers, prior_rows, results)
            batch["completed_count"] = len(merged)
            batch["results"] = merged
            write_json(args.output_root / "batch_status.json", batch)
    except KeyboardInterrupt:
        # Do not let ThreadPoolExecutor.__exit__ wait for a hung child.  Kill
        # every currently registered paper process, close the worker pool
        # without joining, and converge every unfinished paper to a terminal
        # technical state before propagating the interrupt.
        with _ACTIVE_PROCESSES_LOCK:
            active = list(_ACTIVE_PROCESSES.values())
        for process in active:
            _terminate_process_tree(process)
        executor.shutdown(wait=False, cancel_futures=True)
        for paper in selected:
            if paper in pending or any(row.get("paper_id") == paper for row in results):
                continue
            result = {
                "paper_id": paper,
                "state": "FAILED",
                "finished_at": _now(),
                "exit_code": None,
                "skipped": False,
                "terminal_state": "technical_blocked",
                "metrics": {
                    "constructed": 0,
                    "audited": 0,
                    "published": 0,
                    "scientific_rejection": 0,
                    "rejected_scientific_unrepairable": 0,
                    "technical_blocked": 1,
                },
                "error": {"type": "KeyboardInterrupt", "message": "batch interrupted"},
            }
            write_json(args.output_root / "papers" / paper / "run_status.json", result)
            results.append(result)
        results = _merge_ordered_results(report_papers, prior_rows, results)
        batch.update(
            {
                "state": "COMPLETED_WITH_FAILURES",
                "finished_at": _now(),
                "completed_count": len(results),
                "failed_count": sum(row.get("state") not in {"COMPLETED", "EXCLUDED"} for row in results),
                "excluded_count": sum(row.get("state") == "EXCLUDED" for row in results),
                "results": results,
                "interrupted": True,
                "pending_papers": pending,
                "pending_count": len(pending),
                "active_papers": [],
            }
        )
        write_json(args.output_root / "batch_status.json", batch)
        raise
    else:
        executor.shutdown(wait=True)
    results = _merge_ordered_results(report_papers, prior_rows, results)
    batch["completed_count"] = len(results)
    failed = [row for row in results if row["state"] not in {"COMPLETED", "EXCLUDED"}]
    batch.update(
        {
            "state": ("PAUSED_API_QUOTA" if pause_reason == "api_quota_exhausted"
                      else "PAUSED_TECHNICAL_FAILURES" if pause_reason
                      else "COMPLETED" if not failed else "COMPLETED_WITH_FAILURES"),
            "pending_papers": pending,
            "pending_count": len(pending),
            "active_papers": [],
            "finished_at": _now(),
            "results": results,
            "failed_count": len(failed),
            "excluded_count": sum(row.get("state") == "EXCLUDED" for row in results),
            "terminal_state_counts": {
                state: sum(1 for row in results if row.get("terminal_state") == state)
                for state in sorted(
                    {str(row.get("terminal_state") or "unknown") for row in results}
                )
            },
            "artifact_counts": {
                key: sum(int((row.get("metrics") or {}).get(key) or 0) for row in results)
                for key in (
                    "constructed",
                    "audited",
                    "published",
                    "scientific_rejection",
                    "rejected_scientific_unrepairable",
                    "technical_blocked",
                )
            },
        }
    )
    write_json(args.output_root / "batch_status.json", batch)
    print(json.dumps(batch, ensure_ascii=False, indent=2))
    return 75 if pause_reason else (0 if not failed else 1)


if __name__ == "__main__":
    raise SystemExit(main())
