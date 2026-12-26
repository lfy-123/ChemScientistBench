from __future__ import annotations

import json
import os
import shutil
import stat
from pathlib import Path
from typing import Any, Iterable

from src.contracts import canonical_hash, now_utc, write_json
from src.core.io import sha256_file

IGNORED_MANIFEST_NAMES = {
    "output_manifest.json",
    "public_manifest.json",
    "audit_manifest.json",
    "published_manifest.json",
    "phase_state.json",
    "_agent_stdout.jsonl",
    "_agent_stderr.log",
    "_final_message.txt",
}


def prepare_clean_directory(path: Path) -> Path:
    """Create an empty, narrowly resolved work directory."""

    target = path.expanduser().resolve()
    if target.exists():
        make_writable(target)
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=False)
    return target


def copytree_exact(source: Path, destination: Path) -> Path:
    source = source.expanduser().resolve()
    destination = destination.expanduser().resolve()
    if destination.exists():
        # Recovery targets can contain immutable input snapshots. Restore only
        # the copied destination tree before replacing it; the canonical source
        # remains untouched and read-only.
        make_writable(destination)
        shutil.rmtree(destination)
    shutil.copytree(source, destination, symlinks=False)
    return destination


def agent_recovery_context(result: Any) -> str | None:
    """Build a bounded, auditable handoff from a failed isolated Agent run."""

    if result is None:
        return None
    sections = [
        "# Previous Agent Attempt",
        (
            "The previous isolated attempt failed to return a valid receipt. Use this trace "
            "only as a search summary; verify every scientific fact against the unchanged "
            "read-only inputs."
        ),
        f"Failure class: {getattr(result, 'failure_class', None) or 'unknown'}",
    ]
    error = getattr(result, "error", None)
    if isinstance(error, dict) and error:
        error_type = str(error.get("error_type") or "AgentError")[:160]
        error_message = str(error.get("message") or "").strip()[:4000]
        sections.extend(
            [
                "## Validation failure to repair",
                f"{error_type}: {error_message}" if error_message else error_type,
            ]
        )
    final_value = getattr(result, "final_message_path", None)
    final_path = Path(final_value) if final_value else None
    # A receipt transport mismatch means the previous final response is the
    # defective object being recovered.  Re-injecting it gives the Agent an
    # attractive but invalid template to copy (and can reintroduce retired
    # fields such as ``audit_receipt_sha256``).  The existing workspace already
    # contains the authoritative receipt/artifact, so keep the recovery
    # context focused on the validation error and require a fresh readback.
    failure_class = str(getattr(result, "failure_class", "") or "").casefold()
    if failure_class == "agent_receipt_mismatch":
        sections.extend(
            [
                "## Previous final message",
                "Omitted because the previous response failed exact receipt equality. "
                "Read the current receipt file from the workspace and return that "
                "object exactly; do not copy any prior response fields.",
            ]
        )
    elif final_path and final_path.is_file():
        final_message = final_path.read_text(encoding="utf-8", errors="replace").strip()
        if final_message:
            sections.extend(["## Previous final message", final_message[-2000:]])
    stdout_value = getattr(result, "stdout_path", None)
    stdout_path = Path(stdout_value) if stdout_value else None
    if stdout_path and stdout_path.is_file():
        action_summaries: list[str] = []
        for line in stdout_path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") != "item.completed":
                continue
            item = event.get("item") or {}
            item_type = str(item.get("type") or "unknown")
            if item_type == "command_execution":
                command = " ".join(str(item.get("command") or "").split())[:320]
                action_summaries.append(
                    f"- command exit={item.get('exit_code')} status={item.get('status')}: {command}"
                )
            elif item_type == "agent_message":
                message = " ".join(str(item.get("text") or "").split())[:500]
                if message:
                    action_summaries.append(f"- agent message: {message}")
            elif item_type in {"error", "reasoning"}:
                message = " ".join(str(item.get("message") or item.get("text") or "").split())[:500]
                if message:
                    action_summaries.append(f"- {item_type}: {message}")
        if action_summaries:
            sections.extend(["## Recent completed actions", "\n".join(action_summaries[-12:])])
    workspace_value = getattr(result, "workspace", None)
    workspace = Path(workspace_value) if workspace_value else None
    if workspace and workspace.is_dir():
        artifacts: list[str] = []
        for directory_name in ("outputs", "task"):
            directory = workspace / directory_name
            if not directory.is_dir():
                continue
            for path in sorted(directory.rglob("*")):
                if path.is_file() and path.name not in IGNORED_MANIFEST_NAMES:
                    artifacts.append(
                        f"- {path.relative_to(workspace).as_posix()} ({path.stat().st_size} bytes)"
                    )
        if artifacts:
            sections.extend(["## Preserved partial artifacts", "\n".join(artifacts[:80])])
    return "\n\n".join(sections)[:8000] + "\n"





def make_read_only(path: Path) -> None:
    """Remove write bits from a copied input tree.

    This is defense in depth. The original source is never mounted in an Agent
    workspace, so changing permissions on a copy cannot mutate pipeline inputs.
    """

    target = path.resolve()
    if not target.exists():
        return
    for child in sorted(target.rglob("*"), reverse=True):
        mode = child.stat().st_mode
        if child.is_dir():
            child.chmod(mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
        else:
            child.chmod(mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
    mode = target.stat().st_mode
    target.chmod(mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))


def make_writable(path: Path) -> None:
    target = path.resolve()
    if not target.exists():
        return
    target.chmod(target.stat().st_mode | stat.S_IWUSR)
    for child in target.rglob("*"):
        child.chmod(child.stat().st_mode | stat.S_IWUSR)


def directory_manifest(
    root: Path,
    *,
    ignored_names: Iterable[str] = IGNORED_MANIFEST_NAMES,
) -> dict[str, Any]:
    root = root.expanduser().resolve()
    ignored = set(ignored_names)
    files: list[dict[str, Any]] = []
    if root.exists():
        for path in sorted(root.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"manifest tree contains a symbolic link: {path}")
            if not path.is_file() or path.name in ignored:
                continue
            relative = path.relative_to(root).as_posix()
            files.append(
                {
                    "path": relative,
                    "size_bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
    return {
        "format": "researchchembench.directory-manifest.v1",
        "created_at": now_utc(),
        "root_name": root.name,
        "files": files,
        "content_hash": canonical_hash(
            [{key: row[key] for key in ("path", "size_bytes", "sha256")} for row in files]
        ),
    }


def write_manifest(root: Path, path: Path | None = None) -> dict[str, Any]:
    manifest = directory_manifest(root)
    write_json(path or root / "output_manifest.json", manifest)
    return manifest


input_fingerprint = canonical_hash


def atomic_commit_tree(source: Path, destination: Path) -> None:
    """Commit a validated tree without exposing a partially copied task."""

    source = source.resolve()
    destination = destination.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.parent / f".{destination.name}.commit-{os.getpid()}"
    if temporary.exists():
        make_writable(temporary)
        shutil.rmtree(temporary)
    shutil.copytree(source, temporary, symlinks=False)
    if destination.exists():
        backup = destination.parent / f".{destination.name}.previous-{os.getpid()}"
        if backup.exists():
            make_writable(backup)
            shutil.rmtree(backup)
        os.replace(destination, backup)
        try:
            os.replace(temporary, destination)
        except Exception:
            os.replace(backup, destination)
            raise
        make_writable(backup)
        shutil.rmtree(backup)
    else:
        os.replace(temporary, destination)
