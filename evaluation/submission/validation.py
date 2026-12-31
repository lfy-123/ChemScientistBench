"""Validate raw records before computing a score."""
from math import isclose, isfinite

from . import JUDGES, OFFICIAL_JUDGES, ROUNDS


def valid_number(value):
    return type(value) in (float, int) and isfinite(value)


def reject_reason(row, run, model):
    if row.get("status") != "scored":
        return "not_scored"
    if row.get("submission_status") != "valid":
        return "invalid_submission"
    if not row.get("submission_sha256"):
        return "legacy_missing_submission_hash"
    for key in ("run_id", "task_type", "paper_id", "task_package_content_sha256", "submission_sha256"):
        if row.get(key) != run[key]:
            return "mismatched_" + key
    if row.get("judge_model") != model or model not in JUDGES:
        return "wrong_judge"
    if not isinstance(row.get("score_id"), str) or not row["score_id"]:
        return "missing_score_id"
    if not valid_number(row.get("score")) or row.get("score_max") != 100:
        return "invalid_total"
    values = {}
    for criterion in row.get("criteria") or ():
        key, value = criterion["id"], criterion["score"]
        maximum = run["maxima"].get(key)
        if (maximum is None or criterion.get("max_score") != maximum or key in values
                or not valid_number(value) or not 0 <= value <= maximum):
            return "invalid_criterion"
        values[key] = value
    if values.keys() != run["maxima"].keys() or not isclose(sum(values.values()), row["score"], abs_tol=1e-6):
        return "inconsistent_criteria"
    return None


def problems(runs, task_ids):
    issues = []
    if JUDGES != OFFICIAL_JUDGES:
        issues.append("nonstandard judge models; draft only")
    seen = set()
    for run in runs:
        task = run["task"]
        if task in seen:
            issues.append(task + ": duplicate task; select one run per task")
        seen.add(task)
        for reason in run["issues"]:
            issues.append(f"{task}: {reason}")
        if not run["current_package"]:
            issues.append(task + ": historical task snapshot; not the current release")
        if any(len(run["rounds"][m]) != ROUNDS for m in JUDGES):
            issues.append(task + ": incomplete judge panel")
    if len({tuple(r["config"].items()) for r in runs}) > 1:
        issues.append("mixed models, modes, effort or budgets")
    missing = sorted(set(task_ids) - seen)
    if missing:
        issues.append("missing tasks: " + ", ".join(missing))
    return issues
