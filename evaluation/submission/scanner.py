"""Locate immutable task snapshots and the first eligible rounds for each judge."""
import json
from pathlib import Path
import re

from evaluation.provenance.results import submission_hash
from evaluation.settings import TASKS_DIR
from . import JUDGES, ROUNDS
from .scoring import grading_root
from .validation import reject_reason


def read(file):
    return json.loads(file.read_bytes())


def catalog():
    table = (TASKS_DIR / "TASK_IDS.md").read_text()
    pairs = re.findall(r"\*\*(T\d\d)\*\*\s*\|\s*\x60(paper_[0-9a-f]+)\x60", table)
    mapping = {paper: tid for tid, paper in pairs}
    if set(mapping.values()) != {f"T{i:02}" for i in range(1, 41)}:
        raise ValueError("Invalid task ID table")
    return mapping


def collect_rounds(p, run):
    root = grading_root(p, run["task_package_content_sha256"], run["submission_sha256"])
    used = set()
    for model in JUDGES:
        records = run["rounds"][model]
        original = p / "scores" / model
        candidates = [(f, int(f.stem[6:]), False) for f in original.glob("round_*.json")
                      if f.stem[6:].isdigit()]
        for slot in range(1, ROUNDS + 1):
            f = root / model / f"round_{slot:02}" / "verdict.json"
            if f.is_file():
                candidates.append((f, slot, True))
        for f, number, external in sorted(candidates, key=lambda v: (v[2], v[1])):
            try:
                row = read(f)
                error = reject_reason(row, run, model)
                if not external and row.get("round") != number:
                    error = "wrong_round"
                if not error and (row["score_id"] in used or (external and number in records)):
                    error = "duplicate_round"
            except (OSError, ValueError, TypeError, KeyError, AttributeError):
                row, error = {}, "unreadable_round"
            if error or len(records) >= ROUNDS:
                run["excluded"].append(dict(model=model, number=number,
                                           source="supplement" if external else "workspace",
                                           reason=error or "extra_round"))
                continue
            used.add(row["score_id"])
            slot = number if external else len(records) + 1
            records[slot] = dict(row, source_round=number, round=slot,
                                 source="supplement" if external else "workspace")


def inspect(p, ids):
    from evaluation.scoring.service import rules_hash

    meta, result, cfg = (read(p / f) for f in ("_meta.json", "results.json", "config.json"))
    paper, mode = meta["paper_id"], meta["task_type"]
    if (paper not in ids or mode not in ("autonomous_research", "method_guided")
            or meta["run_id"] != p.name or not re.fullmatch(r"[\w.-]+", p.name)):
        raise ValueError(f"Unsupported task or run identity: {p.name}")
    agent, tools = result["agent"], result["tools"]
    model = agent["model"]
    effort = cfg.get(agent["framework"] + "_effort") or cfg.get("reasoning_effort")
    config = dict(model=model, framework=agent["framework"], effort=effort, mode=mode)
    for key in ("max_turns", "report_reserve", "timeout_seconds", "available_cpu_cores",
                "available_memory_mb", "available_gpu_count", "execution_mode"):
        config[key] = cfg.get(key)
    snapshot = p / ".runtime/task_snapshot"
    root = snapshot / mode / paper
    if not root.exists():
        root = snapshot / paper
    digest = rules_hash(p, meta, snapshot)
    maxima = {r["id"]: r["max_score"] for r in read(root / "evaluation/scoring_rules.json")["scientific_rubric"]}
    if sum(maxima.values()) != 100:
        raise ValueError(f"Invalid rubric for {p.name}")
    current = read(TASKS_DIR / mode / paper / "package_manifest.json")["package_content_sha256"]
    issues = []
    if result["task"]["paper_id"] != paper or result["task"]["package_content_sha256"] != digest:
        issues.append("task_package_mismatch")
    if meta["status"] not in ("completed", "budget_exhausted") or result["run"]["status"] != meta["status"]:
        issues.append("not_finished")
    if tools.get("active_execution_job_count"):
        issues.append("active_jobs")
    if not all((p / "report" / name).is_file() for name in ("report.md", "results.json")):
        issues.append("missing_report")
    old = result.get("score") or {}
    r = dict(workspace=p, run_id=p.name, task=ids[paper], paper_id=paper, task_type=mode,
             original_score=old.get("total") if old.get("available") else None,
             status=meta["status"], config=config, current_package=digest == current,
             task_package_content_sha256=digest, submission_sha256=submission_hash(p),
             maxima=maxima, issues=issues, rounds={name: {} for name in JUDGES}, excluded=[],
             usage=dict(time=result["run"].get("research_time"), tokens=result["tokens"]["agent"],
                        calls=tools.get("calls"), jobs=tools.get("execution_job_count"),
                        failed_jobs=tools.get("failed_execution_job_count")))
    collect_rounds(p, r)
    return r


def scan(directory, selected=(), mode=None):
    root = Path(directory).resolve()
    ids = catalog()
    dirs = [root] if (root / "_meta.json").is_file() else sorted(
        p for p in root.iterdir() if p.is_dir() and not p.is_symlink() and p.name.startswith(("AR-", "MG-")))
    if mode:
        dirs = [p for p in dirs if p.name.startswith(mode.upper() + "-")]
    if selected:
        dirs = [p for p in dirs if p.name in selected]
        if {p.name for p in dirs} != set(selected):
            raise ValueError("One or more selected runs were not found")
    if not dirs:
        raise ValueError("No AR or MG workspaces found")
    runs = sorted([inspect(p, ids) for p in dirs], key=lambda r: r["task"])
    if mode and any(r["task_type"] != {"ar": "autonomous_research", "mg": "method_guided"}[mode] for r in runs):
        raise ValueError("Run prefix and research mode disagree")
    return runs
