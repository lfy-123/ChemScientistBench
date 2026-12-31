"""Extract bounded, public display data from a completed run."""
import base64
from io import BytesIO
import json
import math
from pathlib import Path
import re

FIELDS = ("sequence", "tool", "status", "started_at", "duration_seconds")
DETAIL = ("software_id", "action_id", "executable", "backend_id", "runtime", "label",
          "calculation_intent", "method", "basis", "functional", "charge", "multiplicity")
REFERENCE = re.compile(r"(?<![\w./-])(?:outputs|research|report|code|data)/[\w./+-]+\.(?:xyz|png|jpe?g)\b", re.I)


def event(row):
    entry = {key: row.get(key) for key in FIELDS}
    args = row.get("arguments")
    req = args.get("request", args) if isinstance(args, dict) else {}
    if not isinstance(req, dict):
        req = {}
    info = {}
    for obj in (req, req.get("method_spec"), req.get("calculation_intent")):
        if not isinstance(obj, dict):
            continue
        for k in DETAIL:
            v = obj.get(k)
            if isinstance(v, (str, int, float)) and v != "":
                info[k] = v[:350] if isinstance(v, str) else v
    if info:
        entry["request"] = info
    # Never publish raw requests, code, tool output, environment or private model messages.
    preview = row.get("result_preview") or ""
    try:
        result = json.loads(preview) if isinstance(preview, str) else preview
    except ValueError:
        # The harness can truncate previews. Keep only complete, quoted status values.
        result = dict(re.findall(r'"(status|job_status|submission_status|return_reason)"\s*:\s*"([\w-]{1,64})"', preview[:600]))
    if isinstance(result, dict):
        fields = ("status", "return_reason", "job_status", "submission_status", "exit_code", "valid", "count")
        outcome = {k: result[k] for k in fields if isinstance(result.get(k), (int, float, str))
                   and len(str(result[k])) <= 120}
        if outcome:
            entry["outcome"] = outcome
    ids = req.get("job_ids") or []
    jobs = [req.get("job_id"), req.get("parent_job_id"), *(ids if isinstance(ids, list) else [])]
    if isinstance(preview, str):
        jobs.extend(re.findall(r'"job_id"\s*:\s*"(job_[a-zA-Z0-9_-]+)"', preview))
    refs = dict.fromkeys(j for j in jobs if isinstance(j, str) and re.fullmatch(r"job_[\w-]{1,100}", j))
    if refs:
        entry["jobs"] = list(refs)[:48]
    return entry


def xyz(path, ref):
    """Keep endpoints of complete XYZ frames, never a partial molecular geometry."""
    frames = []
    with path.open(encoding="utf-8") as stream:
        for number in range(1, 1001):
            line = stream.readline()
            if not line:
                break
            if not line.strip():
                continue
            count = int(line)
            if not 1 <= count <= 500:
                break
            stream.readline()
            atoms = []
            for _ in range(count):
                el, x, y, z, *_ = stream.readline().split()
                coords = list(map(float, (x, y, z)))
                if not re.fullmatch("[A-Za-z]{1,2}", el) or not all(math.isfinite(v) and abs(v)<1e5 for v in coords):
                    return []
                atoms.append([el.title(), *coords])
            frame = dict(name=path.name + " #" + str(number), ref=ref, atoms=atoms)
            if len(frames) == 2:
                frames.pop()
            frames.append(frame)
    return frames


def thumbnail(path, ref):
    from PIL import Image
    with Image.open(path, formats=("JPEG", "PNG")) as image:
        if image.width * image.height > 16_000_000:
            return None
        image.thumbnail((960, 720))
        buffer = BytesIO()
        rgb = Image.new("RGB", image.size, "white")
        rgba = image.convert("RGBA")
        rgb.paste(rgba, mask=rgba.getchannel("A"))
        rgb.save(buffer, "JPEG", quality=82, optimize=True)
        if buffer.tell() <= 100_000:
            return dict(ref=ref, jpeg=base64.b64encode(buffer.getvalue()).decode())


def visuals(root, scientific, markdown, *, include_figures):
    source = markdown + "\n" + json.dumps(scientific, ensure_ascii=False)
    refs = list(dict.fromkeys(REFERENCE.findall(source)))
    frames, figures = [], []
    remaining = 320_000
    for ref in refs[:160]:
        path = root / ref
        try:
            if (".." in Path(ref).parts or any(k.startswith(".") for k in Path(ref).parts)
                    or path.resolve() != path or not path.is_file() or path.stat().st_size > 8_000_000):
                continue
            if path.suffix.lower() == ".xyz":
                if len(frames) >= 100:
                    continue
                for item in xyz(path, ref):
                    size = len(json.dumps(item))
                    if size <= remaining and len(frames) < 100:
                        frames.append(item)
                        remaining -= size
            elif include_figures and len(figures) < 3:
                item = thumbnail(path, ref)
                if item:
                    figures.append(item)
        except (OSError, ValueError, ImportError, SyntaxError, RuntimeError):
            continue
    return dict(frames=frames, figures=figures, references=len(refs))
