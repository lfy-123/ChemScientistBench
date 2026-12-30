"""Parsing and validation for batch evaluation launch specifications."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from ..repository import TaskRepository, list_tasks
from ..settings import AGENT_PRESETS


class EvalConfigError(ValueError):
    """Raised for invalid batch evaluation configuration."""


def normalize_bool(value: Any, *, name: str) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, int) and value in {0, 1}:
        return bool(value)
    if isinstance(value, str):
        normalized = value.strip().casefold()
        if normalized in {"1", "true", "yes", "on"}:
            return True
        if normalized in {"0", "false", "no", "off"}:
            return False
    raise EvalConfigError(f"{name} must be a boolean")


def validate_job_window(settle: int, max_batch: int, heartbeat: int) -> None:
    if max_batch < settle:
        raise EvalConfigError("job_event_max_batch_seconds must be >= job_event_settle_seconds")
    if heartbeat < max_batch:
        raise EvalConfigError("job_wait_heartbeat_seconds must be >= job_event_max_batch_seconds")


@dataclass(frozen=True)
class RunSpec:
    paper_id: str
    task_type: str
    agent_key: str
    repeat: int


def load_yaml(path: Path) -> dict[str, Any]:
    try:
        content = path.read_text(encoding="utf-8")
        value = yaml.safe_load(content) or {}
    except FileNotFoundError as exc:
        raise EvalConfigError(f"Config not found: {path}") from exc
    except yaml.YAMLError as exc:
        raise EvalConfigError(f"Invalid YAML in {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise EvalConfigError("Evaluation config must be a YAML mapping")
    if "agent_definitions" in value:
        # SafeLoader otherwise silently overwrites duplicate registrations.
        root = yaml.compose(content)
        definitions = [node for key, node in root.value if key.value == "agent_definitions"]
        if len(definitions) != 1:
            raise EvalConfigError("Duplicate agent_definitions mapping")
        node = definitions[0]
        if isinstance(node, yaml.MappingNode):
            names = [key.value for key, _ in node.value]
            if len(names) != len(set(names)):
                raise EvalConfigError("Duplicate agent registration in agent_definitions")
    return value


def _normalize_list(value: Any, *, name: str) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return value
    raise EvalConfigError(f"{name} must be a string or list of strings")


def _is_task_list(value: Any) -> bool:
    return isinstance(value, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("paper_id"), str)
        and isinstance(item.get("task_type"), str)
        for item in value
    )


def resolve_task_repository(config: dict[str, Any], *, config_dir: Path) -> TaskRepository:
    source = config.get("task_source")
    if source is None:
        return TaskRepository()
    if not isinstance(source, dict) or source.get("kind") != "main40" or set(source) != {"kind", "root"}:
        raise EvalConfigError("task_source requires kind=main40 and root")
    tasks = config.get("tasks")
    selected = None
    if _is_task_list(tasks):
        selected = {(item["task_type"], item["paper_id"]) for item in tasks}
    return TaskRepository([config_dir / source["root"]], selected=selected)


def resolve_specs(config: dict[str, Any], *, agent_registry=None, task_repository=None) -> list[RunSpec]:
    registry = AGENT_PRESETS if agent_registry is None else agent_registry
    agents = _normalize_list(config.get("agents", ["mock"]), name="agents")
    for agent in agents:
        if agent not in registry:
            raise EvalConfigError(
                f"Unknown agent {agent!r}; valid: {sorted(registry)}"
            )

    rows = list_tasks() if task_repository is None else list_tasks(repository=task_repository)
    raw_tasks = config.get("tasks", "all")
    if raw_tasks == "all":
        tasks = [
            {"paper_id": row["paper_id"], "task_type": row["task_type"]}
            for row in rows
        ]
    elif _is_task_list(raw_tasks):
        tasks = raw_tasks
    else:
        raise EvalConfigError("tasks must be 'all' or a list of paper_id/task_type mappings")
    known_tasks = {(row["task_type"], row["paper_id"]) for row in rows}
    unknown = [
        task for task in tasks
        if (task["task_type"], task["paper_id"]) not in known_tasks
    ]
    if unknown:
        raise EvalConfigError(f"Unknown tasks: {unknown}")

    repeats = int(config.get("repeats", 1))
    if repeats < 1:
        raise EvalConfigError("repeats must be >= 1")
    return [
        RunSpec(task["paper_id"], task["task_type"], agent, repeat)
        for task in tasks
        for agent in agents
        for repeat in range(1, repeats + 1)
    ]
