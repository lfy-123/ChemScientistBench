"""Paths, environment variables, and agent presets for ChemScientistBench."""

from __future__ import annotations

import json
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TASKS_DIR = Path(os.environ.get("RESEARCHCHEMBENCH_TASKS_DIR", PROJECT_ROOT / "tasks")).resolve()


def _configured_task_roots() -> tuple[Path, ...]:
    """Return ordered, de-duplicated read-only task roots.

    ``RESEARCHCHEMBENCH_TASK_ROOTS`` is the v2 multi-producer interface.  It
    accepts the platform path separator, commas, or newlines so shell and
    service configuration can use whichever representation is most natural.
    The repository task directory is the default. An explicit roots setting
    replaces rather than silently appends it.
    """

    raw = os.environ.get("RESEARCHCHEMBENCH_TASK_ROOTS", "").strip()
    if not raw:
        return (TASKS_DIR,)
    normalized = raw.replace("\n", os.pathsep).replace(",", os.pathsep)
    values: list[Path] = []
    seen: set[Path] = set()
    for item in normalized.split(os.pathsep):
        if not item.strip():
            continue
        path = Path(item.strip()).expanduser().resolve()
        if path not in seen:
            values.append(path)
            seen.add(path)
    return tuple(values) or (TASKS_DIR,)


TASK_ROOTS = _configured_task_roots()
WORKSPACES_DIR = Path(
    os.environ.get("RESEARCHCHEMBENCH_WORKSPACES_DIR") or PROJECT_ROOT / "workspaces"
).resolve()


def judge_model(judge: dict) -> str:
    return judge.get("model") or os.getenv("JUDGE_MODEL_NAME") or "gpt-6.1-sol"


DEFAULT_AGENT_TIMEOUT_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_AGENT_TIMEOUT_SECONDS", "345600")
)
DEFAULT_MCP_TOOL_TIMEOUT_MS = int(
    # Keep the client deadline one minute beyond the toolbox's 96-hour
    # walltime so a valid synchronous result is not misreported as a client
    # timeout.  Asynchronous native jobs return from submission immediately.
    os.environ.get("RESEARCHCHEMBENCH_MCP_TOOL_TIMEOUT_MS", "345660000")
)
DEFAULT_COMPUTE_ACTION_TIMEOUT_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_COMPUTE_ACTION_TIMEOUT_SECONDS", "345600")
)
DEFAULT_FAST_ACTION_TIMEOUT_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_FAST_ACTION_TIMEOUT_SECONDS", "345600")
)
DEFAULT_AVAILABLE_CPU_CORES = int(
    os.environ.get("RESEARCHCHEMBENCH_AVAILABLE_CPU_CORES", "48")
)
DEFAULT_AVAILABLE_MEMORY_MB = int(
    os.environ.get("RESEARCHCHEMBENCH_AVAILABLE_MEMORY_MB", "204800")
)
DEFAULT_AVAILABLE_GPU_COUNT = int(
    os.environ.get("RESEARCHCHEMBENCH_AVAILABLE_GPU_COUNT", "0")
)
# A turn budget counts model responses, including those before a resume.
DEFAULT_MAX_TURNS = int(os.environ.get("RESEARCHCHEMBENCH_MAX_TURNS", "2000"))
DEFAULT_REPORT_RESERVE = int(os.environ.get("RESEARCHCHEMBENCH_REPORT_RESERVE", "100"))
DEFAULT_JOB_EVENT_SETTLE_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_JOB_EVENT_SETTLE_SECONDS", "60")
)
DEFAULT_JOB_EVENT_MAX_BATCH_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_JOB_EVENT_MAX_BATCH_SECONDS", "300")
)
DEFAULT_JOB_REVIEW_SECONDS = int(os.environ.get("RESEARCHCHEMBENCH_JOB_REVIEW_SECONDS", "86400"))
DEFAULT_JOB_WAIT_HEARTBEAT_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_JOB_WAIT_HEARTBEAT_SECONDS", "172800")
)
DEFAULT_JOB_INTERNAL_POLL_INTERVAL_SECONDS = int(
    os.environ.get("RESEARCHCHEMBENCH_JOB_INTERNAL_POLL_INTERVAL_SECONDS", "2")
)
DEFAULT_JOB_FAILURE_TAIL_CHARS = int(
    os.environ.get("RESEARCHCHEMBENCH_JOB_FAILURE_TAIL_CHARS", "2000")
)
DEFAULT_LIVE_PROGRESS = os.environ.get(
    "RESEARCHCHEMBENCH_LIVE_PROGRESS", "1"
).strip().casefold() not in {"0", "false", "no", "off"}
DEFAULT_PROGRESS_CONSOLE = os.environ.get(
    "RESEARCHCHEMBENCH_PROGRESS_CONSOLE", "1"
).strip().casefold() not in {"0", "false", "no", "off"}
DEFAULT_PROGRESS_MAX_CHARS = max(
    80, int(os.environ.get("RESEARCHCHEMBENCH_PROGRESS_MAX_CHARS", "600"))
)
DEFAULT_EXECUTION_MODE = os.environ.get(
    "RESEARCHCHEMBENCH_EXECUTION_MODE", "local"
).strip().casefold()
OPENCODE_MODEL = os.environ.get(
    "RESEARCHCHEMBENCH_OPENCODE_MODEL", "deepseek/deepseek-v4-flash"
)
OPENCODE_BASE_URL = os.environ.get(
    "RESEARCHCHEMBENCH_OPENCODE_BASE_URL", "https://api.deepseek.com/v1"
)

_agents_path = Path(__file__).parent / "agents.json"
try:
    with _agents_path.open("r", encoding="utf-8") as _f:
        AGENT_PRESETS = json.load(_f)
except (FileNotFoundError, json.JSONDecodeError) as exc:
    print(f"Warning: failed to load agents.json: {exc}")
    AGENT_PRESETS = {}



def chemistry_server_specs() -> list[dict]:
    from chemistry_toolbox.mcp.profiles import public_server_spec

    return [public_server_spec()]
