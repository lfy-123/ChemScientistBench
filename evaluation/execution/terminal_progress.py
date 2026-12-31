"""Compact terminal summaries; all inputs are existing read-only run records."""
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from chemistry_toolbox.src.recovery_io import log_dir
import time

from chemistry_toolbox.mcp.execution_store import ExecutionStore
from ..provenance.evidence_archive import audit_directory, read_json
from ..provenance.model_io import redact_trace_value
from ..provenance.results import read_scoring_status

CONSOLE_INTERVAL_SECONDS = 600


def duration(seconds):
    if seconds is None:
        return "unknown"
    minutes, seconds = divmod(max(0, int(seconds)), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"


def age(timestamp, now):
    return max(0, now - datetime.fromisoformat(timestamp.replace("Z", "+00:00")).timestamp()) if timestamp else None


def format_terminal_progress(workspace, *, judging=False):
    workspace = Path(workspace)
    now = time.time()
    meta = read_json(workspace / "_meta.json")
    snapshot = read_json(audit_directory(workspace) / "progress.json")
    store = ExecutionStore.open_existing(workspace)
    manifest = store.get_record("run", "manifest", {}) if store else {}
    usage = snapshot.get("usage") or meta.get("usage_details") or {}
    state = manifest.get("run_state") or meta.get("status", "starting")
    phase = "Grading" if judging else snapshot.get("phase", state) if state == snapshot.get("run_status") else state
    if not judging and state == 'running' and store and store.get_record('reporting', 'active'):
        phase = "Preparing report"
    from chemistry_toolbox.src.research_time import snapshot as time_snapshot
    elapsed = time_snapshot(store)['used_seconds'] if store and manifest.get('time_accounting') == 'compute_and_inference' else meta.get('research_time', {}).get('used_seconds')
    phases = {"running": "Research in progress", "agent_running": "Research in progress",
              "waiting_for_provider": "Waiting for model service", "reading_activity": "Syncing execution records",
              "completed": "Research completed", "suspended_infrastructure": "Run suspended"}
    count = lambda value: "unknown" if value is None else f"{value:,}"
    requests = usage.get("model_request_count")
    if usage.get("model_response_count") is not None:
        model_count = f"Responses: {count(usage['model_response_count'])}/{count(manifest.get('config', {}).get('max_turns'))}"
    elif requests is not None:
        model_count = f"Recorded requests: {count(requests)}"
    elif (manifest.get("agent_kind") or meta.get("agent_key")) == "claude":
        model_count = f"Responses: {count(usage.get('agent_completed_turns'))}"
    else:
        model_count = f"Observable steps: {count(usage.get('observable_model_steps'))} (not an exact request count)"
    timestamp = datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    phase = phases.get(phase, phase.replace("_", " ").capitalize())
    lines = [f"[CSB][{timestamp}][PROGRESS] {meta.get('paper_id', workspace.name)} | {phase} | Effective research time: {duration(elapsed)}",
             f"Model | {model_count} | Tool calls: {count(snapshot.get('tool_call_count'))}"]
    output = log_dir(workspace) / "_agent_output.jsonl"
    if output.is_file():
        lines[-1] += f" | Last agent output: {duration(now - output.stat().st_mtime)} ago"

    jobs = [j for j in store.execution_snapshot() if j["entity_type"] == "job"] if store else []
    counts = Counter(j["state"] for j in jobs)
    lines.append("Jobs: " + (" | ".join([f"total: {len(jobs)}"] + [f"{k.replace('_', ' ')}: {v}" for k, v in sorted(counts.items())]) if store else "unknown"))
    running, finished, allocated = [], [], []
    for job in jobs:
        facts = json.loads(job["state_json"])
        status, spec = facts.get("status") or {}, job["spec"]
        cores = (spec.get("resource_limits") or status.get("resource_limits") or {}).get("cpu_cores")
        metadata = spec.get("metadata") or {}
        label = metadata.get("label") or metadata.get("software_id") or spec.get("action_id") or spec.get("job_type", "")
        label = " ".join(str(label).split())[:70]
        text = f"  {job['entity_id'][:16]} {label} | CPU cores: {count(cores)}"
        if job["state"] in {"running", "launching"}:
            allocated.append(cores)
            seconds = age(status.get("started_at"), now)
            running.append((seconds or 0, text + f" | Running for {duration(seconds)}"))
        elif status.get("finished_at"):
            seconds = status.get("duration_seconds")
            text += f" | {job['state'].replace('_', ' ')} | Duration: {duration(seconds)}"
            cpu = status.get("resource_usage") or {}
            if seconds and cpu.get("user_cpu_seconds") is not None and cpu.get("system_cpu_seconds") is not None:
                average = (cpu["user_cpu_seconds"] + cpu["system_cpu_seconds"]) / seconds
                text += f" | Average cores used: {average:.1f}" + (" (records may be incomplete)" if job["state"] in {"cancelled", "timeout"} else "")
            finished.append((status["finished_at"], text))
    budget = meta.get("resource_budget") or {}
    allocated_total = sum(allocated) if store and all(n is not None for n in allocated) else None
    lines.append(f"CPU cores allocated to running and launching jobs: {count(allocated_total)}/{count(budget.get('cpu_cores'))} (not actual utilization)")
    for title, items in [("Running", running), ("Recently finished", finished)]:
        if items:
            lines.append(title + (f" (showing {min(3, len(items))}/{len(items)})" if items is running else "") + ":")
            lines.extend(text for _, text in sorted(items, reverse=True)[:3])
    scoring = read_scoring_status(workspace)
    if judging or scoring["evaluation_status"] != "not_started":
        judge_usage = scoring.get("judge_usage") or {}
        from ..provenance.results import published_score
        score = published_score(workspace).get("score")
        score_state = "preparing" if judging and scoring["evaluation_status"] == "not_started" else scoring["evaluation_status"]
        lines.append(f"Grading: {score_state} | Recorded requests: {count(judge_usage.get('request_count'))}"
                     + (f" | Published score: {score:g}" if score is not None else ""))
    error = scoring.get("evaluation_reason") if judging or state == "completed" else manifest.get("error") or meta.get("error")
    if error:
        message = error.get("message", error) if isinstance(error, dict) else error
        lines.append("Error: " + " ".join(str(redact_trace_value(message)).split())[:300])
    return redact_trace_value("\n".join(lines))
