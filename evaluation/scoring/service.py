"""Native-agent grading of frozen scientific evidence."""
from datetime import datetime, timezone
import gzip
import json
import os
from pathlib import Path
import shutil
import uuid

from chemistry_toolbox.src.recovery_io import atomic_json, control_directory, file_hash, file_lock
from chemistry_toolbox.mcp.execution_store import ExecutionStore
from chemistry_toolbox.src.execution_states import TERMINAL_STATES
from evaluation.execution.output_contract import validate_saved_submission
from evaluation.execution.provider_errors import normalize_error
from evaluation.provenance.evidence_archive import build_run_index, read_json, resolve_reference
from evaluation.provenance.results import write_workspace_results
from evaluation.repository import TaskRepository, get_run_workspace, load_task_package
from evaluation.settings import RESULTS_ROOT, judge_model
from .adapters import EvaluatorAdapterError, load_runtime_evaluation
from . import lightweight
from .native_judge import JudgePaused, run_agent
from .blind import Blind, check_view, public_file, private_view


def can_resume(directory, verdict):
    """Only reuse a judge session started with the current instructions."""
    stage = Path(directory) / "initial"
    prompt = stage / "prompt.txt"
    if verdict.get("status") == "scored":
        initial = read_json(stage / "initial_judgment.json")
        if not initial.get("items") or any(verdict.get(k) != initial[k] for k in ("items", "score")):
            return False
    if prompt.is_file():
        return prompt.read_text() == lightweight.INSTRUCTIONS
    # A new repeat can have frozen evidence but no judge session yet.
    return not verdict and not (stage / "native_session.json").exists() and not (stage / "initial_judgment.json").exists()


def _publish(workspace, result):
    atomic_json(workspace / "_scoring_attempt.json", result)
    if result["status"] == "scored":
        old = read_json(workspace / "_score.json")
        history = workspace / "_score_history.jsonl"
        with history.open("a") as stream:
            if old and history.stat().st_size == 0:
                stream.write(json.dumps(old, ensure_ascii=False) + "\n")
            if old.get("score_id") != result["score_id"]:
                stream.write(json.dumps(result, ensure_ascii=False) + "\n")
        atomic_json(workspace / "_score.json", result)
    write_workspace_results(workspace)


def _prepare(workspace, directory, rules_root, index):
    rules_root = rules_root or os.environ.get("RCB_SCORING_RULES_ROOT")
    meta = read_json(workspace / "_meta.json")
    if meta.get("status") not in {"completed", "budget_exhausted"}:
        raise ValueError("Research execution must finish before grading")
    if meta["status"] == "budget_exhausted":
        store = ExecutionStore.open_existing(workspace)
        if store is None or any(j["state"] not in TERMINAL_STATES for j in store.list_jobs()):
            raise ValueError("Budget-ended research must have a terminal execution ledger before grading")
    frozen = control_directory(workspace, meta["run_id"]) / "task_snapshot"
    rules = Path(rules_root) if rules_root else frozen if frozen.is_dir() else workspace.parent / "task_snapshot"
    if (rules / meta['paper_id'] / 'task_info.json').is_file():
        staged = directory / 'rules'
        shutil.copytree(rules / meta['paper_id'], staged / meta['task_type'] / meta['paper_id'], dirs_exist_ok=True)
        repository = TaskRepository([str(staged)])
    else:
        repository = TaskRepository([str(rules)])
    identity = dict(paper_id=meta["paper_id"], task_type=meta["task_type"], repository=repository)
    package, runtime = load_task_package(**identity), load_runtime_evaluation(**identity)
    truth = runtime.ground_truth
    blind = Blind(workspace, meta)
    evidence = private_view(directory) / "evidence"
    index = index or build_run_index(workspace)
    files = []
    for item in index["files"]:
        if not public_file(item["ref"]):
            continue
        blind.check_ref(item["ref"])
        if rules_root and item["ref"].startswith("task_snapshot/") and (
            "/evaluation/" in item["ref"] or item["ref"].endswith("/package_manifest.json")
        ):
            continue
        source = resolve_reference(index, item["ref"], item=item)
        if not source.is_file():
            continue
        target = evidence / item["ref"]
        target.parent.mkdir(parents=True, exist_ok=True)
        if item.get("encoding") == "gzip":
            with gzip.open(source, "rb") as src, target.open("wb") as dst:
                shutil.copyfileobj(src, dst)
        elif not target.exists():
            shutil.copyfile(source, target)
        blind.sanitize(target)
        files.append({"ref": item["ref"], "sha256": file_hash(target), "bytes": target.stat().st_size,
                      **{k: item.get(k) for k in ("role", "producer", "provenance")}})
    files = blind.clean(files)
    atomic_json(evidence / "task.json", blind.clean(truth))
    atomic_json(evidence / "jobs.json", blind.clean(index["jobs"]))
    atomic_json(evidence / "files.json", files)
    prepared = {"blind_version": 1, "truth": truth, "files": files, "task_package_content_sha256": runtime.package_content_sha256,
                "rules_root": str(rules.resolve()),
                "submission_validation": validate_saved_submission(workspace, package.directory)}
    atomic_json(directory / "prepared.json", prepared)
    return prepared


def score_workspace(workspace, *, output_dir=None, rules_root=None, evidence_index=None, publish=True,
                    resume=False, stop_event=None, judge=None):
    judge = judge or {}
    workspace = Path(workspace).resolve()
    meta = read_json(workspace / "_meta.json")
    directory = Path(output_dir).resolve() if output_dir else RESULTS_ROOT / ".scoring" / workspace.name / (
        datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8])
    if directory.is_relative_to(workspace):
        raise ValueError("Judge output must be outside the research workspace")
    directory.mkdir(parents=True, exist_ok=resume)
    with file_lock(directory / ".lock", blocking=False):
        config = read_json(directory / "config.json") if resume else {}
        if config and (config["workspace"] != str(workspace) or config["run_id"] != meta["run_id"]):
            raise ValueError("This Judge session belongs to another workspace")
        saved = read_json(directory / "verdict.json") if resume else {}
        if resume and not can_resume(directory, saved):
            raise ValueError("Incompatible judge session; use a new scoring directory")
        if saved.get("status") == "scored":
            if not config or saved.get("run_id") != meta["run_id"] or saved.get("score_id") != config["score_id"]:
                raise ValueError("Saved verdict does not belong to this judge session")
            if publish:
                _publish(workspace, saved)
            return saved
        defaults = {"score_id": directory.name, "run_id": meta["run_id"], "workspace": str(workspace),
            "judge_model": judge_model(judge),
            "judge_base": judge.get("base_url") or os.getenv("JUDGE_API_BASE", ""),
            "reasoning_effort": judge.get("reasoning_effort") or os.getenv("JUDGE_REASONING_EFFORT", "high"),
            "context_window_tokens": 500000, "auto_compact_token_limit": 400000}
        config = {key: config.get(key, value) for key, value in defaults.items()} | {
            key: config[key] for key in ("repeat_round", "repeat_of_score_id", "publish") if key in config
        }
        atomic_json(directory / "config.json", config)
        config["api_key_env"] = judge.get("api_key_env") or "JUDGE_API_KEY"
        result = {"score_id": config["score_id"], "run_id": meta["run_id"], "paper_id": meta["paper_id"],
            "task_type": meta["task_type"], "score": None, "normalized_score": None, "execution_status": meta["status"],
            "scoring_directory": str(directory), "judge_model": config["judge_model"]}
        if publish:
            atomic_json(workspace / "_scoring_attempt.json", {**result, "status": "running", "evaluation_status": "running"})
        try:
            prepared = read_json(directory / "prepared.json") if resume else {}
            if prepared and prepared.get('blind_version') != 1:
                raise ValueError("Legacy non-blind review; prepare a new scoring directory")
            prepared = prepared or _prepare(workspace, directory, rules_root, evidence_index)
            view = private_view(directory)
            evidence = view / "evidence"
            check_view(view, prepared['files'], Blind(workspace, meta))
            truth = prepared["truth"]
            stage = view / "initial"
            (stage / "evidence").mkdir(exist_ok=True)
            for source in evidence.iterdir():
                link = stage / "evidence" / source.name
                if source.name != "judge_schema.json" and not link.exists():
                    link.symlink_to(source)
            scored = lightweight.review(stage, config, truth, run_agent, stop_event)
            changed = [f["ref"] for f in prepared["files"] if file_hash(evidence / f["ref"]) != f["sha256"]]
            if changed:
                raise ValueError("Evidence changed during grading: " + str(changed[:5]))
            result.update(scored, status="scored", evaluation_status="scored", error=None,
                task_package_content_sha256=prepared["task_package_content_sha256"],
                submission_status="valid" if prepared["submission_validation"]["valid"] else "invalid")
            result["evaluated_outcome"] = result["whole_case_verdict"]
            atomic_json(directory / "judge_output.json", scored["items"])
        except EvaluatorAdapterError as exc:
            result.update(status="judge_error", evaluation_status="judge_error", error=str(exc))
        except (RuntimeError, KeyboardInterrupt) as exc:
            error = exc.provider_error if isinstance(exc, JudgePaused) else normalize_error(exc, source='judge')
            if isinstance(exc, KeyboardInterrupt):
                error.update(retryable=False, message='Judge interrupted by operator')
            result.update(status="suspended_infrastructure", evaluation_status="suspended_infrastructure", error=str(exc),
                          provider_error=error)
        except (ValueError, OSError, KeyError, TypeError) as exc:
            result.update(status="judge_error", evaluation_status="judge_error", error=f"{type(exc).__name__}: {exc}")
        session = read_json(directory / "initial/native_session.json")
        usage = session.get("usage") or {}
        prompt, completion = usage.get("input_tokens"), usage.get("output_tokens")
        total = usage.get("total_tokens")
        if total is None and type(prompt) is int and type(completion) is int:
            total = prompt + completion
        result.update(scored_at=datetime.now(timezone.utc).isoformat(),
            judge_usage={"completed_turns": session.get("turns"),
                         "request_count": usage.get("request_count"),
                         "prompt_tokens": prompt, "completion_tokens": completion, "total_tokens": total,
                         "cached_input_tokens": usage.get("cached_input_tokens"),
                         "reasoning_output_tokens": usage.get("reasoning_output_tokens"),
                         "source": "codex_native_sessions", "stages": {"initial": session}})
        atomic_json(directory / "verdict.json", result)
        if publish:
            _publish(workspace, result)
        return result


def score_run(run_id):
    workspace = get_run_workspace(run_id)
    return {"error": "Workspace not found"} if workspace is None else score_workspace(workspace)
