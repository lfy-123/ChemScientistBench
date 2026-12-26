from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.core.io import sha256_file
from src.core.logging import log_progress, pipeline_logger

MODEL_CONFIG = Path(__file__).resolve().parents[2] / ".model_cache/mineru/mineru.json"


def mineru_config_hash() -> str | None:
    return sha256_file(MODEL_CONFIG) if MODEL_CONFIG.is_file() else None


def build_executable_environment(
    executable: str | Path | None,
    overrides: dict[str, str] | None = None,
    *,
    inherited: dict[str, str] | None = None,
) -> dict[str, str]:
    """Use the parser environment's libstdc++ before the system version."""
    environment = dict(os.environ if inherited is None else inherited)
    environment.update({str(key): str(value) for key, value in (overrides or {}).items()})
    if executable is None:
        return environment
    path = Path(str(executable)).expanduser()
    if not path.is_absolute() and path.parent == Path("."):
        return environment
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError):
        return environment
    prefix = resolved.parent.parent
    library = prefix / "lib"
    if not library.is_dir():
        return environment
    existing = [
        value for value in str(environment.get("LD_LIBRARY_PATH") or "").split(os.pathsep) if value
    ]
    library_text = str(library)
    environment["LD_LIBRARY_PATH"] = os.pathsep.join(
        [library_text, *(value for value in existing if value != library_text)]
    )
    return environment


def build_mineru_queue(
    documents: list[dict[str, Any]],
    limit: int | None = None,
) -> list[dict[str, Any]]:
    queue: list[dict[str, Any]] = []
    for document in documents:
        if document.get("duplicate_of") or document.get("decision", "pass") != "pass":
            continue
        if Path(document["source_path"]).suffix.lower() != ".pdf":
            continue
        queue.append(
            {
                "document_id": document["document_id"],
                "paper_id": document["paper_id"],
                "source_path": document["source_path"],
                "title": document.get("title"),
                "expected_pages": document.get("page_count"),
                "deep_parse_decision": "required",
                "priority_score": 1.0,
                "reason": ["local PDF selected for deep parsing"],
            }
        )
    queue.sort(key=lambda item: (item.get("title") or "", item["paper_id"]))
    return queue[:limit] if limit is not None else queue


def run_mineru_queue(
    queue: list[dict[str, Any]],
    output_dir: str | Path,
    execute: bool = False,
    command: str = "mineru",
    method: str = "auto",
    timeout_seconds: int = 3000,
    reuse_existing: bool = True,
    min_markdown_chars: int = 1000,
    stage_name: str = "mineru_queue",
    max_workers: int = 1,
    request_batch_size: int = 1,
) -> list[dict[str, Any]]:
    output_dir = Path(output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    if not queue:
        return []
    ids = [item["document_id"] for item in queue]
    if len(set(ids)) != len(ids) or any(
        not doc or doc == ".." or Path(doc).name != doc for doc in ids
    ):
        raise ValueError("MinerU requires unique document IDs without path components")
    executable = _resolve_executable(command)
    environment = build_executable_environment(
        executable,
        {"MINERU_MODEL_SOURCE": "local", "MINERU_TOOLS_CONFIG_JSON": str(MODEL_CONFIG)},
    )
    batch_size = max(1, int(request_batch_size))
    batches = [queue[i : i + batch_size] for i in range(0, len(queue), batch_size)]
    results = {}
    with ThreadPoolExecutor(max_workers=max(1, min(int(max_workers), len(batches)))) as executor:
        futures = [
            executor.submit(
                _run_mineru_batch,
                batch=batch,
                batch_index=index,
                batch_total=len(batches),
                output_dir=output_dir,
                execute=execute,
                executable=executable,
                command=command,
                method=method,
                timeout_seconds=timeout_seconds,
                process_environment=environment,
                reuse_existing=reuse_existing,
                min_markdown_chars=min_markdown_chars,
                stage_name=stage_name,
            )
            for index, batch in enumerate(batches, start=1)
        ]
        for future in as_completed(futures):
            for result in future.result():
                results[result["document_id"]] = result
                log_progress(
                    stage_name,
                    len(results),
                    len(queue),
                    Path(result["source_path"]).name,
                    status=result.get("status"),
                )
    return [results[doc] for doc in ids]


def _run_mineru_batch(
    *,
    batch: list[dict[str, Any]],
    batch_index: int,
    batch_total: int,
    output_dir: Path,
    execute: bool,
    executable: str | None,
    command: str,
    method: str,
    timeout_seconds: int,
    process_environment: dict[str, str],
    reuse_existing: bool,
    min_markdown_chars: int,
    stage_name: str,
) -> list[dict[str, Any]]:
    results: dict[str, dict[str, Any]] = {}
    pending: list[dict[str, Any]] = []
    for item in batch:
        target = output_dir / item["document_id"]
        result = {
            **item,
            "output_dir": str(target),
            "started_at": _now(),
            "request_batch_index": batch_index,
            "request_batch_size": len(batch),
        }
        results[item["document_id"]] = result
        if not execute:
            result.update(status="queued", finished_at=_now())
            continue
        if reuse_existing:
            existing = _inspect_output(
                target, min_markdown_chars, expected_pages=item.get("expected_pages")
            )
            if existing["valid"]:
                result.update(existing, status="reused", duration_seconds=0.0, finished_at=_now())
                continue
        if not executable:
            result.update(
                status="unavailable",
                error=f"MinerU command not found: {command}",
                finished_at=_now(),
            )
            continue
        pending.append(item)

    if not pending:
        return list(results.values())

    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix=".mineru-", dir=output_dir) as tmp:
        work = Path(tmp)
        single = len(batch) == 1
        if single:
            source = Path(pending[0]["source_path"])
            destination = work / pending[0]["document_id"]
        else:
            source, destination = work / "input", work / "output"
            source.mkdir()
            for item in pending:
                pdf = Path(item["source_path"])
                staged = source / f"{item['document_id']}{pdf.suffix.casefold()}"
                try:
                    os.link(pdf, staged)
                except OSError:
                    staged.symlink_to(pdf.resolve())
        destination.mkdir()
        cli = [
            executable,
            "-p",
            str(source),
            "-o",
            str(destination),
            "-m",
            method,
            "-b",
            "pipeline",
            "--formula",
            "true",
            "--table",
            "true",
        ]
        stop = threading.Event()
        heartbeat = threading.Thread(
            target=_log_mineru_heartbeat,
            args=(stop, batch_index, batch_total, pending[0], started, stage_name),
            daemon=True,
        )
        heartbeat.start()
        error = None
        return_code = None
        stdout = stderr = ""
        status = "failed"
        try:
            completed = subprocess.run(
                cli,
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                check=False,
                env=process_environment,
            )
            return_code = completed.returncode
            stdout, stderr = completed.stdout, completed.stderr
            if return_code:
                error = stderr[-4000:] or stdout[-4000:] or f"MinerU exited with code {return_code}"
        except subprocess.TimeoutExpired as exc:
            status, error = "timeout", str(exc)
            stdout, stderr = _as_text(exc.stdout or ""), _as_text(exc.stderr or "")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
        finally:
            stop.set()
            heartbeat.join(timeout=2)

        duration = round(time.monotonic() - started, 3)
        for item in pending:
            document_id = item["document_id"]
            target = output_dir / document_id
            parsed = destination if single else destination / document_id
            result = results[document_id]
            valid = _inspect_output(
                parsed, min_markdown_chars, expected_pages=item.get("expected_pages")
            )["valid"]
            result.update(
                command=cli,
                return_code=return_code,
                stdout_tail=stdout[-4000:],
                stderr_tail=stderr[-4000:],
                duration_seconds=duration,
                finished_at=_now(),
            )
            if valid and (return_code == 0 or not single):
                if target.exists():
                    target.rename(work / f"previous-{document_id}")
                parsed.replace(target)
                result.update(
                    _inspect_output(
                        target, min_markdown_chars, expected_pages=item.get("expected_pages")
                    )
                )
                result["status"] = "success"
            else:
                target.mkdir(exist_ok=True)
                result["status"] = status
                result["error"] = error or "MinerU did not produce valid output for this document"
            (target / "mineru.stdout.log").write_text(stdout, encoding="utf-8")
            (target / "mineru.stderr.log").write_text(stderr, encoding="utf-8")
    return list(results.values())


def _log_mineru_heartbeat(
    stop: threading.Event,
    index: int,
    total: int,
    item: dict[str, Any],
    started: float,
    stage_name: str = "mineru_queue",
) -> None:
    file_name = Path(item["source_path"]).name
    pages = item.get("expected_pages") or "unknown"
    log_progress(
        stage_name,
        index - 1,
        total,
        f"running {index}/{total}: {file_name}, pages={pages}",
        status="running",
    )
    while not stop.wait(15):
        elapsed = round(time.monotonic() - started, 1)
        pipeline_logger().info(
            "HEARTBEAT | %s | document=%d/%d | file=%s | pages=%s | elapsed_seconds=%.1f",
            stage_name,
            index,
            total,
            file_name,
            pages,
            elapsed,
        )


def _find_largest(root: Path, pattern: str) -> Path | None:
    files = [path for path in root.rglob(pattern) if path.is_file()]
    return max(files, key=lambda path: path.stat().st_size) if files else None


def _resolve_executable(command: str) -> str | None:
    path = Path(command).expanduser()
    if path.parent != Path("."):
        return str(path.resolve()) if path.is_file() and os.access(path, os.X_OK) else None
    return shutil.which(command)


def _inspect_output(
    root: Path,
    min_markdown_chars: int,
    expected_pages: int | None = None,
) -> dict[str, Any]:
    markdown = _find_largest(root, "*.md")
    content_v2 = _find_largest(root, "*_content_list_v2.json")
    content_list = _find_largest(root, "*_content_list.json")
    middle = _find_largest(root, "*_middle.json")
    model = _find_largest(root, "*_model.json")
    images = sorted(path for path in root.rglob("images/*") if path.is_file())
    markdown_chars = markdown.stat().st_size if markdown else 0
    structured_pages = None
    structured_error = None
    if content_v2:
        try:
            payload = json.loads(content_v2.read_text(encoding="utf-8"))
            structured_pages = len(payload) if isinstance(payload, list) else None
        except (OSError, json.JSONDecodeError) as exc:
            structured_error = str(exc)
    valid = bool(
        markdown
        and markdown_chars >= min_markdown_chars
        and content_v2
        and structured_error is None
        and structured_pages
        and (expected_pages is None or structured_pages == expected_pages)
    )
    return {
        "valid": valid,
        "markdown_path": str(markdown.resolve()) if markdown else None,
        "markdown_bytes": markdown_chars,
        "content_list_v2_path": str(content_v2.resolve()) if content_v2 else None,
        "content_list_path": str(content_list.resolve()) if content_list else None,
        "middle_json_path": str(middle.resolve()) if middle else None,
        "model_json_path": str(model.resolve()) if model else None,
        "structured_pages": structured_pages,
        "expected_pages": expected_pages,
        "image_count": len(images),
        "structured_error": structured_error,
    }


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _as_text(value: str | bytes) -> str:
    return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else value
