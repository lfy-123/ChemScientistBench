"""One cohort-wide public catalog, selected once and frozen with each new run."""
from __future__ import annotations

from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path

from .paths import CONFIG_ROOT


@lru_cache(maxsize=1)
def _definition():
    value = json.loads((CONFIG_ROOT / "main40_visibility.json").read_text())
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return value, hashlib.sha256(encoded).hexdigest()


def visibility_for_task(paper_id: str) -> dict:
    value, digest = _definition()
    if any(paper_id in papers for papers in value["scope"].values()):
        return {"policy_id": value["visibility_policy_id"], "sha256": digest}
    return {}


@lru_cache(maxsize=32)
def _saved_marker(path: Path, mtime_ns: int) -> dict:
    return json.loads(path.read_text()).get("visibility", {})


def active_visibility() -> dict:
    workspace = os.environ.get("RESEARCHCHEM_MCP_WORKSPACE") or os.environ.get("RESEARCHCHEMBENCH_WORKSPACE")
    if not workspace:
        return {}
    path = Path(workspace) / "_toolbox_catalog.json"
    try:
        stamp = path.stat().st_mtime_ns
    except FileNotFoundError:
        return {}
    return _saved_marker(path, stamp)


def hidden_ids(kind: str, snapshot: dict | None = None) -> frozenset[str]:
    marker = active_visibility() if snapshot is None else snapshot.get("visibility", {})
    if not marker:
        return frozenset()
    value, digest = _definition()
    # Frozen v1 runs used this exact policy with both exclusion lists empty.
    if marker == {"policy_id": "main40_visibility_v1",
                  "sha256": "466f369e8c1322d44edb9d771315d9c6d438bdafc2940ebc2f270da1671e5b07"}:
        return frozenset()
    if marker != {"policy_id": value["visibility_policy_id"], "sha256": digest}:
        raise ValueError("Frozen toolbox visibility policy does not match this runtime")
    return frozenset(value["hidden_" + kind + "_ids"])


def public_hidden_ids(kind: str) -> frozenset[str]:
    """IDs excluded from the released benchmark surface in every new run."""
    value, _ = _definition()
    return frozenset(value["hidden_" + kind + "_ids"])


def require_software_visible(software_id: str) -> None:
    if software_id in public_hidden_ids("software_catalog") or software_id in hidden_ids("software_catalog"):
        raise ValueError(f"Software {software_id!r} is not exposed in this run")
