"""Register the complete task-independent atomic Action catalog with FastMCP."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from chemistry_toolbox.src.catalog import active_catalog_snapshot, validate_catalog

from .discovery_tools import register_progressive_discovery_tools
from .open_tools import register_open_execution_tools
from .async_action_tools import register_async_action_tools
from .software_catalog import open_execution_prompt, software_resource_snapshot


PACKAGE_ROOT = Path(__file__).resolve().parent
TOOL_CONFIG_PATH = PACKAGE_ROOT / "tool_config.json"


class ToolRegistryError(RuntimeError):
    """Raised when the public atomic catalog cannot be registered safely."""


def load_tool_config() -> dict[str, Any]:
    if not TOOL_CONFIG_PATH.is_file():
        return {}
    value = json.loads(TOOL_CONFIG_PATH.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Tool configuration must be a JSON object: {TOOL_CONFIG_PATH}")
    return value


def configuration_errors(config: dict[str, Any] | None = None) -> list[str]:
    value = config or load_tool_config()
    errors: list[str] = []
    if value.get("backend_selection_policy", "per_action_explicit") != "per_action_explicit":
        errors.append("tool_config.json backend_selection_policy must be per_action_explicit")
    if value.get("automatic_fallback", False) is not False:
        errors.append("tool_config.json automatic_fallback must be false")
    if value.get("open_execution_policy") != "agent_explicit":
        errors.append("tool_config.json open_execution_policy must be agent_explicit")
    if value.get("execution_layers") != [
        "predefined_actions",
        "native_software",
        "programmable_analysis",
    ]:
        errors.append("tool_config.json must declare the three execution layers in order")
    if value.get("native_shell") is not False or value.get("programmable_shell") is not False:
        errors.append("tool_config.json native_shell and programmable_shell must be false")
    if "enabled_tools" in value or "disabled_tools" in value:
        errors.append(
            "tool_config.json cannot contain enabled_tools/disabled_tools because the "
            "benchmark exposes the complete catalog for every task"
        )
    return errors


def register_public_tools(mcp) -> list[str]:
    errors = configuration_errors()
    if errors:
        raise ToolRegistryError("; ".join(errors))
    validate_catalog()
    registered = register_progressive_discovery_tools(mcp)
    registered.extend(register_open_execution_tools(mcp))
    registered.extend(register_async_action_tools(mcp))
    return registered


def register_catalog_resources(mcp) -> None:
    @mcp.resource("researchchem://catalog")
    def complete_catalog() -> str:
        return json.dumps(active_catalog_snapshot(), ensure_ascii=False, indent=2)

    @mcp.resource("researchchem://software")
    def complete_software_inventory() -> str:
        return json.dumps(software_resource_snapshot(), ensure_ascii=False, indent=2)

    @mcp.resource("researchchem://execution-policy")
    def execution_policy() -> str:
        return open_execution_prompt()
