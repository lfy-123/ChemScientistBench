"""Assemble either audited task mode into the canonical release layout."""

from __future__ import annotations

import hashlib
import shutil
import uuid
import fcntl
import os
from pathlib import Path
from typing import Any

from src.agents.workspace import atomic_commit_tree, make_writable, prepare_clean_directory
from src.contracts import TASK_MODES, TASK_ARCHETYPE, read_json, write_json
from src.stages.evaluation_contract import CONCLUSION_SCORING_VERSION
from src.stages.phase_gate import run as run_phase_gate
from src.stages.stage07_task_judge import task_package

TASK_TYPE = "autonomous_research"
TASK_TYPES = TASK_MODES


def formal_validator_path() -> Path:
    return Path(task_package.__file__).resolve()


def preflight_release_validator() -> dict[str, str]:
    """Import dependencies before any paid synthesis/audit work begins."""
    if not callable(task_package.validate_task_package):
        raise TypeError("formal task package validator is not callable")
    path = formal_validator_path()
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def _paper_summary(paper_info: dict[str, Any]) -> dict[str, str]:
    return {
        key: str(paper_info.get(key) or "")
        for key in ("title", "doi", "journal", "publication_date")
    }


def _write_manifest(root: Path, *, paper_id: str, mode: str = TASK_TYPE) -> None:
    entries = task_package.package_payload_entries(root)
    manifest = task_package.PackageManifest(
        paper_id=paper_id, task_type=mode, entries=entries,
        package_content_sha256=task_package.package_content_hash(entries),
    )
    write_json(root / "package_manifest.json", manifest.model_dump(mode="json"))


def _export_scoring_rubric(evaluation: Path) -> None:
    """Project the audited final outcomes into the benchmark's judge format."""
    path = evaluation / "scoring_rules.json"
    scoring = read_json(path)
    if scoring.get("schema_version") != CONCLUSION_SCORING_VERSION:
        return  # The release gate reports unsupported versions.
    conclusions = read_json(evaluation / "reference_conclusions.json")["items"]
    by_id = {item["conclusion_id"]: item for item in conclusions}
    rubric = []
    for rule in scoring["rules"]:
        item = by_id[rule["reference_id"]]
        rubric.append({
            "id": item["conclusion_id"],
            "kind": "conclusion",
            "max_score": rule["max_points"],
            "description": item["statement"],
            "rule_ids": [rule["rule_id"]],
            "evidence_ids": item["evidence_ids"],
            "required_for_success": item["claim_role"] == "final",
        })
        rule.setdefault("partial_credit", {
            "mode": "judged", "description": rule["partial_credit_criteria"],
        })
    if "scientific_rubric" in scoring and scoring["scientific_rubric"] != rubric:
        raise ValueError("Existing scoring rubric conflicts with the audited conclusions")
    scoring["scientific_rubric"] = rubric
    write_json(path, scoring)


def _assemble_task(
    *, pair_root: Path, staging_root: Path, paper_id: str, paper_info: dict[str, Any], mode: str = TASK_TYPE
) -> dict[str, Any]:
    source = pair_root / mode
    destination = staging_root / "tasks" / mode / paper_id
    agent_input = destination / "agent_input"
    agent_input.mkdir(parents=True)

    for name in ("task.md", "submission_schema.json", "submission_guide.md"):
        source_path = source / name
        if not source_path.is_file():
            raise FileNotFoundError(f"missing public artifact: {name}")
        shutil.copy2(source_path, agent_input / name)
    if not (source / "data").is_dir():
        raise FileNotFoundError("missing public data directory")
    shutil.copytree(source / "data", agent_input / "data")

    shutil.copytree(pair_root / "evaluation", destination / "evaluation")
    try:
        _export_scoring_rubric(destination / "evaluation")
    except (FileNotFoundError, KeyError, TypeError, ValueError) as exc:
        return {"status": "failed", "findings": [f"scoring_rubric_export_failed:{exc}"]}

    task_info = read_json(source / "task_info.json")
    task_info["paper_id"] = paper_id
    task_info["task_type"] = mode
    task_info["paper"] = _paper_summary(paper_info)
    write_json(destination / "task_info.json", task_info)

    route_source = pair_root / "paper_route.md"
    if not route_source.is_file():
        raise FileNotFoundError("missing private paper route")
    shutil.copy2(route_source, destination / "paper_route.md")

    _write_manifest(destination, paper_id=paper_id, mode=mode)
    phase_report = run_phase_gate("release", destination, mode=mode)
    manifest = read_json(destination / "package_manifest.json")
    findings = list(phase_report["findings"])
    formal_report = task_package.validate_task_package(destination)
    findings.extend(formal_report.findings)
    diagnostics = list(phase_report.get("diagnostics", []))
    status = "failed" if findings else "passed"
    return {
        "paper_id": paper_id,
        "task_type": mode,
        "status": status,
        "findings": findings,
        "diagnostics": diagnostics,
        "validator_reports": {
            "formal_task_package": {
                "status": "failed" if formal_report.findings else "passed",
                "findings": list(formal_report.findings),
                "validator": preflight_release_validator(),
            },
            "autonomous_research_phase_gate": {
                "schema_version": phase_report.get("schema_version", ""),
                "status": phase_report["status"],
                "findings": phase_report["findings"],
                "diagnostics": phase_report.get("diagnostics", []),
                "snapshot_sha256": phase_report.get("snapshot_sha256", ""),
            },
        },
        "path": str(destination),
        "package_sha256": (manifest["package_content_sha256"] if status == "passed" else ""),
    }


def _write_paper_reference(*, pair_root: Path, destination: Path, paper_id: str) -> dict[str, Any]:
    """Reuse the private frozen source store instead of copying PDFs into each release."""
    from src.stages.phase_gate import snapshot_sha256
    source_info = read_json(pair_root / "paper_info.json")
    handoff = read_json(pair_root / "stage06_handoff.json")
    source_root = Path(handoff["source_snapshot_path"]).resolve()
    complete = read_json(source_root / "snapshot_complete.json")
    if complete.get("snapshot_hash") != handoff.get("snapshot_hash"):
        raise ValueError("release source snapshot identity changed")
    manifest = read_json(source_root / "source_manifest.json")
    originals = {r.get("document_id"): r for r in source_info.get("documents") or []}
    documents = []
    for row in manifest:
        if row.get("document_role") not in {"main_paper", "supplementary"}:
            continue
        materials = []
        original_hashes = {str(row["sha256"])} if row.get("sha256") else set()
        for item in row.get("materials") or []:
            path = (source_root / item["path"]).resolve()
            if not path.is_relative_to(source_root) or not path.is_file():
                raise ValueError("private normalized source missing or outside snapshot")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if item.get("sha256") and digest != item["sha256"]:
                raise ValueError("private source material hash changed")
            if item["kind"] in {"private_source_pdf", "private_source_original"} and item.get("sha256"):
                original_hashes.add(str(item["sha256"]))
            materials.append({"kind": item["kind"], "path": str(path), "sha256": digest})
        if len(original_hashes) > 1:
            raise ValueError("original source hash metadata conflicts")
        expected_original_hash = next(iter(original_hashes), None)
        original = originals.get(row["document_id"], {})
        raw = Path(original["source_path"]) if original.get("source_path") else None
        available = raw is not None and raw.is_file()
        # Recovered Stage04 documents can omit the top-level metadata digest.
        # The immutable snapshot already records the copied original's hash;
        # use that verified binding, never a newly computed unbound raw hash.
        if available and not expected_original_hash:
            raise ValueError("original source hash unavailable")
        if available and hashlib.sha256(raw.read_bytes()).hexdigest() != expected_original_hash:
            raise ValueError("original source hash changed")
        documents.append({"document_id": row["document_id"],
                          "document_type": "main_article" if row["document_role"] == "main_paper" else "supplementary_information",
                          "original_filename": row.get("file_name") or original.get("file_name") or (raw.name if raw else None),
                          "sha256": expected_original_hash,
                          "raw_source_available": available,
                          "raw_source_path": str(raw.resolve()) if available else None,
                          "normalized_sources": materials})
    if not any(r["document_type"] == "main_article" and r["normalized_sources"] for r in documents):
        raise FileNotFoundError("release requires traceable normalized main-article evidence")
    paper_info = {"paper_id": paper_id, **_paper_summary(source_info),
                  "publication_year": source_info.get("publication_year"),
                  "authors": source_info.get("authors") or [], "documents": documents,
                  "source_snapshot": {"path": str(source_root), "sha256": snapshot_sha256(source_root)}}
    write_json(destination / "paper_info.json", paper_info)
    return paper_info


def assemble_release_pair(
    *,
    pair_root: Path,
    release_root: Path,
    paper_id: str,
    release_modes: list[str] | None = None,
) -> dict[str, Any]:
    """Validate and publish one already-audited task mode."""

    if release_modes is None:
        release_modes = [read_json(pair_root / "workflow_review.json").get("task_type")]
    if len(release_modes) != 1 or release_modes[0] not in TASK_TYPES:
        return {
            "status": "failed",
            "findings": ["invalid_task_mode"],
            "tasks": {},
            "release_modes": [],
        }
    mode = release_modes[0]
    pair_root = pair_root.resolve()
    release_root = release_root.resolve()
    staging = prepare_clean_directory(
        release_root.parent / f".{release_root.name}-{paper_id}-{uuid.uuid4().hex[:8]}"
    )
    try:
        paper_destination = staging / "papers" / paper_id
        paper_info = _write_paper_reference(
            pair_root=pair_root, destination=paper_destination, paper_id=paper_id
        )
        report = _assemble_task(
            pair_root=pair_root,
            staging_root=staging,
            paper_id=paper_id,
            paper_info=paper_info,
            mode=mode,
        )
        if report["status"] != "passed":
            return {
                "status": "failed",
                "findings": report["findings"],
                "tasks": {mode: report},
                "release_modes": [],
            }

        task_destination = release_root / "tasks" / mode / paper_id
        atomic_commit_tree(paper_destination, release_root / "papers" / paper_id)
        atomic_commit_tree(
            staging / "tasks" / mode / paper_id,
            task_destination,
        )
        report["path"] = str(task_destination)
        validation_path = release_root / "validation" / mode / f"{paper_id}.json"
        write_json(
            validation_path,
            {
                "schema_version": "source-grounded-task-canonical-validator/v3",
                "pipeline_mode": TASK_TYPE,
                "task_type": mode,
                "paper_id": paper_id,
                "status": report["status"],
                "findings": report["findings"],
                "diagnostics": report["diagnostics"],
                "validators": report["validator_reports"],
                "package_sha256": report["package_sha256"],
                "task_path": f"tasks/{mode}/{paper_id}",
            },
        )
        return {
            "status": "passed",
            "findings": [],
            "paper_path": str(release_root / "papers" / paper_id),
            "tasks": {mode: report},
            "release_modes": [mode],
            "canonical_validator_report": str(validation_path),
        }
    finally:
        if staging.exists():
            make_writable(staging)
            shutil.rmtree(staging, ignore_errors=True)


def assemble_paired_release(*, pair_roots: dict[str, Path], release_root: Path, paper_id: str) -> dict[str, Any]:
    """Validate both modes before committing either, rolling back any I/O failure."""
    if (release_root.resolve().parent / "release_withdrawal.json").is_file():
        return {"status": "failed", "findings": ["publication_withdrawn_requires_new_synthesis"],
                "tasks": {}, "release_modes": []}
    from src.stages.task_pair import AR, MG, MODES, PAIR_VERSION, pair_findings
    from src.stages.stage07_task_judge.blind import public_tree_hash
    if set(pair_roots) != set(MODES):
        return {"status": "failed", "findings": ["incomplete_task_pair"], "tasks": {}}
    roots = {m: Path(p).resolve() for m, p in pair_roots.items()}
    findings = pair_findings(roots[AR], roots[MG])
    try:
        receipt = read_json(roots[AR] / "stage07_audit.json")
        checks = [r for r in receipt.get("audit_evidence", []) if r.get("type") == "paired_mode_review"]
        if (receipt.get("audit_decision") not in {"approved", "approved_with_repairs"}
                or len(checks) != 1 or checks[0].get("status") != "verified"
                or checks[0].get("shared_evaluation_valid") is not True):
            findings.append("paired_scientific_approval_missing")
        reviews = read_json(roots[AR] / "paired_blind_reviews.json")
        for mode in MODES:
            if (reviews[mode].get("status") != "passed" or reviews[mode].get("task_mode") != mode
                    or reviews[mode].get("public_tree_hash") != public_tree_hash(roots[mode] / mode)):
                findings.append("paired_final_blind_review_mismatch:" + mode)
    except (OSError, ValueError, KeyError):
        findings.append("paired_audit_evidence_missing")
    if findings:
        return {"status": "failed", "findings": findings, "tasks": {}, "release_modes": []}
    release_root = release_root.resolve()
    staging = prepare_clean_directory(release_root.parent / f".paired-{paper_id}-{uuid.uuid4().hex[:8]}")
    try:
        paper_info = _write_paper_reference(pair_root=roots[AR], destination=staging / "papers" / paper_id, paper_id=paper_id)
        reports = {mode: _assemble_task(pair_root=roots[mode], staging_root=staging, paper_id=paper_id,
                                        paper_info=paper_info, mode=mode) for mode in MODES}
        findings = [f"{m}:{finding}" for m, report in reports.items() for finding in report["findings"]]
        if findings:
            return {"status": "failed", "findings": findings, "tasks": reports, "release_modes": []}
        write_json(staging / "papers" / paper_id / "paired_audit.json", {
            "pair_contract": PAIR_VERSION, "audit_receipt": receipt, "blind_reviews": reviews,
            "shared_evaluation": True, "allowed_public_difference": "author_guidance_only"})
        paths = [Path("papers") / paper_id]
        for mode in MODES:
            reports[mode]["path"] = str(release_root / "tasks" / mode / paper_id)
            relative = Path("validation") / mode / f"{paper_id}.json"
            write_json(staging / relative, {**reports[mode], "pair_contract": PAIR_VERSION})
            paths.extend([Path("tasks") / mode / paper_id, relative])
        # The shared release manifest is written only after complete pairs are
        # returned. A failed second move must not leave a lone published mode.
        lock = release_root.parent / f".{release_root.name}.lock"
        with lock.open("a") as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            moved, backups = [], []
            try:
                for index, relative in enumerate(paths):
                    target = release_root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if target.exists():
                        backup = staging / "rollback" / str(index)
                        backup.parent.mkdir(parents=True, exist_ok=True)
                        os.replace(target, backup)
                        backups.append((backup, target))
                    os.replace(staging / relative, target)
                    moved.append(target)
            except OSError:
                for target in reversed(moved):
                    if target.is_dir():
                        make_writable(target)
                        shutil.rmtree(target)
                    else:
                        target.unlink(missing_ok=True)
                for backup, target in reversed(backups):
                    os.replace(backup, target)
                raise
        return {"status": "passed", "findings": [], "tasks": reports, "release_modes": list(MODES),
                "pair_contract": PAIR_VERSION, "paper_path": str(release_root / "papers" / paper_id)}
    finally:
        if staging.exists():
            make_writable(staging)
            shutil.rmtree(staging)


def write_release_manifest(
    *, release_root: Path, run_id: str, records: list[dict[str, Any]]
) -> None:
    published = [row for row in records if row.get("publish_ready")]
    modes_by_paper = {}
    for row in published:
        modes_by_paper.setdefault(row["paper_id"], set()).update(row.get("release_modes", [row.get("task_type")]))
    published = [row for row in published if modes_by_paper[row["paper_id"]] == set(TASK_TYPES)]
    tasks = []
    for row in published:
        for mode in row.get("release_modes", [row.get("task_type", TASK_TYPE)]):
            report = (row.get("release_report") or {}).get("tasks", {}).get(mode, {})
            if mode not in TASK_TYPES or report.get("status") != "passed":
                continue
            tasks.append({"paper_id": row["paper_id"], "task_type": mode,
                          "path": f"tasks/{mode}/{row['paper_id']}",
                          "package_sha256": report.get("package_sha256", ""),
                          "validator_report": f"validation/{mode}/{row['paper_id']}.json"})
    write_json(
        release_root / "release_manifest.json",
        {
            "release_id": run_id,
            "source_run_id": run_id,
            "pipeline_mode": TASK_TYPE,
            "task_type": TASK_TYPE,
            "task_modes": sorted({row["task_type"] for row in tasks}),
            "task_archetype": TASK_ARCHETYPE,
            "papers": [
                {"paper_id": paper_id, "path": f"papers/{paper_id}"}
                for paper_id in sorted({row["paper_id"] for row in published})
            ],
            "tasks": tasks,
        },
    )


__all__ = ["TASK_TYPES", "assemble_release_pair", "write_release_manifest"]
