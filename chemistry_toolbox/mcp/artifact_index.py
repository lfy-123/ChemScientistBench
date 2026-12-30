"""Read job artifacts in a disposable process; stalled storage cannot hold its caller."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import time

IDLE_TIMEOUT_SECONDS = 60


def scan_artifacts(workspace, directory):
    # Progress and the response live on node-local storage, not the filesystem under test.
    with tempfile.TemporaryDirectory(prefix="csb-artifact-index-", dir="/tmp") as temporary:
        temporary = Path(temporary)
        progress, response = temporary / "progress", temporary / "response.json"
        with (temporary / "stderr").open("w+") as errors:
            child = subprocess.Popen([sys.executable, str(Path(__file__).resolve()),
                str(workspace), str(directory), str(temporary)], stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=errors, close_fds=True)
            changed, seen, timed_out = time.monotonic(), None, False
            try:
                while child.poll() is None:
                    stamp = progress.stat().st_mtime_ns if progress.exists() else None
                    if stamp != seen:
                        changed, seen = time.monotonic(), stamp
                    if time.monotonic() - changed >= IDLE_TIMEOUT_SECONDS:
                        timed_out = True
                        break
                    time.sleep(.05)
            finally:
                if child.poll() is None:
                    child.kill()
                    try:
                        child.wait(timeout=1)
                    except subprocess.TimeoutExpired:
                        pass  # A kernel I/O waiter may retain SIGKILL until I/O returns.
            location = progress.read_text() if progress.exists() else str(directory)
            if timed_out:
                return [], {"code": "result_index_timeout", "category": "result_delivery",
                    "message": f"Artifact indexing made no progress for {IDLE_TIMEOUT_SECONDS} seconds; index is incomplete. "
                               "Files are retained. Restore filesystem access before retrying collection.",
                    "source_file": location, "worker_pid": child.pid}
            try:
                if child.returncode:
                    errors.seek(0)
                    raise ValueError(f"Artifact index worker exited {child.returncode}: " + errors.read()[-2000:])
                value = json.loads(response.read_text())
                return value["files"], value["error"]
            except (OSError, ValueError, KeyError, TypeError) as exc:
                return [], {"code": "result_index_error", "category": "result_delivery",
                    "message": str(exc), "source_file": location}


def _scan(workspace, directory, temporary):
    workspace, directory, temporary = map(Path, (workspace, directory, temporary))
    progress = temporary / "progress"
    files, problem = [], None
    location = str(directory)

    def walk(parent):
        nonlocal location
        location = str(parent.relative_to(workspace))
        progress.write_text(location)
        with os.scandir(parent) as entries:
            entries = sorted(entries, key=lambda entry: entry.name)
        for entry in entries:
            if entry.name.startswith("."):
                continue
            path = Path(entry.path)
            location = str(path.relative_to(workspace))
            progress.write_text(location)
            info = path.lstat()
            if stat.S_ISDIR(info.st_mode):
                yield from walk(path)
            elif stat.S_ISREG(info.st_mode):
                yield path, info

    try:
        for path, info in walk(directory):
            digest, updated = hashlib.sha256(), time.monotonic()
            with path.open("rb") as stream:
                while chunk := stream.read(1024 * 1024):
                    digest.update(chunk)
                    if time.monotonic() - updated >= 1:
                        progress.touch()
                        updated = time.monotonic()
            files.append({"path": location, "sha256": digest.hexdigest(), "size_bytes": info.st_size})
    except (OSError, ValueError) as exc:
        problem = {"code": "result_index_error", "category": "result_delivery",
                   "message": str(exc), "source_file": location}
    (temporary / "response.json").write_text(json.dumps({"files": sorted(files, key=lambda x: x["path"]), "error": problem}))


if __name__ == "__main__":
    _scan(*sys.argv[1:])
