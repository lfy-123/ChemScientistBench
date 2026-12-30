"""Stable machine-readable summaries for completed benchmark runs and batches."""

from __future__ import annotations

import hashlib
import json
import re
import statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from chemistry_toolbox.src.recovery_io import atomic_json, control_directory, file_hash, log_dir
from .token_usage import workspace_token_usage
from .trace import canonical_tool_trace_metadata, load_tool_trace, process_metrics

RESULTS_SCHEMA_VERSION = 3


def _load_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def _agent_usage(workspace: Path) -> dict[str, Any]:
    meta = _load_json(workspace / "_meta.json")
    if meta.get("agent_kind") == "external":
        from ..agent_plugins.protocol import external_usage
        from .agent_events import load_agent_events
        usage = external_usage(load_agent_events(workspace))
        if meta.get("model_budget_enforcement") == "gateway":
            from chemistry_toolbox.mcp.execution_store import ExecutionStore
            store = ExecutionStore.open_existing(workspace)
            rows = list(store.records("usage").values()) if store else []
            usage.update(enforcement="gateway", model_step_count=len(rows), coverage="gateway_requests")
            if rows and all("input_tokens" in r and "output_tokens" in r for r in rows):
                inputs = sum(r["input_tokens"] for r in rows)
                outputs = sum(r["output_tokens"] for r in rows)
                usage.update(available=True, accounting_status="gateway_reported")
                usage["tokens"].update(input=inputs, output=outputs, total=inputs + outputs)
        return usage
    try:
        usage = workspace_token_usage(workspace)
    except (FileNotFoundError, OSError, ValueError):
        return {
            "available": False,
            "model_step_count": None,
            "session_count": None,
            "cost": None,
            "tokens": {
                "input": None,
                "cache_read": None,
                "cache_write": None,
                "output": None,
                "reasoning": None,
                "total": None,
            },
        }
    return {
        "available": usage.get("usage_details", {}).get("accounting_status") != "unavailable",
        "model_step_count": usage.get("model_step_count"),
        "session_count": usage.get("session_count"),
        "cost": usage.get("cost") if usage.get("cost_available", True) else None,
        "tokens": usage.get("tokens", {}),
    }


def judge_directory_name(model):
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", model).strip(".-")[:120]
    return name if name == model else name + "-" + hashlib.sha256(model.encode()).hexdigest()[:10]


def submission_hash(workspace):
    files = (workspace / "report" / name for name in ("report.md", "results.json"))
    hashes = [file_hash(path) if path.is_file() else "-" for path in files]
    return hashlib.sha256(":".join(hashes).encode()).hexdigest()


def published_score(workspace):
    summary = _load_json(workspace / "scores/summary.json")
    if not summary.get("means") or summary.get("submission_sha256") != submission_hash(workspace):
        return {}
    latest = _load_json(control_directory(workspace, workspace.name) / "scoring_attempt.json")
    if latest.get("task_package_content_sha256") != summary["task_package_content_sha256"]:
        return {}
    keys = ("run_id", "task_package_content_sha256", "submission_sha256")
    for model, rounds in summary["judges"].items():
        for number, score in rounds.items():
            path = workspace / "scores" / judge_directory_name(model) / f"round_{int(number):02}.json"
            row = _load_json(path)
            if (row.get("status") != "scored" or row.get("judge_model") != model
                    or row.get("round") != int(number) or row.get("score") != score
                    or any(row.get(k) != summary[k] for k in keys)):
                return {}
    means = {name: statistics.mean(rounds.values()) for name, rounds in summary["judges"].items()}
    if means != summary["means"] or statistics.mean(means.values()) != summary["score"]:
        return {}
    if sum(map(len, summary["judges"].values())) == 1:
        return row
    return {**summary, "score_max": 100, "normalized_score": summary["score"] / 100,
            "scientific_conclusion_score": summary["score"], "score_id": "summary",
            "judge_model": ", ".join(summary["means"]), "status": "scored"}


def read_scoring_status(workspace):
    """Shared scoring status for reports, CLI and Web."""
    workspace = Path(workspace)
    published = published_score(workspace)
    latest = _load_json(control_directory(workspace, workspace.name) / "scoring_attempt.json") or published
    status = latest.get("evaluation_status") or latest.get("status", "not_started")
    if status == "scored" and not published:
        status = "not_started"
    return {"evaluation_status": status, "evaluation_reason": latest.get("evaluation_reason") or latest.get("error"),
            "provider_error": latest.get("provider_error"),
            "latest_attempt": latest.get("score_id"), "published_score": published.get("score_id"),
            "submission_status": latest.get("submission_status", "unknown"),
            "agent_declared_outcome": latest.get("agent_declared_outcome"),
            "evaluated_outcome": latest.get("evaluated_outcome", "undetermined"),
            "whole_case_verdict": latest.get("whole_case_verdict"),
            "judge_usage": latest.get("judge_usage"), "evidence_coverage": latest.get("evidence_coverage"),
            "validation": "current" if published else "unavailable"}


def _known_sum(values):
    values = list(values)
    return None if any(v is None for v in values) else sum(values)


def run_completion_status(meta):
    """Execution outcome from controller facts, never from the Agent's report."""
    state = meta.get("run_state", meta.get("status"))
    if state in {"ready", "running", "recovering", "finalizing", "attempt_finished"}:
        return None
    termination = meta.get("termination")
    if termination == "agent_completed" or (termination == "process_exit" and meta.get("exit_code") == 0):
        return "complete"
    if termination:
        return "incomplete"
    if state == "completed":
        return "complete"
    if state in {"failed", "cancelled", "budget_exhausted", "timeout", "stopped",
                 "suspended_infrastructure", "recovery_blocked", "preflight_failed"}:
        return "incomplete"
    return None


def build_workspace_results(workspace: str | Path) -> dict[str, Any]:
    """Build one complete summary from immutable run artifacts."""

    root = Path(workspace).expanduser().resolve()
    meta = _load_json(root / "_meta.json")
    from chemistry_toolbox.mcp.execution_store import ExecutionStore
    history = {}
    try:
        store = ExecutionStore.open_existing(root)
        manifest = store.get_record("run", "manifest", {}) if store else {}
        if store and meta.get("agent_kind") != "external":
            from ..execution.codex_history import history_metadata
            history = history_metadata(store)
    except (OSError, ValueError, FileNotFoundError):
        manifest = {}
    if manifest:
        meta = {**meta, **manifest, "status": manifest.get("run_state", meta.get("status"))}
    meta.update(history)
    score = published_score(root)
    scoring = read_scoring_status(root)
    events = load_tool_trace(root)
    process = process_metrics(events, workspace=root)
    agent_usage = _agent_usage(root)
    agent_tokens = dict(agent_usage.get("tokens") or {})
    judge_usage = dict(score.get("judge_usage") or scoring.get("judge_usage") or {})
    judge_tokens = {
        "input": judge_usage.get("prompt_tokens"),
        "output": judge_usage.get("completion_tokens"),
        "total": judge_usage.get("total_tokens"),
        "cache_read": judge_usage.get("cached_input_tokens"),
        "reasoning": judge_usage.get("reasoning_output_tokens"),
        "request_count": judge_usage.get("request_count"),
    }
    agent_total = agent_tokens.get("total")
    judge_total = judge_tokens["total"]
    logs = log_dir(root)
    def log_ref(name):
        path = logs / name
        return str(path.relative_to(root)) if path.is_file() else None

    score_summary = {
        "available": bool(score),
        "total": score.get("score"),
        "maximum": score.get("score_max"),
        "normalized": score.get("normalized_score"),
        "scientific_conclusion": score.get("scientific_conclusion_score"),
        "criteria": score.get("criteria", []),
        "scientific_conclusions": score.get("scientific_conclusions", []),
        "rationale": score.get("rationale"),
        "error": score.get("error"),
        "score_id": score.get("score_id"),
        "whole_case_verdict": score.get("whole_case_verdict"),
    }
    # Current facts, including zero counts, supersede cached metadata/old scores.
    tools = {label: process[key] for label, key in {
        "calls": "tool_call_count", "successful_calls": "successful_tool_calls",
        "failed_calls": "failed_tool_calls", "runtime_seconds": "tool_runtime_seconds",
        "tools_used": "tools_used", "catalog_discovery_calls": "catalog_discovery_call_count",
        "predefined_action_calls": "predefined_action_call_count", "open_execution_calls": "open_execution_call_count",
        "managed_scientific_attempts": "managed_scientific_attempt_count",
        "resource_budget_rejections": "resource_budget_rejection_count",
        **{key: key for key in (
            "successful_managed_scientific_calls", "partial_managed_scientific_calls",
            "failed_managed_scientific_calls", "active_managed_scientific_calls", "unknown_managed_scientific_calls",
            "submission_accepted_count", "submission_rejected_count", "submission_unconfirmed_count",
            "execution_job_count", "successful_execution_job_count", "partial_execution_job_count",
            "failed_execution_job_count", "timeout_execution_job_count", "cancelled_execution_job_count",
            "active_execution_job_count", "unknown_execution_job_count", "rejected_execution_job_count",
        )},
    }.items()}
    canonical_trace = canonical_tool_trace_metadata(root)
    task_type = meta.get("task_type") or score.get("task_type", "")
    return {
        "schema_version": RESULTS_SCHEMA_VERSION,
        "result_type": "chemscientistbench_run",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "task": {
            "paper_id": meta.get("paper_id", score.get("paper_id", "")),
            "task_type": task_type,
            "category": meta.get("category", ""),
            "type": task_type,
            "package_format": score.get("task_package_format")
            or meta.get("task_package_format", ""),
            "package_content_sha256": score.get("task_package_content_sha256")
            or meta.get("task_package_content_sha256", ""),
            "reference_schema": score.get("reference_schema")
            or meta.get("reference_schema", ""),
            "scientific_mode": meta.get("scientific_mode") or task_type,
        },
        "run": {
            "id": meta.get("run_id", root.name),
            "workspace": str(root),
            "status": meta.get("status", "unknown"),
            "completion_status": run_completion_status(meta),
            "error": meta.get("error"),
            "last_failure": meta.get("last_failure"),
            "termination": meta.get("termination"),
            "exit_code": meta.get("exit_code"),
            "duration_seconds": meta.get("duration_seconds"),
            "report_exists": bool(meta.get("report_exists")),
            "background_job_cleanup": meta.get("background_job_cleanup"),
            "recovery_enabled": meta.get("recovery_enabled", False),
            "recovery_count": meta.get("recovery_count", 0),
            "recovery_mode": meta.get("recovery_mode", "native"),
            "history_recovery": meta.get("history_recovery"),
            "history_recovery_error": meta.get("history_recovery_error"),
            "provider_session_id": meta.get("provider_session_id"),
            "attempts": meta.get("attempts", []),
            "execution_reconciliation": meta.get("execution_reconciliation"),
            "cumulative_usage": meta.get("usage"),
            "run_elapsed_seconds": meta.get("run_elapsed_seconds"),
            "research_time": meta.get("research_time"),
            "timeout_policy": meta.get("timeout_policy", {}),
            "resource_budget": meta.get("resource_budget", {}),
        },
        "agent": {
            "framework": meta.get("agent_key", score.get("agent_key", "")),
            "name": meta.get("agent_name", score.get("agent_name", "")),
            "model": meta.get("model") or meta.get("configured_agent_model", ""),
            "tool_discovery_mode": meta.get("tool_discovery_mode", ""),
            **({"kind": "external", "protocol": meta.get("agent_protocol"),
                "execution_backend": meta.get("execution_backend"),
                "model_budget_enforcement": meta.get("model_budget_enforcement")}
               if meta.get("agent_kind") == "external" else {}),
        },
        "judge": {
            "model": score.get("judge_model") or meta.get("configured_judge_model", ""),
            "scored_at": score.get("scored_at"),
            "usage": judge_tokens,
        },
        "score": score_summary,
        "scoring": scoring,
        "tools": tools,
        "process_metrics": process,
        "tokens": {
            "agent": agent_usage,
            "judge": judge_tokens,
            "combined": {
                "total": _known_sum((agent_total, judge_total)),
                "agent_total": agent_total,
                "judge_total": judge_total,
            },
        },
        "artifacts": {
            "meta": "_meta.json",
            "score": "scores/summary.json" if score else None,
            "live_progress": log_ref("_live_progress.log"),
            "model_io": log_ref("_model_io.jsonl"),
            "tool_trace": log_ref("_tool_trace.jsonl"),
            "canonical_tool_trace": canonical_trace,
            "report": "report/report.md" if (root / "report/report.md").is_file() else None,
        },
    }


def write_workspace_results(workspace: str | Path) -> dict[str, Any]:
    root = Path(workspace).expanduser().resolve()
    result = build_workspace_results(root)
    atomic_json(root / "results.json", result)
    return result


def write_batch_results(
    batch_dir: str | Path,
    *,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Aggregate every per-run results.json in one completed CLI batch."""

    root = Path(batch_dir).expanduser().resolve()
    rows = _load_json(root / "eval_report.json").get("runs", [])
    runs = [write_workspace_results(row["workspace"]) for row in rows if row.get("workspace")]
    unstarted = [row for row in rows if not row.get("workspace")]
    total_runs = len(runs) + len(unstarted)
    states = Counter(item["run"]["status"] for item in runs)
    states.update(row["status"] for row in unstarted)
    evaluation_states = Counter(item["scoring"]["evaluation_status"] for item in runs)
    unscored_reasons = Counter(item["scoring"].get("evaluation_reason") or item["scoring"]["evaluation_status"]
                               for item in runs if item["score"]["total"] is None)
    for row in unstarted:
        status = row.get("evaluation_status", "not_started")
        evaluation_states[status] += 1
        if row.get("score") is None:
            unscored_reasons[row.get("score_error") or status] += 1
    maxima = {item["score"]["maximum"] for item in runs if item["score"]["total"] is not None}
    scores = [
        float(item["score"]["total"])
        for item in runs
        if item["score"]["total"] is not None
    ]
    normalized = [
        float(item["score"]["normalized"])
        for item in runs
        if item["score"]["normalized"] is not None
    ]
    result = {
        "schema_version": RESULTS_SCHEMA_VERSION,
        "result_type": "chemscientistbench_batch",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "batch_directory": str(root),
        "config": config,
        "unstarted_runs": unstarted,
        "summary": {
            "runs": total_runs,
            **{state: states[state] for state in (
                "preflight_failed", "completed", "failed", "suspended_infrastructure",
                "recovery_blocked", "cancelled", "budget_exhausted")},
            "unfinished_or_unsuccessful": total_runs - states["completed"] - states["preflight_ready"],
            "scored": len(scores),
            "score_coverage": {"scored": len(scores), "total": total_runs},
            "evaluation_states": dict(evaluation_states),
            "unscored_reasons": dict(unscored_reasons),
            "mean_score": statistics.mean(scores) if scores and len(maxima) == 1 else None,
            "mean_normalized_score": statistics.mean(normalized) if normalized else None,
            "duration_seconds_sum": sum(
                float(item["run"]["duration_seconds"] or 0.0) for item in runs
            ),
            "tool_calls": sum(item["tools"]["calls"] for item in runs),
            "failed_tool_calls": sum(item["tools"]["failed_calls"] for item in runs),
            "agent_tokens": _known_sum(
                item["tokens"]["combined"]["agent_total"] for item in runs
            ),
            "judge_tokens": _known_sum(
                item["tokens"]["combined"]["judge_total"] for item in runs
            ),
            "combined_tokens": _known_sum(
                item["tokens"]["combined"]["total"] for item in runs
            ),
        },
        "runs": runs,
    }
    atomic_json(root / "results.json", result)
    return result


__all__ = [
    "build_workspace_results",
    "write_batch_results",
    "write_workspace_results",
]
