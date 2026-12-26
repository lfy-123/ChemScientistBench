"""Paper-level accounting: both views must be ready before a paper can advance."""
from pathlib import Path
from src.contracts import TASK_MODES, TASK_TYPE, decision_counts, read_json, record_header, write_json, write_jsonl


def selected_modes(config):
    modes = config.get("output_modes", list(TASK_MODES))
    if (not isinstance(modes, list) or not modes or any(m not in TASK_MODES for m in modes)
            or len(set(modes)) != len(modes)):
        raise ValueError("output_modes must be a nonempty unique list of supported task modes")
    return [m for m in TASK_MODES if m in modes]


def resume_workspaces_for_mode(workspaces, mode):
    """A paired recovery must never seed one mode with the other's audit tree."""
    selected = {}
    for paper, value in (workspaces or {}).items():
        if isinstance(value, dict):
            path = value.get(mode)
        else:
            receipt = Path(value) / "outputs" / "audit_receipt.json"
            if not receipt.is_file():
                raise ValueError("Paired recovery without a prior receipt requires {paper_id: {task_mode: workspace}}")
            path = value if read_json(receipt).get("task_type") == mode else None
        if path:
            selected[paper] = path
    return selected


def aggregate_modes(results, *, stage, directory, workspace, run_id):
    by_paper = {}
    for mode, result in results.items():
        for row in result["records"]:
            by_paper.setdefault(row["paper_id"], {})[mode] = {**row, "task_type": mode}
    records = []
    success_key = "handoff_ready" if stage == "stage06" else "publish_ready"
    for paper, modes in sorted(by_paper.items()):
        ready_modes = [mode for mode, row in modes.items() if row.get(success_key)]
        complete = set(ready_modes) == set(TASK_MODES)
        available = ready_modes if complete else []
        representative = next((modes[m] for m in available), next(iter(modes.values())))
        row = {**representative, "task_type": TASK_TYPE, "mode_results": modes,
               "requested_modes": list(results), "release_modes": available,
               "all_modes_ready": complete}
        row[success_key] = bool(available)
        row["passed"] = bool(available) if stage == "stage07" else False
        if available:
            row["decision"] = ("provisional_constructed" if stage == "stage06" else
                               "approved_with_repairs" if any(modes[m].get("decision") == "approved_with_repairs" for m in available) else "approved")
        elif any(r.get("decision") == "technical_blocked" for r in modes.values()):
            row["decision"] = "technical_blocked"
        else:
            row["decision"] = "scientific_rejection" if stage == "stage06" else "rejected_scientific_unrepairable"
            row["pair_rejection_reason"] = "Both modes must be scientifically valid and ready"
        row["models_returned"] = sorted({m for r in modes.values() for m in r.get("models_returned", [])})
        row["fallback_used"] = any(r.get("fallback_used", False) for r in modes.values())
        if stage == "stage07":
            row["release_report"] = {"status": "passed" if available else "failed", "release_modes": available,
                "tasks": {m: report for r in modes.values() for m, report in (r.get("release_report") or {}).get("tasks", {}).items()}}
            row["final_task_paths"] = {m: report["path"] for m, report in row["release_report"]["tasks"].items()
                                       if m in available and report.get("status") == "passed"}
        records.append(row)
    root = Path(workspace) / directory
    write_jsonl(root / ("build_results.jsonl" if stage == "stage06" else "audit_results.jsonl"), records)
    counts = decision_counts(records)
    summary = {**record_header(run_id=run_id, stage=stage), "papers": len(records),
               "task_modes": list(results), "decisions": decision_counts(records),
               "paper_ids": sorted(by_paper), "mode_generation_strategy": "shared-core-task-pair/v1-20261015",
               "provisional_constructed": counts.get("provisional_constructed", 0),
               "approved": counts.get("approved", 0),
               "approved_with_repairs": counts.get("approved_with_repairs", 0),
               "scientific_rejection": counts.get("scientific_rejection", 0),
               "rejected_scientific_unrepairable": counts.get("rejected_scientific_unrepairable", 0),
               "technical_blocked": sum(any(m.get("decision") == "technical_blocked" for m in r["mode_results"].values()) for r in records),
               "publish_ready": sum(bool(r.get("publish_ready")) for r in records),
               "ready_tasks": sum(len(r["release_modes"]) for r in records),
               "partial_mode_papers": sum(bool(r["release_modes"]) and not r["all_modes_ready"] for r in records),
               "all_modes_ready": sum(r["all_modes_ready"] for r in records),
               "models_returned": sorted({m for r in records for m in r["models_returned"]}),
               "fallback_used": any(r["fallback_used"] for r in records),
               "modes": {m: r["summary"] for m, r in results.items()}}
    if stage == "stage07":
        summary["release_path"] = str(Path(workspace) / "release")
    write_json(root / "stage_summary.json", summary)
    return {"records": records, "summary": summary}
