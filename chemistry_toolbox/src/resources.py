"""Read-only scientific-resource registry with explicit agent selection.

The resource configuration is controlled by the benchmark operator. Requests may
refer only to entries declared there; arbitrary host paths remain forbidden. No
function in this module chooses a pseudopotential or parameter family for the
agent.
"""

from __future__ import annotations

import json
import os
import re
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote

from .environment_layout import resolve_configured_path as _declared_path
from .paths import CONFIG_ROOT

DEFAULT_RESOURCE_CONFIG = CONFIG_ROOT / "toolbox_resources.json"
_RESOURCE_ID = re.compile(r"^[a-z][a-z0-9_]*$")
_SELECTION_KEY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.+-]*$")


def resource_config_path() -> Path:
    configured = os.environ.get("RESEARCHCHEM_RESOURCE_CONFIG", "").strip()
    return Path(configured).expanduser().resolve() if configured else DEFAULT_RESOURCE_CONFIG


@lru_cache(maxsize=4)
def _load_config_at(path_text: str) -> dict[str, Any]:
    path = Path(path_text)
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("selection_policy") != "agent_explicit_no_default":
        raise ValueError("Resource registry must declare agent_explicit_no_default")
    resources = payload.get("resources")
    if not isinstance(resources, list):
        raise ValueError("Resource registry requires a resources list")
    seen: set[str] = set()
    for item in resources:
        if not isinstance(item, dict):
            raise ValueError("Every resource entry must be an object")
        resource_id = str(item.get("id", ""))
        if not _RESOURCE_ID.fullmatch(resource_id) or resource_id in seen:
            raise ValueError(f"Invalid or duplicate resource id: {resource_id!r}")
        seen.add(resource_id)
        if not str(item.get("path", "")).strip():
            raise ValueError(f"Resource {resource_id} requires a path")
        kind = item.get("kind")
        if kind not in {"variant_file_collection", "single_file_resource", "backend_executable"}:
            raise ValueError(f"Unsupported scientific resource kind: {kind!r}")
        if kind == "variant_file_collection" and not item.get("manifest"):
            raise ValueError(
                f"Variant-file resource {resource_id} requires a manifest"
            )
    return payload


def load_resource_config() -> dict[str, Any]:
    """Load the operator-controlled registry without probing or selecting entries."""

    return _load_config_at(str(resource_config_path()))


def resource_specs() -> dict[str, dict[str, Any]]:
    return {str(item["id"]): dict(item) for item in load_resource_config()["resources"]}


def is_resource_reference(value: Any) -> bool:
    return (
        isinstance(value, str)
        and value.startswith("resource://")
    ) or (
        isinstance(value, dict)
        and isinstance(value.get("resource_id"), str)
    )


def parse_resource_reference(value: Any) -> tuple[str, str | None]:
    if isinstance(value, dict) and isinstance(value.get("resource_id"), str):
        resource_id = value["resource_id"].strip()
        if value.get("selection") is not None and value.get("element") is not None:
            raise ValueError("ResourceRef cannot contain both selection and element")
        selection_value = value.get("selection", value.get("element"))
        selection = (
            str(selection_value).strip() if selection_value is not None else None
        )
        extra = sorted(set(value) - {"resource_id", "selection", "element"})
        if extra:
            raise ValueError(f"Unknown ResourceRef fields: {extra}")
        return resource_id, selection
    if isinstance(value, str) and value.startswith("resource://"):
        remainder = unquote(value[len("resource://") :])
        if not remainder or remainder.startswith("/"):
            raise ValueError("Resource URI must contain a resource id")
        parts = remainder.split("/")
        if len(parts) > 2 or any(not part for part in parts):
            raise ValueError(
                "Resource URI syntax is resource://<resource_id>[/<selection>]"
            )
        return parts[0], parts[1] if len(parts) == 2 else None
    raise ValueError("Expected ResourceRef object or resource:// URI")


def variant_manifest(specification: dict[str, Any]) -> dict[str, Any]:
    path = _declared_path(str(specification["manifest"]))
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"Resource manifest must be an object: {path}")
    variants = payload.get("variants")
    if not isinstance(variants, dict):
        raise ValueError(f"Variant resource manifest requires a variants object: {path}")
    return variants


def resolve_resource_reference(value: Any) -> Path:
    """Resolve exactly one declared ResourceRef to a read-only file.

    This function performs validation only. It never searches across collections,
    chooses a default family or substitutes an unavailable entry.
    """

    resource_id, selection = parse_resource_reference(value)
    specifications = resource_specs()
    if resource_id not in specifications:
        raise ValueError(f"Unknown scientific resource: {resource_id!r}")
    specification = specifications[resource_id]
    if not bool(specification.get("selectable", True)):
        raise ValueError(f"Resource {resource_id!r} is runtime-managed, not request-selectable")
    root = _declared_path(str(specification["path"]))
    kind = specification.get("kind")
    if kind == "variant_file_collection":
        if not selection or not _SELECTION_KEY.fullmatch(selection):
            raise ValueError(
                f"Resource {resource_id!r} requires an explicit safe variant selection"
            )
        manifest = variant_manifest(specification)
        if selection not in manifest:
            raise ValueError(
                f"Resource {resource_id!r} does not contain variant {selection}"
            )
        filename_field = str(
            specification.get("manifest_filename_field", "relative_path")
        )
        record = manifest[selection]
        if not isinstance(record, dict) or not isinstance(
            record.get(filename_field), str
        ):
            raise ValueError(
                f"Resource manifest has no {filename_field!r} for variant {selection}"
            )
        candidate = (root / record[filename_field]).resolve()
        try:
            candidate.relative_to(root)
        except ValueError as exc:
            raise ValueError("Resource reference escapes its declared root") from exc
        if not candidate.is_file():
            raise FileNotFoundError(f"Registered resource file is missing: {candidate}")
        return candidate
    if selection is not None:
        raise ValueError(f"Resource {resource_id!r} does not accept a selection suffix")
    if kind == "single_file_resource":
        if not root.is_file():
            raise FileNotFoundError(f"Registered resource file is missing: {root}")
        return root
    raise ValueError(f"Resource {resource_id!r} is not a request-selectable file resource")


def resource_reference_metadata(value: Any) -> dict[str, Any]:
    resource_id, selection = parse_resource_reference(value)
    specification = resource_specs().get(resource_id)
    if specification is None:
        return {
            "resource_id": resource_id,
            "selection": selection,
            "registered": False,
        }
    result: dict[str, Any] = {
        "resource_id": resource_id,
        "selection": selection,
        "registered": True,
        "kind": specification.get("kind"),
        "version": specification.get("version"),
        "format": specification.get("format"),
        "compatible_backends": list(specification.get("compatible_backends") or []),
    }
    if specification.get("kind") == "variant_file_collection":
        record = variant_manifest(specification).get(selection)
        if record is not None:
            result["selection_metadata"] = record
            if isinstance(record, dict) and record.get("element"):
                result["element"] = record["element"]
    return result


def collect_resource_references(value: Any) -> list[dict[str, Any]]:
    """Collect explicit references from a nested request for provenance."""

    found: list[dict[str, Any]] = []

    def visit(item: Any) -> None:
        if is_resource_reference(item):
            found.append(resource_reference_metadata(item))
            return
        if isinstance(item, dict):
            for child in item.values():
                visit(child)
        elif isinstance(item, (list, tuple)):
            for child in item:
                visit(child)

    visit(value)
    unique: dict[tuple[str, str | None], dict[str, Any]] = {}
    for item in found:
        unique[(str(item["resource_id"]), item.get("selection"))] = item
    return list(unique.values())


def _variant_metadata(
    specification: dict[str, Any],
) -> tuple[list[str], list[str]]:
    manifest = variant_manifest(specification)
    variants = sorted(str(key) for key in manifest)
    elements = sorted(
        {
            str(record["element"])
            for record in manifest.values()
            if isinstance(record, dict) and record.get("element")
        }
    )
    return variants, elements


def resource_snapshot() -> list[dict[str, Any]]:
    """Return catalog-safe resource metadata and lightweight availability probes."""

    result = []
    for specification in load_resource_config()["resources"]:
        item = dict(specification)
        root = _declared_path(str(item["path"]))
        file_kinds = {"backend_executable", "single_file_resource"}
        available = root.is_file() if item.get("kind") in file_kinds else root.is_dir()
        item["available"] = available
        item["selection_required"] = bool(item.get("selectable", True))
        if item.get("kind") == "variant_file_collection":
            item["selection_syntax"] = f"resource://{item['id']}/<Variant>"
            if available:
                try:
                    variants, elements = _variant_metadata(item)
                    item["variants"] = variants
                    item["variant_count"] = len(variants)
                    item["elements"] = elements
                    item["element_count"] = len(elements)
                except (OSError, ValueError, json.JSONDecodeError) as exc:
                    item["available"] = False
                    item["probe_error"] = str(exc)
        elif item.get("kind") == "single_file_resource":
            item["selection_syntax"] = f"resource://{item['id']}"
            if available:
                item["size_bytes"] = root.stat().st_size
        elif item.get("kind") == "backend_executable":
            target_value = item.get("install_target")
            target = None
            if target_value:
                configured = Path(str(target_value)).expanduser()
                target = _declared_path(configured.parent) / configured.name
            item["configured_target"] = bool(target and target.is_file())
        result.append(item)
    return result


def resources_for_backends(backend_ids: Iterable[str]) -> list[dict[str, Any]]:
    selected = set(backend_ids)
    return [
        item for item in resource_snapshot()
        if selected.intersection(item.get("compatible_backends") or [])
    ]
