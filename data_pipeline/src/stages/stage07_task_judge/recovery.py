"""Revalidate saved approved audits and publish them without new model calls.

Original results and workspaces remain immutable. A new output directory records
the recovery; scientific rejections and incomplete reviews are never promoted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tempfile
from collections import Counter
from pathlib import Path

import jsonschema

from src.agents.schemas import STAGE07_SINGLE_MODE_AUDIT_SCHEMA
from src.agents.workspace import copytree_exact, make_writable, write_manifest
from src.contracts import now_utc, read_json, write_json, write_jsonl
from src.stages.phase_gate import snapshot_sha256
from src.stages.stage07_task_judge.package import assemble_paired_release, preflight_release_validator, write_release_manifest
from src.stages.paired_tasks import derive_method_guided
from src.stages.task_pair import AR, MG, MODES
from src.stages.stage07_task_judge.stage import _sanitize_agent_candidate, _validate_stage06_handoff
from src.stages.stage07_task_judge.validation import APPROVED_AUDIT_DECISIONS, external_audit_gate, validate_audit_receipt


def saved_workspace(result_path: Path, record: dict) -> Path:
    declared = (record.get("agent_run") or {}).get("workspace")
    if declared:
        return Path(declared)
    canonical = read_json(result_path.parent / "audited_tasks" / record["paper_id"] / "stage07_audit.json")
    matches = [p.parent.parent for p in result_path.parent.glob("workspaces/*/attempt-*/outputs/audit_receipt.json")
               if read_json(p) == canonical]
    if not matches:
        raise ValueError("No saved workspace matches the canonical approved audit")
    return max(matches, key=lambda p: p.stat().st_mtime)


def recover_one(result_path: Path, output: Path) -> dict:
    previous = json.loads(result_path.read_text().splitlines()[-1])
    paper = previous["paper_id"]
    mode = result_path.parents[1].name
    if previous["decision"] not in {"technical_blocked", "approved", "approved_with_repairs"}:
        raise ValueError("Recovery cannot promote a scientific rejection")
    workspace = saved_workspace(result_path, previous)
    build_path = result_path.parents[1] / "stage_06_task_construction/build_results.jsonl"
    build = json.loads(build_path.read_text().splitlines()[-1])
    if build.get("run_id") != previous["run_id"] or build.get("paper_id") != paper:
        raise ValueError("Stage06 handoff and audit belong to different runs or papers")
    if build.get("decision") != "provisional_constructed" or build.get("handoff_ready") is not True:
        raise ValueError("Recovery requires a valid Stage06 handoff")
    candidate, source = Path(build["handoff_path"]), Path(build["source_snapshot_path"])
    error = _validate_stage06_handoff(candidate=candidate, source=source, record=build, paper_id=paper, mode=mode)
    if error:
        raise ValueError(error)
    source_hash = snapshot_sha256(source)
    if source_hash != build["source_snapshot_tree_hash"] or source_hash != snapshot_sha256(workspace / "inputs/source"):
        raise ValueError("Recovery requires identical immutable source")
    # Compare the exact sanitized candidate the Judge was given. Only this
    # small tree is copied; PDFs and parsed sources remain in their old store.
    with tempfile.TemporaryDirectory(dir=output) as temporary:
        expected = Path(temporary) / "candidate"
        copytree_exact(candidate, expected)
        make_writable(expected)
        _sanitize_agent_candidate(expected)
        if snapshot_sha256(expected) != snapshot_sha256(workspace / "inputs/candidate"):
            raise ValueError("Recovery requires identical immutable candidate")
    receipt_path = workspace / "outputs/audit_receipt.json"
    receipt = read_json(receipt_path)
    if receipt.get("audit_decision") not in APPROVED_AUDIT_DECISIONS:
        raise ValueError("Saved scientific audit did not approve this task")
    jsonschema.validate(receipt, STAGE07_SINGLE_MODE_AUDIT_SCHEMA)
    artifact = validate_audit_receipt(receipt, paper_id=paper, workspace=workspace, mode=mode)
    gate = external_audit_gate(artifact, source_root=source, mode=mode)
    if gate["status"] != "passed" or receipt["output_manifest_sha256"] != gate["snapshot_sha256"]:
        raise ValueError("Saved artifact failed external audit gate: " + str(gate["findings"]))
    audited = output / "audited_tasks" / mode / paper
    copytree_exact(artifact, audited)
    make_writable(audited)
    for name in ("paper_info.json", "stage06_handoff.json"):
        shutil.copy2(candidate / name, audited / name)
    write_json(audited / "stage07_audit.json", receipt)
    write_json(audited / "external_phase_gate_report.json", gate)
    write_json(audited / "paired_blind_reviews.json", {
        AR: read_json(workspace / "final_blind_review.json"),
        MG: read_json(workspace / "final_paired_blind_review.json"),
    })
    write_manifest(audited, audited / "audit_manifest.json")
    # Keep the original receipt and model trace as provenance. No new model
    # approval is claimed by this deterministic recovery.
    trace = workspace / "_bridge_trace.jsonl"
    calls = [json.loads(line) for line in trace.read_text().splitlines() if line.strip()] if trace.is_file() else []
    models = sorted({row["model_returned"] for row in calls if row.get("model_returned")})
    efforts = sorted({row["request"]["reasoning_effort"] for row in calls if (row.get("request") or {}).get("reasoning_effort")})
    return {"paper_id": paper, "task_type": mode, "decision": receipt["audit_decision"],
            "audited_task_path": str(audited),
            "recovered_from": str(result_path), "original_error": previous.get("error"),
            "original_workspace": str(workspace), "original_audit_decision": receipt["audit_decision"],
            "original_receipt_sha256": hashlib.sha256(receipt_path.read_bytes()).hexdigest(),
            "source_snapshot_tree_hash": source_hash, "audited_artifact_sha256": gate["snapshot_sha256"],
            "original_models_returned": models, "original_reasoning_efforts": efforts,
            "new_model_calls": 0, "scientific_content_changed": False}


def recover_batch(source: Path, output: Path) -> dict:
    preflight = preflight_release_validator()
    source, output = source.resolve(), output.resolve()
    if source == output or source in output.parents or output in source.parents:
        raise ValueError("Recovery output must be separate from the original batch")
    if not (source / "papers").is_dir():
        raise ValueError("Expected the Stage06/07 batch output containing papers/")
    batch = read_json(source / "batch_status.json")
    cohort = set(batch["papers"]) - set(batch.get("pending_papers", []))
    selection = source / "selection_manifest.json"
    if selection.is_file():
        cohort.intersection_update(read_json(selection)["selected_paper_ids"])
    output.mkdir(parents=True, exist_ok=False)
    write_json(output / "release_preflight.json", preflight)
    records = []
    for root in sorted((source / "papers").iterdir()):
        paper = root.name
        manifest = root / "historical_input_manifest.json"
        if paper not in cohort or (root / "release_withdrawal.json").exists() or not manifest.is_file():
            continue
        current = read_json(manifest)
        if current.get("paper_id") != paper or not current.get("run_id"):
            continue
        summary = root / "late_stage_run_summary.json"
        if summary.is_file() and read_json(summary).get("stage07", {}).get("publication_status") == "withdrawn_by_user":
            continue
        modes = {}
        for path in root.glob("task_modes/*/stage_07_task_audit/audit_results.jsonl"):
            lines = path.read_text().splitlines()
            if not lines:
                continue
            previous = json.loads(lines[-1])
            mode = path.parents[1].name
            if (previous.get("run_id") == current["run_id"] and previous.get("paper_id") == paper
                    and previous.get("task_type") == mode):
                modes[mode] = (path, previous)
        if not any(row.get("decision") == "technical_blocked" for _, row in modes.values()):
            continue
        rejected_partner = any(row.get("decision") in {"scientific_rejection", "rejected_scientific_unrepairable"}
                               for _, row in modes.values())
        try:
            if set(modes) != set(MODES):
                raise ValueError("Cannot recover an incomplete pair")
            if any(row.get("decision") not in {"technical_blocked", "approved", "approved_with_repairs"} for _, row in modes.values()):
                raise ValueError("A scientifically rejected partner cannot be recovered as a lone task")
            row = recover_one(modes[AR][0], output)
            core = Path(row["audited_task_path"])
            peer = derive_method_guided(core, output / "audited_tasks" / MG / paper)
            release = assemble_paired_release(pair_roots={AR: core, MG: peer}, release_root=output / "release", paper_id=paper)
            if release["status"] != "passed":
                raise ValueError("Paired re-audit required: " + "; ".join(release["findings"]))
            recovered = [{**row, "task_type": mode, "audited_task_path": str(core if mode == AR else peer),
                          "publish_ready": True, "release_modes": [mode],
                          "release_report": {**release, "tasks": {mode: release["tasks"][mode]}}} for mode in MODES]
        except (OSError, ValueError, KeyError, jsonschema.ValidationError) as exc:
            recovered = [{"paper_id": paper, "task_type": mode,
                          "decision": "rejected_scientific_unrepairable" if rejected_partner else "technical_blocked", "publish_ready": False,
                          "error": f"{type(exc).__name__}: {exc}"} for mode in MODES]
        records.extend(recovered)
        write_jsonl(output / "audit_results.jsonl", records)
        print(paper, "paired publication", all(r["publish_ready"] for r in recovered), flush=True)
    write_release_manifest(release_root=output / "release", run_id=output.name, records=records)
    summary = {"checked_at": now_utc(), "source_run": str(source), "tasks": len(records),
               "published": sum(row["publish_ready"] for row in records),
               "decisions": dict(Counter(row["decision"] for row in records)),
               "new_model_calls": 0, "original_results_preserved": True}
    write_json(output / "recovery_summary.json", summary)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-run", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(recover_batch(args.source_run, args.output), indent=2))


if __name__ == "__main__":
    main()
