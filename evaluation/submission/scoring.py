"""Independent, resumable grading. No workspace scores are republished."""
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

from chemistry_toolbox.src.recovery_io import file_lock
from evaluation.provenance.results import submission_hash
from evaluation.settings import PROJECT_ROOT
from . import JUDGES, PROVIDERS, ROUNDS

CACHE = PROJECT_ROOT / ".cache" / "submission-grading"


def grading_root(workspace, package, submission):
    return CACHE / workspace.name / package / submission


def connection(model):
    prefix = "CSB_JUDGE_" + PROVIDERS[JUDGES.index(model)]
    url = os.environ.get(prefix + "_API_URL", "").strip()
    key = os.environ.get(prefix + "_API_KEY", "").strip()
    parsed = urlsplit(url)
    if (not key or parsed.scheme not in {"http", "https"} or not parsed.hostname
            or parsed.username or parsed.password or parsed.query or parsed.fragment):
        raise ValueError(f"Set {prefix}_API_URL and {prefix}_API_KEY for {model}")
    return url, key


def grade(job):
    """One process per active round. The native judge owns its private checkpoint."""
    from evaluation.scoring.service import rules_hash, score_workspace
    workspace, package, digest, model, slot = job
    output = grading_root(workspace, package, digest) / model / f"round_{slot:02}"
    if model not in JUDGES or not 1 <= slot <= ROUNDS:
        raise ValueError("Invalid judge or round")
    meta = json.loads((workspace / "_meta.json").read_text())
    rules = workspace / ".runtime/task_snapshot"
    if (meta["status"] not in {"completed", "budget_exhausted"} or meta["run_id"] != workspace.name
            or rules_hash(workspace, meta, rules) != package or submission_hash(workspace) != digest):
        raise ValueError("Run or scoring inputs changed; rescan")
    url, key = connection(model)
    output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    config = output / "config.json"
    if config.exists() and json.loads(config.read_text()).get("judge_base") != url:
        raise ValueError("Cannot resume grading with a different endpoint")
    with file_lock(output.with_suffix(".lock"), blocking=False):
        verdict = output / "verdict.json"
        if verdict.exists() and json.loads(verdict.read_text()).get("status") == "scored":
            return "cached"
        os.environ["CSB_SUBMISSION_JUDGE_KEY"] = key
        try:
            row = score_workspace(workspace, output_dir=output, rules_root=rules,
                                  publish=False, resume=output.exists(),
                                  judge={"model": model, "base_url": url, "reasoning_effort": "high",
                                         "api_key_env": "CSB_SUBMISSION_JUDGE_KEY"})
        finally:
            os.environ.pop("CSB_SUBMISSION_JUDGE_KEY", None)
        return row["status"]
