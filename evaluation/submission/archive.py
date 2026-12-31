"""Build a review ZIP and small machine-readable and Excel companions."""
import hashlib
import json
from pathlib import Path
import re
from contextlib import nullcontext
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from evaluation.provenance.model_io import redact_trace_value
from evaluation.provenance.results import submission_hash
from evaluation.settings import PROJECT_ROOT
from . import SCHEMA, JUDGES, ROUNDS
from .display import event, visuals
from .transport import MAX_MULTIPART, MAX_RESULTS, assembled, part_count, split_archive
from .statistics import summarize, aggregate, workbook

PROFILE = "leaderboard-v1"
DISPLAY_FILES = ("report/report.md", "trajectory.jsonl")
RICH_FILES = DISPLAY_FILES + ("report/results.json", "visuals.json")
ROUND_FIELDS = ("run_id", "task_type", "paper_id", "task_package_content_sha256", "submission_sha256",
                "judge_model", "score_id", "submission_status", "status", "round", "score", "score_max",
                "source", "source_round", "scored_at")

SECRET = re.compile(r'(?i)\b(?:sk-|hf_)[a-z0-9._-]{12,}|(?:bearer\s+)[\w.-]{10,}')
MARKERS = (b"api_key", b"authorization", b"access_token", b"refresh_token", b"password",
           b"secret", b"bearer", b"sk-", b"hf_", b"agt_codex_", bytes(PROJECT_ROOT).lower())
PRIVATE = {"api_key", "authorization", "secret", "password", "access_token", "scoring_directory",
           "base_url", "api_base", "judge_base", "host", "hostname"}


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items() if k.lower() not in PRIVATE}
    if isinstance(value, list):
        return [clean(x) for x in value]
    if isinstance(value, str):
        return SECRET.sub("[redacted]", redact_trace_value(value).replace(str(PROJECT_ROOT), "."))
    return value


def dump(value):
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n").encode()


class Payload:
    def __init__(self, zipfile):
        self.zip = zipfile
        self.manifest = {}

    def write(self, name, chunks):
        if name in self.manifest or ".." in Path(name).parts or name.startswith("/") or "\\" in name:
            raise ValueError("Unsafe or duplicate archive member")
        digest = hashlib.sha256()
        size = 0
        with self.zip.open(name, "w", force_zip64=True) as dst:
            for block in chunks:
                digest.update(block)
                dst.write(block)
                size += len(block)
        self.manifest[name] = dict(bytes=size, sha256=digest.hexdigest())

    def data(self, path, obj):
        self.write(path, [dump(clean(obj))])


def text_chunks(stream):
    """Check complete lines in blocks; most large simulation outputs are just numbers."""
    while block := stream.read(2**20):
        if not block.endswith(b"\n"):
            block += stream.readline()
        lower = block.lower()
        if not any(key in lower for key in MARKERS):
            yield block
            continue
        for line in block.splitlines(keepends=True):
            norm = line.lower()
            if any(key in norm for key in MARKERS):
                yield clean(line.decode("utf-8", "replace")).encode()
            else:
                yield line


def evidence(payload, run, prefix):
    """Publish report, scientific records, selected visual assets and observable events."""
    p = run["workspace"].resolve()
    report, trace = p / "report/report.md", p / "logs/_tool_trace.jsonl"
    structured = p / "report/results.json"
    for path in (report, structured, trace):
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(p):
            raise ValueError(f"{run['task']}: missing or unsafe report or tool log")
    if not report.stat().st_size:
        raise ValueError(f"{run['task']}: empty report")
    with report.open("rb") as stream:
        payload.write(prefix + "report/report.md", text_chunks(stream))
    scientific = json.loads(structured.read_bytes())
    if not isinstance(scientific, dict) or not scientific:
        raise ValueError(f"{run['task']}: empty structured report")
    payload.data(prefix + "report/results.json", scientific)
    media = visuals(p, scientific, report.read_text(encoding="utf-8"), include_figures=True)
    payload.write(prefix + "visuals.json", [dump(media)])
    seen = set()

    def events():
        with trace.open() as stream:
            for line in stream:
                row = json.loads(line)
                if row["run_id"] != run["run_id"] or row["sequence"] in seen:
                    raise ValueError("Duplicate or foreign tool call")
                seen.add(row["sequence"])
                yield dump(clean(event(row)))

    payload.write(prefix + "trajectory.jsonl", events())
    if len(seen) != run["usage"]["calls"]:
        raise ValueError(f"{run['task']}: tool call count mismatch")
    if submission_hash(p) != run["submission_sha256"]:
        raise ValueError("Report changed during export")
    return dict(calls=len(seen), jobs=run["usage"]["jobs"], files=len(RICH_FILES),
                frames=len(media["frames"]), figures=len(media["figures"]))


def task_digest(files, prefix):
    # Bind the public results file to every included task member, not just the scores.
    pairs = sorted((k, v["sha256"]) for k, v in files.items() if k.startswith(prefix))
    return hashlib.sha256(dump(pairs)).hexdigest()


def reuse(payload, run, prefix, old):
    """For draft updates only: copy a frozen, matching review bundle without a new evidence walk."""
    data = json.loads(old.read("results.json"))
    item = next((t for t in data["tasks"] if t["path"] == prefix), None)
    if (data.get("profile") != PROFILE or data["schema"] != SCHEMA or not item or not item.get("evidence")
            or any(item[k] != run[k] for k in ("run_id", "task_package_content_sha256",
                                                "submission_sha256", "config", "status"))
            or item["usage"]["calls"] != run["usage"]["calls"] or item["usage"]["jobs"] != run["usage"]["jobs"]):
        raise ValueError("Draft snapshot does not match run: " + run["run_id"])
    original = json.loads(old.read("manifest.json"))["files"]
    for name, meta in original.items():
        if not name.startswith(prefix):
            continue
        rel = name[len(prefix):]
        if rel not in RICH_FILES:
            continue
        with old.open(name) as stream:
            payload.write(name, iter(lambda: stream.read(2**20), b""))
        if payload.manifest[name] != meta:
            raise ValueError("Cached evidence checksum mismatch")
    for required in RICH_FILES:
        if prefix + required not in payload.manifest:
            raise ValueError("Missing cached evidence")
    return dict(item["evidence"])


def prepare_upload(folder, summary):
    """Mark multipart results in both copies of the JSON before computing the final hash."""
    archive = folder / "submission.zip"
    count = part_count(archive.stat().st_size)
    if count == 1 or summary.get("upload_parts") == count:
        return
    summary["upload_parts"] = count
    updated = folder / "updated.zip"
    with ZipFile(archive) as old, ZipFile(updated, "w", ZIP_DEFLATED, compresslevel=6) as new:
        payload = Payload(new)
        for name in old.namelist():
            if name in ("submission.json", "results.json", "manifest.json"):
                continue
            with old.open(name) as stream:
                payload.write(name, iter(lambda: stream.read(2**20), b""))
        header = json.loads(old.read("submission.json"))
        payload.data("submission.json", dict(header, upload_parts=count))
        results = dump(summary)
        (folder / "results.json").write_bytes(results)
        payload.write("results.json", [results])
        new.writestr("manifest.json", dump({"schema": SCHEMA, "files": payload.manifest}))
    updated.replace(archive)
    if count:
        split_archive(archive, count)


def package(runs, issues, dest, strict=False, scores_only=False, reuse_evidence=None):
    if reuse_evidence and (strict or scores_only):
        raise ValueError("Evidence reuse is limited to full drafts")
    if strict and (issues or scores_only):
        raise ValueError("Not eligible for submission; run check to see blocking issues")
    target = Path(dest).absolute()
    if target.exists() or any(target.resolve().is_relative_to(r["workspace"]) for r in runs):
        raise ValueError("Choose a new directory outside the workspaces")
    target.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=target.parent) as temp:
        folder = Path(temp) / "submission"
        folder.mkdir(mode=0o700)
        tasks = []
        source = ZipFile(reuse_evidence) if reuse_evidence else nullcontext()
        with source as old, ZipFile(folder / "submission.zip", "w", ZIP_DEFLATED, compresslevel=6) as z:
            payload = Payload(z)
            for run in runs:
                item = {k: v for k, v in run.items() if k not in ("workspace", "rounds")}
                task = item["task"]
                prefix = f"tasks/{task}/{run['run_id']}/"
                item.update(path=prefix, panel=summarize(run),
                            criteria={key: summarize(run, key) for key in run["maxima"]})
                for model, slots in run["rounds"].items():
                    for number, row in slots.items():
                        record = {k: row[k] for k in ROUND_FIELDS if k in row}
                        fields = ("id", "score", "max_score", "rationale", "assessment", "evidence_ids")
                        record["criteria"] = [{k: c[k] for k in fields if k in c}
                                              for c in row["criteria"]]
                        payload.data(prefix + f"scores/{model}/round_{number:02}.json", record)
                payload.data(prefix + "scores/summary.json", item["panel"])
                payload.data(prefix + "usage.json", item["usage"])
                if not run["issues"] and not scores_only:
                    print("Collecting", task, flush=True)
                    item["evidence"] = reuse(payload, run, prefix, old) if old else evidence(payload, run, prefix)
                    item["evidence"]["sha256"] = task_digest(payload.manifest, prefix)
                tasks.append(item)
            status = "ready_for_review" if strict else "draft"
            summary = dict(schema=SCHEMA, profile=PROFILE, status=status, tasks=tasks, issues=issues, judges=JUDGES,
                           rounds_per_judge=ROUNDS, scores_only=scores_only, **aggregate(tasks, not issues))
            # Set the delivery mode before writing the metadata to avoid rebuilding large ZIPs.
            if strict and z.fp.tell() > MAX_MULTIPART:
                summary["upload_parts"] = 0
            header = {k: v for k, v in summary.items() if k != "tasks"}
            payload.data("submission.json", dict(header, runs=[t["path"] for t in tasks]))
            payload.data("validation.json", {"issues": issues, "status": status})
            payload.data("configuration.json", {t["run_id"]: t["config"] for t in tasks})
            summary = clean(summary)
            (folder / "results.json").write_bytes(dump(summary))
            payload.write("results.json", [(folder / "results.json").read_bytes()])
            try:
                workbook(folder / "results.xlsx", summary)
            except ModuleNotFoundError as exc:
                if exc.name != "openpyxl":
                    raise
                print("Skipping optional Excel export (openpyxl not installed).")
            z.writestr("manifest.json", dump({"schema": SCHEMA, "files": payload.manifest}))
        if strict:
            prepare_upload(folder, summary)
            if (folder / "results.json").stat().st_size > MAX_RESULTS:
                raise ValueError("results.json exceeds the website limit (16 MiB)")
            verify(folder / "submission.zip")
        folder.rename(target)
    return target


def verify(file, *, results_sha256=None):
    with assembled(file) as archive:
        return verify_archive(archive, results_sha256=results_sha256)


def verify_archive(file, *, results_sha256=None):
    """Verify an already assembled archive without extracting it."""
    from .scanner import catalog, read
    from .validation import problems, reject_reason
    from evaluation.settings import TASKS_DIR

    with ZipFile(file) as z:
        def obj(name):
            if z.getinfo(name).file_size > 256 * 1024**2:
                raise ValueError("Oversized metadata")
            return json.loads(z.read(name))

        names = z.namelist()
        if len(names) > 10000:
            raise ValueError("Too many archive members")
        manifest = obj("manifest.json")
        files = manifest["files"]
        if results_sha256 is not None and files["results.json"]["sha256"] != results_sha256.lower():
            raise ValueError("results.json does not match the submitted SHA-256")
        if (manifest["schema"] != SCHEMA or len(set(names)) != len(names)
                or set(names) != set(files) | {"manifest.json"}):
            raise ValueError("Inconsistent archive inventory")
        for name, item in files.items():
            if (name.startswith("/") or ".." in Path(name).parts or "\\" in name
                    or item["bytes"] != z.getinfo(name).file_size):
                raise ValueError("Invalid archive member")
            with z.open(name) as stream:
                digest = hashlib.sha256()
                while chunk := stream.read(2**20):
                    digest.update(chunk)
                if digest.hexdigest() != item["sha256"]:
                    raise ValueError("File checksum mismatch: " + name)
        data = obj("results.json")
        tasks = data["tasks"]
        if (not tasks or data["schema"] != SCHEMA or data["judges"] != list(JUDGES)
                or data["rounds_per_judge"] != ROUNDS or data["status"] not in ("draft", "ready_for_review")):
            raise ValueError("Unknown submission format")
        expected = dict({k: v for k, v in data.items() if k != "tasks"}, runs=[r["path"] for r in tasks])
        if expected != obj("submission.json"):
            raise ValueError("Header mismatch")
        ids = catalog()
        strict = data["status"] == "ready_for_review"
        compact = data.get("profile") == PROFILE
        if strict and not compact:
            raise ValueError("Re-export with the current leaderboard submission tool")
        if strict and (files["results.json"]["bytes"] > MAX_RESULTS or data["issues"]
                       or type(data.get("upload_parts", 1)) is not int or not 0 <= data.get("upload_parts", 1) <= 4):
            raise ValueError("Invalid leaderboard metadata")
        if compact and (obj("configuration.json") != {r["run_id"]: r["config"] for r in tasks}
                        or obj("validation.json") != {"status": data["status"], "issues": data["issues"]}):
            raise ValueError("Inconsistent configuration or validation data")
        allowed = {"results.json", "validation.json", "submission.json", "configuration.json"}
        for task in tasks:
            prefix = task["path"]
            if (task["task_type"] not in ("autonomous_research", "method_guided")
                    or ids.get(task["paper_id"]) != task["task"]
                    or prefix != f"tasks/{task['task']}/{task['run_id']}/"):
                raise ValueError("Unknown task")
            if strict:
                pkg = TASKS_DIR / task["task_type"] / task["paper_id"]
                rubric = read(pkg / "evaluation/scoring_rules.json")["scientific_rubric"]
                if (read(pkg / "package_manifest.json")["package_content_sha256"] != task["task_package_content_sha256"]
                        or {r["id"]: r["max_score"] for r in rubric} != task["maxima"]
                        or task["status"] not in ("completed", "budget_exhausted")
                        or task["config"]["mode"] != task["task_type"] or not task.get("evidence")):
                    raise ValueError("Incompatible task or rubric")
            if compact and obj(prefix + "usage.json") != task["usage"]:
                raise ValueError("Resource usage mismatch")
            allowed.update(prefix + f for f in ("scores/summary.json", "usage.json"))
            if "evidence" in task:
                if compact and (task["evidence"].get("files") not in (2, 4)
                                or any(task["evidence"].get(k) != task["usage"][k] for k in ("calls", "jobs"))):
                    raise ValueError("Inconsistent evidence counts")
                if compact and task["evidence"].get("sha256") != task_digest(files, prefix):
                    raise ValueError("Task contents do not match results.json")
                required = DISPLAY_FILES if compact else DISPLAY_FILES + ("report/results.json", "evidence.json")
                if compact and task["evidence"].get("files") == len(RICH_FILES):
                    required = RICH_FILES
                    media = obj(prefix + "visuals.json")
                    if (len(media["frames"]) != task["evidence"]["frames"]
                            or len(media["figures"]) != task["evidence"]["figures"]
                            or not isinstance(obj(prefix + "report/results.json"), dict)):
                        raise ValueError("Mismatched science data")
                for path in required:
                    allowed.add(prefix + path)
                    if prefix + path not in files:
                        raise ValueError("Missing run evidence: " + path)
                with z.open(prefix + "trajectory.jsonl") as log:
                    if sum(1 for _ in log) != task["usage"]["calls"]:
                        raise ValueError("Incorrect trajectory length")
            task["rounds"] = {model: {} for model in JUDGES}
            seen = set()
            for model, slots in task["rounds"].items():
                for n in range(1, ROUNDS + 1):
                    path = prefix + f"scores/{model}/round_{n:02}.json"
                    if path not in files:
                        continue
                    allowed.add(path)
                    row = obj(path)
                    if (reject_reason(row, task, model) or row["round"] != n or row["score_id"] in seen):
                        raise ValueError("Invalid judge record")
                    slots[n] = row
                    seen.add(row["score_id"])
            if (summarize(task) != task["panel"] or obj(prefix + "scores/summary.json") != task["panel"]
                    or {k: summarize(task, k) for k in task["maxima"]} != task["criteria"]):
                raise ValueError("Panel does not match raw rounds")
        if compact and set(files) != allowed:
            raise ValueError("Unexpected leaderboard archive contents")
        findings = problems(tasks, ids.values())
        if strict and (findings or data["scores_only"]):
            raise ValueError("Incomplete submission")
        if any(data[k] != v for k, v in aggregate(tasks, not findings).items()):
            raise ValueError("Invalid aggregate")
        return dict(status=data["status"], tasks=len(tasks), files=len(files),
                    rounds=sum(t["panel"]["count"] for t in tasks))
