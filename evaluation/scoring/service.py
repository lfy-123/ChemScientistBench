"""Native-agent grading of frozen scientific evidence."""
from datetime import datetime, timezone
import gzip
import os
from pathlib import Path
import shutil
from statistics import mean
import uuid

from chemistry_toolbox.src.recovery_io import atomic_json, control_directory, file_hash, file_lock
from chemistry_toolbox.mcp.execution_store import ExecutionStore
from chemistry_toolbox.src.execution_states import TERMINAL_STATES
from evaluation.contracts.task_package import package_content_hash, package_payload_entries
from evaluation.execution.output_contract import validate_saved_submission
from evaluation.execution.provider_errors import normalize_error
from evaluation.provenance.evidence_archive import build_run_index, read_json, resolve_reference
from evaluation.provenance.results import judge_directory_name, submission_hash, write_workspace_results
from evaluation.repository import TaskRepository, get_run_workspace
from evaluation.settings import judge_model
from .adapters import EvaluatorAdapterError, load_runtime_evaluation
from . import lightweight
from .native_judge import JudgePaused, run_agent
from .blind import Blind, check_view, finish_view, public_file, private_view


def rules_hash(workspace, meta, rules_root):
    root = Path(rules_root) if rules_root else control_directory(workspace, meta["run_id"]) / "task_snapshot"
    if not (root / meta["paper_id"] / "task_info.json").is_file():
        root = root / meta["task_type"]
    package = root / meta["paper_id"]
    digest = read_json(package / "package_manifest.json").get("package_content_sha256")
    if not digest:
        raise ValueError("Missing scoring task package manifest or content hash")
    if package_content_hash(package_payload_entries(package)) != digest:
        raise ValueError("Scoring task package content differs from its manifest")
    return digest


def can_resume(directory, verdict, current_hash, submission):
    """Reuse only the same instructions and scoring package."""
    prepared = read_json(directory / "prepared.json")
    if prepared and (prepared.get("blind_version") != 2 or prepared.get("task_package_content_sha256") != current_hash
                     or prepared.get("submission_sha256") != submission):
        return False
    stage = Path(directory) / "initial"
    prompt = stage / "prompt.txt"
    if verdict.get("status") == "scored":
        initial = read_json(stage / "initial_judgment.json")
        if (verdict.get("task_package_content_sha256") != current_hash or verdict.get("submission_sha256") != submission
                or not initial.get("items")
                or any(verdict.get(k) != initial.get(k) for k in ("items", "score"))):
            return False
    if prompt.is_file():
        return bool(prepared) and prompt.read_text() == lightweight.INSTRUCTIONS
    # A new repeat can have frozen evidence but no judge session yet.
    return not verdict and not (stage / "native_session.json").exists() and not (stage / "initial_judgment.json").exists()


def session_directory(workspace, model, *, create=False):
    root = control_directory(workspace, workspace.name) / "grading"
    parent = root / judge_directory_name(model)
    with file_lock(root / "scores.lock"):
        number = max((int(p.name[6:]) for p in parent.glob("round_*") if p.name[6:].isdigit()), default=0)
        if create:
            scores = workspace / "scores" / parent.name
            number = max(number, max((int(p.stem[6:]) for p in scores.glob("round_*.json")), default=0))
            number += 1
            (parent / f"round_{number:02}").mkdir(parents=True)
        return parent / f"round_{number:02}" if number else None


def _publish(workspace, result):
    control = control_directory(workspace, workspace.name)
    scores = workspace / "scores"
    with file_lock(control / "grading/scores.lock"):
        atomic_json(control / "scoring_attempt.json", result)
        if result["status"] == "scored":
            folder = scores / judge_directory_name(result["judge_model"])
            number = result.get("round")
            if not number:
                previous = {read_json(p).get("score_id"): int(p.stem[6:]) for p in folder.glob("round_*.json")}
                reserved = control / "grading" / folder.name
                latest = max((int(p.name[6:]) for p in reserved.glob("round_*") if p.name[6:].isdigit()), default=0)
                number = previous.get(result["score_id"], max(latest, max(previous.values(), default=0)) + 1)
            path = folder / f"round_{number:02}.json"
            if path.exists() and read_json(path)["score_id"] != result["score_id"]:
                raise ValueError("Score round already belongs to another session")
            atomic_json(path, {**result, "round": number})
            judges, usage = {}, []
            for path in sorted(scores.glob("*/round_*.json")):
                row = read_json(path)
                if (row.get("status") == "scored" and row.get("run_id") == result["run_id"]
                        and row.get("submission_sha256") == result["submission_sha256"]
                        and row.get("task_package_content_sha256") == result["task_package_content_sha256"]):
                    judges.setdefault(row["judge_model"], {})[str(row["round"])] = row["score"]
                    usage.append(row.get("judge_usage") or {})
            means = {name: mean(rounds.values()) for name, rounds in judges.items()}
            totals = {k: sum(u[k] for u in usage) for k in usage[0] if all(type(u.get(k)) is int for u in usage)}
            atomic_json(scores / "summary.json", {"run_id": result["run_id"], "judges": judges,
                        "submission_sha256": result["submission_sha256"],
                        "task_package_content_sha256": result["task_package_content_sha256"],
                        "means": means, "score": mean(means.values()), "judge_usage": totals})
        write_workspace_results(workspace)


def _prepare(workspace, directory, rules_root, index, submission):
    meta = read_json(workspace / "_meta.json")
    if meta.get("status") not in {"completed", "budget_exhausted"}:
        raise ValueError("Research execution must finish before grading")
    if meta["status"] == "budget_exhausted":
        store = ExecutionStore.open_existing(workspace)
        if store is None or any(j["state"] not in TERMINAL_STATES for j in store.list_jobs()):
            raise ValueError("Budget-ended research must have a terminal execution ledger before grading")
    frozen = control_directory(workspace, meta["run_id"]) / "task_snapshot"
    rules = Path(rules_root) if rules_root else frozen
    if (rules / meta['paper_id'] / 'task_info.json').is_file():
        staged = directory / 'rules'
        shutil.copytree(rules / meta['paper_id'], staged / meta['task_type'] / meta['paper_id'], dirs_exist_ok=True)
        repository = TaskRepository([str(staged)])
    else:
        repository = TaskRepository([str(rules)])
    identity = dict(paper_id=meta["paper_id"], task_type=meta["task_type"], repository=repository)
    runtime = load_runtime_evaluation(**identity)
    truth = runtime.ground_truth
    blind = Blind(workspace, meta)
    evidence = private_view(directory) / "evidence"
    index = index or build_run_index(workspace)
    files = []
    for item in index["files"]:
        if not public_file(item["ref"]):
            continue
        blind.check_ref(item["ref"])
        # task.json carries the scientific reference without obsolete judge output instructions.
        if item["ref"].startswith("task_snapshot/") and (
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
    prepared = {"blind_version": 2, "truth": truth, "files": files, "task_package_content_sha256": runtime.package_content_sha256,
                "rules_root": str(rules.resolve()), "submission_sha256": submission,
                "submission_validation": validate_saved_submission(workspace)}
    atomic_json(directory / "prepared.json", prepared)
    return prepared


def score_workspace(workspace, *, output_dir=None, rules_root=None, evidence_index=None, publish=True,
                    resume=False, resume_directory=None, stop_event=None, judge=None):
    judge = judge or {}
    workspace = Path(workspace).resolve()
    rules_root = rules_root or os.environ.get("CSB_SCORING_RULES_ROOT")
    archive = (evidence_index or {}).get("archive_root")
    if archive and (publish or not output_dir or Path(output_dir).resolve().is_relative_to(Path(archive).resolve())):
        raise ValueError("Archive grading requires an external output directory and cannot publish")
    meta = read_json(workspace / "_meta.json")
    model = judge_model(judge)
    if output_dir:
        directory = Path(output_dir).resolve()
        if directory.is_relative_to(workspace):
            raise ValueError("Explicit judge output must be outside the research workspace")
        directory.mkdir(parents=True, exist_ok=resume)
    else:
        directory = resume_directory if resume and resume_directory else session_directory(workspace, model, create=not resume)
        if not directory:
            raise ValueError("No scoring session for this judge")
    with file_lock(directory / ".lock", blocking=False):
        config = read_json(directory / "config.json") if resume else {}
        if config and (config["workspace"] != str(workspace) or config["run_id"] != meta["run_id"]):
            raise ValueError("This Judge session belongs to another workspace")
        if config and config["judge_model"] != model:
            raise ValueError("This session belongs to a different judge")
        saved = read_json(directory / "verdict.json") if resume else {}
        submission = submission_hash(workspace)
        if resume and not can_resume(directory, saved, rules_hash(workspace, meta, rules_root), submission):
            raise ValueError("Incompatible judge session; use a new scoring directory")
        if saved.get("status") == "scored":
            if not config or saved.get("run_id") != meta["run_id"] or saved.get("score_id") != config["score_id"]:
                raise ValueError("Saved verdict does not belong to this judge session")
            if publish:
                _publish(workspace, saved)
            return saved
        defaults = {"score_id": uuid.uuid4().hex, "run_id": meta["run_id"], "workspace": str(workspace),
            "judge_model": model,
            "judge_base": judge.get("base_url") or os.getenv("JUDGE_API_BASE", ""),
            "reasoning_effort": judge.get("reasoning_effort") or os.getenv("JUDGE_REASONING_EFFORT", "high"),
            "context_window_tokens": 500000, "auto_compact_token_limit": 400000}
        config = {key: config.get(key, value) for key, value in defaults.items()}
        atomic_json(directory / "config.json", config)
        config["api_key_env"] = judge.get("api_key_env") or "JUDGE_API_KEY"
        config["persist_recovery"] = not output_dir
        result = {"score_id": config["score_id"], "run_id": meta["run_id"], "paper_id": meta["paper_id"],
            "task_type": meta["task_type"], "score": None, "normalized_score": None, "execution_status": meta["status"],
            "scoring_directory": str(directory), "judge_model": config["judge_model"], "submission_sha256": submission}
        if not output_dir:
            result["round"] = int(directory.name[6:])
        if publish:
            atomic_json(control_directory(workspace, workspace.name) / "scoring_attempt.json",
                        {**result, "status": "running", "evaluation_status": "running"})
        try:
            prepared = read_json(directory / "prepared.json") if resume else {}
            prepared = prepared or _prepare(workspace, directory, rules_root, evidence_index, submission)
            result["task_package_content_sha256"] = prepared["task_package_content_sha256"]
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
            if submission_hash(workspace) != submission:
                raise ValueError("Submission changed during grading")
            changed = [f["ref"] for f in prepared["files"] if file_hash(evidence / f["ref"]) != f["sha256"]]
            if changed:
                raise ValueError("Evidence changed during grading: " + str(changed[:5]))
            result.update(scored, status="scored", evaluation_status="scored", error=None,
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
        if result["status"] == "scored":
            finish_view(directory)
        return result


def score_run(run_id):
    workspace = get_run_workspace(run_id)
    return {"error": "Workspace not found"} if workspace is None else score_workspace(workspace)
