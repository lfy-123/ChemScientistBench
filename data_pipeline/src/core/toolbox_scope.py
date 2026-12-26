"""Stage05 uses the public benchmark catalog, without probing installed software."""

import sys
from functools import cache
from pathlib import Path

import yaml

from src.contracts import canonical_hash, read_json


@cache
def research_inventory() -> dict:
    """Freeze the public action bindings and native tools for this process."""
    project = Path(__file__).resolve().parents[3]
    config = project / "chemistry_toolbox" / "config"
    manifest = read_json(config / "public_toolbox_manifest_v2.json")
    if str(project) not in sys.path:
        sys.path.insert(1, str(project))
    from chemistry_toolbox.src.actions import ACTION_SPECS
    from chemistry_toolbox.src.backend_specs import BACKEND_SPECS

    guides = yaml.safe_load((config / "native_software_guides.yaml").read_text())["software"]
    actions = {a.id: a for a in ACTION_SPECS}
    providers = {b.id: b for b in BACKEND_SPECS}
    if (set(actions) != set(manifest["actions"])
            or set(providers) | set(guides) != set(manifest["software_catalog_ids"])):
        raise ValueError("Public toolbox manifest and software definitions disagree")

    backends = {}
    for name in manifest["software_catalog_ids"]:
        backend = providers.get(name)
        row = {"actions": sorted(backend.capabilities) if backend else []}
        if backend:
            row["description"] = backend.description
            if backend.method_schema:
                row["method_constraints"] = backend.method_schema
            if backend.allowed_method_values:
                row["allowed_method_values"] = backend.allowed_method_values
            if backend.supported_system_types:
                row["system_types"] = backend.supported_system_types
        if name in guides:
            row["native_purpose"] = guides[name]["purpose"]
        backends[name] = row

    declared = {(a.id, name) for a in ACTION_SPECS for name in a.backend_ids}
    bound = {(action, name) for name, row in backends.items() for action in row["actions"]}
    if declared != bound or any(not a.backend_ids for a in ACTION_SPECS):
        raise ValueError("Public action and backend bindings disagree")
    inventory = {
        "actions": {name: actions[name].description for name in manifest["actions"]},
        "backends": backends,
    }
    return {**inventory, "inventory_hash": canonical_hash(inventory)}
