"""Build and publish both modes from a single audited scientific core."""
from __future__ import annotations

from pathlib import Path
from collections import Counter
from uuid import uuid4

from src.agents.workspace import copytree_exact, make_writable, write_manifest
from src.contracts import read_json, write_json, write_jsonl
from src.stages.phase_gate import finalize_control_receipt
from src.stages.task_pair import AR, MG, MODES, PAIR_VERSION, pair_findings, write_method_guided


def derive_method_guided(core: Path, destination: Path) -> Path:
    """Only the task's route reference, route file and mode metadata may change."""
    copytree_exact(core, destination)
    make_writable(destination)
    (destination / AR).rename(destination / MG)
    write_method_guided(core, destination / MG)
    for relative in (f"{MG}/task_info.json", "workflow_review.json", "construction_receipt.json", "stage06_handoff.json"):
        path = destination / relative
        if path.is_file():
            value = read_json(path)
            value["task_type"] = MG
            for key in ("release_modes", "allowed_outputs"):
                if key in value:
                    value[key] = [MG]
            write_json(path, value)
    findings = pair_findings(core, destination)
    if findings:
        raise ValueError("; ".join(findings))
    return destination


def build_paired_tasks(kwargs):
    from src.stages.stage06_task_builder.stage import _run_stage06_mode, STAGE06_DIRECTORY
    from src.stages.task_modes import aggregate_modes
    workspace = Path(kwargs["workspace"])
    if not kwargs["candidates"]:
        return aggregate_modes({m: {"records": [], "summary": {}} for m in MODES},
                               stage="stage06", directory=STAGE06_DIRECTORY, workspace=workspace, run_id=kwargs["run_id"])
    core = _run_stage06_mode(**{**kwargs, "config": {**kwargs["config"], "task_mode": AR},
                               "workspace": workspace / "task_modes" / AR})
    guided = []
    for record in core["records"]:
        row = {**record, "task_type": MG, "release_modes": []}
        if record.get("handoff_ready"):
            try:
                target = workspace / "task_modes" / MG / STAGE06_DIRECTORY / "provisional_tasks" / record["paper_id"]
                derive_method_guided(Path(record["handoff_path"]), target)
                gate = finalize_control_receipt("synthesis", target, target / "construction_receipt.json",
                                                Path(record["source_snapshot_path"]) / "evidence_index.json")
                if gate["status"] != "passed":
                    raise ValueError("; ".join(gate["findings"]))
                write_manifest(target, target / "candidate_manifest.json")
                row.update(constructed_path=str(target), handoff_path=str(target), release_modes=[MG],
                           mode_generation_strategy=PAIR_VERSION, derived_from=record["handoff_path"])
            except (OSError, ValueError, KeyError) as exc:
                row.update(decision="technical_blocked", handoff_ready=False, processing_status="failed",
                           failure_class="paired_projection_invalid", error={"message": str(exc)})
        guided.append(row)
    directory = workspace / "task_modes" / MG / STAGE06_DIRECTORY
    write_jsonl(directory / "build_results.jsonl", guided)
    result = aggregate_modes({AR: core, MG: {"records": guided, "summary": {"mode_generation_strategy": PAIR_VERSION}}},
                             stage="stage06", directory=STAGE06_DIRECTORY, workspace=workspace, run_id=kwargs["run_id"])
    return result


def audit_paired_tasks(kwargs):
    from src.stages.stage07_task_judge.stage import _run_stage07_mode, STAGE07_DIRECTORY
    from src.stages.stage07_task_judge.package import assemble_paired_release, write_release_manifest
    from src.stages.task_modes import aggregate_modes, resume_workspaces_for_mode
    workspace = Path(kwargs["workspace"])
    records = []
    for record in kwargs["build_records"]:
        if record.get("all_modes_ready") and set(record.get("mode_results", {})) == set(MODES):
            records.append(record["mode_results"][AR])
        elif record.get("handoff_ready"):
            raise ValueError("Stage07 requires a complete shared-core pair")
    release = workspace / "release"
    staged = workspace / f".release-{uuid4().hex}"

    def publish(rows):
        write_release_manifest(release_root=staged, run_id=kwargs["run_id"], records=rows)
        previous = workspace / f"release.previous-{uuid4().hex}"
        if release.exists():
            release.rename(previous)
        try:
            staged.rename(release)
        except OSError:
            if previous.exists():
                previous.rename(release)
            raise

    core = _run_stage07_mode(**{**kwargs, "build_records": records,
        "config": {**kwargs["config"], "task_mode": AR},
        "workspace": workspace / "task_modes" / AR,
        "resume_workspace_by_paper": resume_workspaces_for_mode(kwargs.get("resume_workspace_by_paper"), AR)}
    ) if records else {"records": [], "summary": {}}
    guided = []
    for row in core["records"]:
        peer = {**row, "task_type": MG, "release_modes": [], "publish_ready": False}
        if row.get("audit_ready"):
            try:
                autonomous = Path(row["audited_task_path"])
                guided_root = workspace / "task_modes" / MG / STAGE07_DIRECTORY / "audited_tasks" / row["paper_id"]
                derive_method_guided(autonomous, guided_root)
                result = assemble_paired_release(pair_roots={AR: autonomous, MG: guided_root},
                                                 release_root=release, staged_root=staged, paper_id=row["paper_id"])
                if result["status"] != "passed":
                    raise ValueError("; ".join(result["findings"]))
                for mode, target in ((AR, row), (MG, peer)):
                    target.update(publish_ready=True, passed=True, release_modes=[mode],
                                  publication_state="approved_ready", release_report={**result, "tasks": {mode: result["tasks"][mode]}},
                                  final_task_paths={mode: result["tasks"][mode]["path"]}, paired_core_audit=True)
                peer["audited_task_path"] = str(guided_root)
            except (OSError, ValueError, KeyError) as exc:
                for target in (row, peer):
                    target.update(decision="technical_blocked", publish_ready=False, passed=False,
                                  release_modes=[], failure_class="paired_release_invalid", error={"message": str(exc)})
        guided.append(peer)
    # Do not advertise a new audit if replacing the release rolls back.
    publish([row for pair in zip(core["records"], guided, strict=True) for row in pair])
    mode_results = {AR: core, MG: {"records": guided, "summary": {}}}
    for mode, outcome in mode_results.items():
        write_jsonl(workspace / "task_modes" / mode / STAGE07_DIRECTORY / "audit_results.jsonl", outcome["records"])
        counts = Counter(r["decision"] for r in outcome["records"])
        outcome["summary"].update(papers=len(outcome["records"]), decisions=dict(counts),
            publish_ready=sum(r.get("publish_ready", False) for r in outcome["records"]),
            approved=counts["approved"], approved_with_repairs=counts["approved_with_repairs"],
            technical_blocked=counts["technical_blocked"], rejected_scientific_unrepairable=counts["rejected_scientific_unrepairable"],
            mode_generation_strategy=PAIR_VERSION)
        write_json(workspace / "task_modes" / mode / STAGE07_DIRECTORY / "stage_summary.json", outcome["summary"])
    return aggregate_modes(mode_results,
                             stage="stage07", directory=STAGE07_DIRECTORY, workspace=workspace, run_id=kwargs["run_id"])
