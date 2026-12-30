"""Deterministic public views of one scientific task and one evaluation.

This stdlib-only module is also installed as a private Judge preview tool.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .submission_contract import TASK_MODES as MODES
else:
    from submission_contract import TASK_MODES as MODES

PAIR_VERSION = "shared-core-task-pair/v1-20261015"
AR, MG = MODES


def method_guided_files(core: Path) -> dict[str, str]:
    task = (core / AR / "task.md").read_text()
    protocol = json.loads((core / "evaluation/method_guided_protocol.json").read_text())
    guidance = protocol.get("guidance_markdown", "").strip()
    if not guidance or not protocol.get("statements"):
        raise ValueError("paired tasks require source-bound author guidance")
    return {"task.md": task.rstrip() + """

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
""", "computational_route.md": guidance + "\n"}


def write_method_guided(core: Path, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    for name, contents in method_guided_files(core).items():
        (output / name).write_text(contents)


def public_files(mode: str) -> tuple[str, ...]:
    common = ("task.md", "submission_schema.json", "submission_guide.md")
    return (*common, "computational_route.md") if mode == MG else common


def file_hashes(root: Path, *, exclude: tuple[str, ...] = ()) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and p.relative_to(root).as_posix() not in exclude}


def method_guided_public_hash(core: Path) -> str:
    rows = file_hashes(core / AR, exclude=("task_info.json",))
    for name, contents in method_guided_files(core).items():
        rows[name] = hashlib.sha256(contents.encode()).hexdigest()
    return hashlib.sha256(json.dumps(sorted(rows.items()), separators=(",", ":")).encode()).hexdigest()


def pair_findings(autonomous: Path, guided_root: Path) -> list[str]:
    findings = []
    evaluation = file_hashes(autonomous / "evaluation")
    if not evaluation or evaluation != file_hashes(guided_root / "evaluation"):
        findings.append("paired_evaluation_mismatch")
    if (autonomous / AR / "computational_route.md").exists():
        findings.append("paired_author_guidance_exposed_to_autonomous_mode")
    if file_hashes(autonomous / AR, exclude=("task.md", "task_info.json")) != file_hashes(
            guided_root / MG, exclude=("task.md", "task_info.json", "computational_route.md")):
        findings.append("paired_public_inputs_or_submission_mismatch")
    try:
        for name, contents in method_guided_files(autonomous).items():
            if (guided_root / MG / name).read_text() != contents:
                findings.append(f"paired_guidance_mismatch:{name}")
        a = json.loads((autonomous / AR / "task_info.json").read_text())
        b = json.loads((guided_root / MG / "task_info.json").read_text())
        if a.pop("task_type") != AR or b.pop("task_type") != MG or a != b:
            findings.append("paired_metadata_mismatch")
        if (autonomous / "paper_route.md").read_bytes() != (guided_root / "paper_route.md").read_bytes():
            findings.append("paired_private_route_mismatch")
    except (OSError, ValueError, KeyError) as exc:
        findings.append("paired_artifact_invalid:" + str(exc))
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the exact guided task from its private shared core.")
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    write_method_guided(args.candidate, args.output)
