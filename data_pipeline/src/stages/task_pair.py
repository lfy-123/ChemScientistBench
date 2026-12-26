"""Deterministic public views of one scientific task and one evaluation.

This stdlib-only module is also installed as a private Judge preview tool.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

PAIR_VERSION = "shared-core-task-pair/v1-20261015"
AR = "autonomous_research"
PR = "paper_reproduction"
MODES = (AR, PR)


def reproduction_text(core: Path) -> str:
    task = (core / AR / "task.md").read_text()
    protocol = json.loads((core / "evaluation/reproduction_protocol.json").read_text())
    guidance = protocol.get("guidance_markdown", "").strip()
    if not guidance or not protocol.get("statements"):
        raise ValueError("paired tasks require source-bound author guidance")
    boundary = "## Public inputs and scientific boundaries"
    if task.count(boundary) != 1:
        raise ValueError("shared task requires one public-input section")
    return task.replace(boundary, guidance + "\n\n" + boundary, 1)


def file_hashes(root: Path, *, exclude: tuple[str, ...] = ()) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and p.relative_to(root).as_posix() not in exclude}


def reproduction_public_hash(core: Path) -> str:
    rows = file_hashes(core / AR, exclude=("task_info.json",))
    rows["task.md"] = hashlib.sha256(reproduction_text(core).encode()).hexdigest()
    return hashlib.sha256(json.dumps(sorted(rows.items()), separators=(",", ":")).encode()).hexdigest()


def pair_findings(autonomous: Path, reproduction: Path) -> list[str]:
    findings = []
    for name in ("evaluation",):
        left, right = file_hashes(autonomous / name), file_hashes(reproduction / name)
        if not left or left != right:
            findings.append("paired_evaluation_mismatch")
    if file_hashes(autonomous / AR, exclude=("task.md", "task_info.json")) != file_hashes(
            reproduction / PR, exclude=("task.md", "task_info.json")):
        findings.append("paired_public_inputs_or_submission_mismatch")
    try:
        if (reproduction / PR / "task.md").read_text() != reproduction_text(autonomous):
            findings.append("paired_task_difference_exceeds_author_guidance")
        a = json.loads((autonomous / AR / "task_info.json").read_text())
        b = json.loads((reproduction / PR / "task_info.json").read_text())
        if a.pop("task_type") != AR or b.pop("task_type") != PR or a != b:
            findings.append("paired_metadata_mismatch")
        if (autonomous / "paper_route.md").read_bytes() != (reproduction / "paper_route.md").read_bytes():
            findings.append("paired_private_route_mismatch")
    except (OSError, ValueError, KeyError) as exc:
        findings.append("paired_artifact_invalid:" + str(exc))
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the exact guided task from its private shared core.")
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(reproduction_text(args.candidate))
