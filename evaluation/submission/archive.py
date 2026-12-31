"""Build a review ZIP and small machine-readable and Excel companions."""
import hashlib
import json
from pathlib import Path
import re
from contextlib import nullcontext
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from evaluation.provenance.evidence_archive import build_run_index, resolve_reference
from evaluation.provenance.model_io import redact_trace_value
from evaluation.provenance.results import submission_hash
from evaluation.settings import PROJECT_ROOT
from . import SCHEMA, JUDGES, ROUNDS
from .statistics import summarize, aggregate, workbook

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


def file_content(path, text):
    before = path.stat()
    with path.open("rb") as f:
        if text:
            yield from text_chunks(f)
        else:
            while chunk := f.read(2**20):
                yield chunk
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError("Evidence changed during export")


def evidence(payload, run, prefix):
    """Keep paths relative to the original workspace for evidence references."""
    p = run["workspace"]
    index = build_run_index(p)
    if index["verification"]["state"] != "complete":
        raise ValueError(f"{run['task']}: incomplete evidence index")
    if len(index["jobs"]) != run["usage"]["jobs"]:
        raise ValueError(f"{run['task']}: job count mismatch")
    count = 0
    trace = p / "logs/_tool_trace.jsonl"
    if trace.is_symlink() or not trace.resolve().is_relative_to(p):
        raise ValueError("Invalid tool log")
    def events():
        nonlocal count
        seen = set()
        with trace.open() as stream:
            for line in stream:
                row = json.loads(line)
                if row["run_id"] != run["run_id"] or row["sequence"] in seen:
                    raise ValueError("Duplicate or foreign tool call")
                seen.add(row["sequence"])
                count += 1
                yield dump(clean(row))
    payload.write(prefix + "trajectory.jsonl", events())
    if count != run["usage"]["calls"]:
        raise ValueError(f"{run['task']}: tool call count mismatch")
    entries = []
    for entry in index["files"]:
        path = entry["path"]
        if entry["scope"] != "workspace" or not path.startswith(
                ("report/", "code/", "research/", "data/", "outputs/", "_tool_results/", "_tool_artifacts/")):
            continue
        if any(x in {".env", ".mcp.json", ".ssh", ".git", ".runtime", ".cache"} for x in Path(path).parts):
            raise ValueError("Private file inside evidence")
        source = resolve_reference(index, entry["ref"], item=entry)
        if not source.is_file():
            if entry["required"]:
                raise ValueError("Missing evidence")
            continue
        text = source.suffix.lower() in {".py", ".json", ".jsonl", ".log", ".out", ".md", ".txt",
                                        ".sh", ".yaml", ".yml", ".csv", ".xml", ".xyz", ".inp", ".gjf"}
        payload.write(prefix + path, file_content(source, text))
        entries.append({k: entry.get(k) for k in ("path", "role", "producer", "provenance")})
    jobs = [{k: job.get(k) for k in ("job_id", "state", "tool", "started_at", "finished_at", "exit_code")}
            for job in index["jobs"]]
    payload.data(prefix + "evidence.json", dict(files=entries, jobs=jobs))
    if submission_hash(p) != run["submission_sha256"]:
        raise ValueError("Report changed during export")
    return dict(calls=count, jobs=len(jobs), files=len(entries))


def reuse(payload, run, prefix, old):
    """For draft updates only: copy a frozen, matching review bundle without a new evidence walk."""
    data = json.loads(old.read("results.json"))
    item = next((t for t in data["tasks"] if t["path"] == prefix), None)
    if (data["schema"] != SCHEMA or not item or not item.get("evidence")
            or any(item[k] != run[k] for k in ("run_id", "task_package_content_sha256",
                                                "submission_sha256", "config", "status"))
            or item["usage"]["calls"] != run["usage"]["calls"] or item["usage"]["jobs"] != run["usage"]["jobs"]):
        raise ValueError("Draft snapshot does not match run: " + run["run_id"])
    original = json.loads(old.read("manifest.json"))["files"]
    for name, meta in original.items():
        if not name.startswith(prefix):
            continue
        rel = name[len(prefix):]
        if rel.startswith("scores/") or rel == "usage.json":
            continue
        with old.open(name) as stream:
            payload.write(name, iter(lambda: stream.read(2**20), b""))
        if payload.manifest[name] != meta:
            raise ValueError("Cached evidence checksum mismatch")
    for required in ("report/report.md", "report/results.json", "trajectory.jsonl", "evidence.json"):
        if prefix + required not in payload.manifest:
            raise ValueError("Missing cached evidence")
    return item["evidence"]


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
        with source as old, ZipFile(folder / "submission.zip", "w", ZIP_DEFLATED, compresslevel=2) as z:
            payload = Payload(z)
            for run in runs:
                item = {k: v for k, v in run.items() if k not in ("workspace", "rounds")}
                task = item["task"]
                prefix = f"tasks/{task}/{run['run_id']}/"
                item.update(path=prefix, panel=summarize(run),
                            criteria={key: summarize(run, key) for key in run["maxima"]})
                for model, slots in run["rounds"].items():
                    for number, row in slots.items():
                        payload.data(prefix + f"scores/{model}/round_{number:02}.json", row)
                payload.data(prefix + "scores/summary.json", item["panel"])
                payload.data(prefix + "usage.json", item["usage"])
                if not run["issues"] and not scores_only:
                    print("Collecting", task, flush=True)
                    item["evidence"] = reuse(payload, run, prefix, old) if old else evidence(payload, run, prefix)
                tasks.append(item)
            status = "ready_for_review" if strict else "draft"
            summary = dict(schema=SCHEMA, status=status, tasks=tasks, issues=issues, judges=JUDGES,
                           rounds_per_judge=ROUNDS, scores_only=scores_only, **aggregate(tasks, not issues))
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
            else:
                payload.write("results.xlsx", [(folder / "results.xlsx").read_bytes()])
            z.writestr("manifest.json", dump({"schema": SCHEMA, "files": payload.manifest}))
        folder.rename(target)
    return target


def verify(file, *, results_sha256=None):
    """Stream all members, then reconstruct each numeric panel without trusting summary.json."""
    from .scanner import catalog, read
    from .validation import problems, reject_reason
    from evaluation.settings import TASKS_DIR

    with ZipFile(file) as z:
        def obj(name):
            if z.getinfo(name).file_size > 256 * 1024**2:
                raise ValueError("Oversized metadata")
            return json.loads(z.read(name))

        names = z.namelist()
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
            if "evidence" in task:
                for path in ("report/report.md", "report/results.json", "trajectory.jsonl", "evidence.json"):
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
                    row = obj(path)
                    if (reject_reason(row, task, model) or row["round"] != n or row["score_id"] in seen):
                        raise ValueError("Invalid judge record")
                    slots[n] = row
                    seen.add(row["score_id"])
            if (summarize(task) != task["panel"] or obj(prefix + "scores/summary.json") != task["panel"]
                    or {k: summarize(task, k) for k in task["maxima"]} != task["criteria"]):
                raise ValueError("Panel does not match raw rounds")
        findings = problems(tasks, ids.values())
        if strict and (findings or data["scores_only"]):
            raise ValueError("Incomplete submission")
        if any(data[k] != v for k, v in aggregate(tasks, not findings).items()):
            raise ValueError("Invalid aggregate")
        return dict(status=data["status"], tasks=len(tasks), files=len(files),
                    rounds=sum(t["panel"]["count"] for t in tasks))
