"""Full, immutable-per-run Action/Data/Backend catalog for the benchmark."""

from __future__ import annotations

import hashlib
import json
import os
from collections import defaultdict
from dataclasses import fields, replace
from pathlib import Path
from typing import Any, Mapping

from .models import ActionSpec, BackendSpec
from .execution_contract import action_execution_description
from .runtime import probe_all_backends
from .resources import resource_snapshot
from .actions import ACTION_SPECS
from .backend_specs import BACKEND_SPECS
from .resource_budget import resource_budget_record
from .distributed_pool import distributed_enabled, pool_snapshot
from .visibility import hidden_ids, public_hidden_ids


CATEGORY_LABELS = {
    "scientific_data_interchange": "Scientific records, schemas, and output parsing",
    "structure_and_system": "Structure, conformers, charges, and system construction",
    "cheminformatics": "Molecular descriptors, fingerprints, graph operations, and data-driven descriptor discovery",
    "molecular_electronic": "Molecular electronic structure and derived properties",
    "reaction_and_kinetics": "Reaction paths, equilibrium, and kinetics",
    "molecular_dynamics": "Molecular dynamics propagation and trajectory analysis",
    "data_sources": "External chemistry data sources",
}


def _agent_resource_contract(budget: dict[str, Any]) -> str:
    if distributed_enabled():
        pool = pool_snapshot()
        return (
            "Toolbox-managed distributed compute pool: "
            f"total_cpu_cores={pool['total_cpu_cores']}, "
            f"total_memory_mb={pool['total_memory_mb']}, "
            f"maximum_cpu_cores_per_job={pool['maximum_cpu_cores_per_job']}, "
            f"maximum_memory_mb_per_job={pool['maximum_memory_mb_per_job']}, "
            f"gpu_count={pool['gpu_count']}. Single requests must fit one worker; "
            "concurrent requests are limited by the pool's current aggregate availability "
            "and are queued rather than automatically reduced."
        )
    return (
        "Evaluator-controlled per-task resource budget: "
        f"cpu_cores={budget['cpu_cores']}, "
        f"memory_mb={budget['memory_mb']}, "
        f"gpu_count={budget['gpu_count']}. The Agent may choose requests within this "
        "envelope. Each job and all simultaneous reservations must fit the budget; "
        "accepted queued jobs wait for capacity without reserving resources. "
        "Requests are never automatically reduced."
    )


def _resource_coverage(resource: dict[str, Any]) -> str:
    kind = resource.get("kind")
    if kind == "variant_file_collection":
        return (
            f"{resource.get('variant_count', 0)} exact variants/"
            f"{resource.get('element_count', 0)} elements"
        )
    if kind == "single_file_resource":
        return "one exact registered file"
    return "runtime-managed executable"


def action_specs() -> dict[str, ActionSpec]:
    return {spec.id: spec for spec in ACTION_SPECS}


def backend_specs() -> dict[str, BackendSpec]:
    return {spec.id: spec for spec in BACKEND_SPECS}


def visible_action_specs(snapshot: dict | None = None) -> dict[str, ActionSpec]:
    hidden = hidden_ids("action", snapshot)
    return {key: spec for key, spec in action_specs().items() if key not in hidden}


def visible_backend_specs(snapshot: dict | None = None) -> dict[str, BackendSpec]:
    hidden_actions = public_hidden_ids("action") | hidden_ids("action", snapshot)
    hidden_software = public_hidden_ids("software_catalog") | hidden_ids("software_catalog", snapshot)
    result = {}
    for key, spec in backend_specs().items():
        if key in hidden_software:
            continue
        if not hidden_actions:
            result[key] = spec
            continue
        # Action-keyed contract maps are projected together with capabilities;
        # the complete, validated internal BackendSpec remains untouched.
        changes = {field.name: {k: v for k, v in value.items() if k not in hidden_actions}
                   for field in fields(spec)
                   if isinstance(value := getattr(spec, field.name), Mapping)
                   and hidden_actions.intersection(value)}
        changes["capabilities"] = tuple(x for x in spec.capabilities if x not in hidden_actions)
        result[key] = replace(spec, **changes)
    return result


def visible_resources(resources: list[dict], snapshot: dict | None = None) -> list[dict]:
    hidden = public_hidden_ids("software_catalog") | hidden_ids("software_catalog", snapshot)
    result = []
    for resource in resources:
        original = resource.get("compatible_backends", [])
        allowed = [x for x in original if x not in hidden]
        if original and not allowed:
            continue
        result.append({**resource, "compatible_backends": allowed} if original else resource)
    return result


def validate_catalog() -> None:
    actions = action_specs()
    backends = backend_specs()
    if len(actions) != len(ACTION_SPECS):
        raise ValueError("Duplicate action ids in catalog")
    if len(backends) != len(BACKEND_SPECS):
        raise ValueError("Duplicate backend ids in catalog")
    for specification in ACTION_SPECS:
        specification.validate()
        unknown = sorted(set(specification.backend_ids) - set(backends))
        if unknown:
            raise ValueError(f"Action {specification.id} references unknown backends: {unknown}")
        for backend_id in specification.backend_ids:
            if specification.id not in backends[backend_id].capabilities:
                raise ValueError(
                    f"Action {specification.id} is missing from backend {backend_id} capabilities"
                )
    for specification in backends.values():
        if not specification.capabilities:
            continue
        specification.validate()
        unknown = sorted(set(specification.capabilities) - set(actions))
        if unknown:
            raise ValueError(f"Backend {specification.id} references unknown actions: {unknown}")
        for action_id in specification.capabilities:
            if specification.id not in actions[action_id].backend_ids:
                raise ValueError(
                    f"Backend {specification.id} is missing from action {action_id} choices"
                )
        for action_id, roles in specification.component_backend_options.items():
            for role, options in roles.items():
                unknown_components = sorted(set(options) - set(backends))
                if unknown_components:
                    raise ValueError(
                        f"Backend {specification.id}/{action_id} role {role} references "
                        f"unknown component backends: {unknown_components}"
                    )
    scientific = [spec for spec in ACTION_SPECS if not spec.data_action]
    data = [spec for spec in ACTION_SPECS if spec.data_action]
    if not scientific or not data:
        raise ValueError("Catalog requires both Scientific Actions and Data Actions")


def catalog_snapshot(
    *,
    include_health: bool = True,
    resource_budget: dict[str, Any] | None = None,
    visibility: dict | None = None,
) -> dict[str, Any]:
    validate_catalog()
    marker = {"visibility": visibility} if visibility else {}
    actions = visible_action_specs(marker)
    backends = visible_backend_specs(marker)
    health = probe_all_backends(tuple(backends.values())) if include_health else {}
    payload: dict[str, Any] = {
        **marker,
        "schema_version": 7,
        "execution_layers": [
            {
                "id": "predefined_actions",
                "role": "validated common scientific operations",
                "mandatory": False,
            },
            {
                "id": "native_software",
                "role": "Agent-authored native inputs and exact allowlisted commands",
                "mandatory": False,
            },
            {
                "id": "programmable_analysis",
                "role": "Agent-authored programs in explicitly selected chemistry runtimes",
                "mandatory": False,
            },
        ],
        "discovery_mode": "progressive",
        "catalog_visibility_policy": visibility["policy_id"] if visibility else "complete_task_independent",
        "task_specific_tool_filtering": False,
        "backend_selection_policy": "per_action_explicit",
        "provider_selection_policies": sorted(
            {spec.selection_policy for spec in actions.values()}
        ),
        "scientific_resource_selection_policy": "agent_explicit_no_default",
        "automatic_fallback": False,
        "evaluation_resource_budget": resource_budget or resource_budget_record(),
        "actions": [spec.as_dict() for spec in actions.values()],
        "backends": [
            {**spec.as_dict(), "health": health.get(spec.id)}
            for spec in backends.values()
        ],
        "resources": visible_resources(resource_snapshot(), marker),
    }
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    payload["catalog_hash"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return payload


def catalog_hash(*, include_health: bool = False) -> str:
    return str(catalog_snapshot(include_health=include_health)["catalog_hash"])


def active_catalog_snapshot() -> dict[str, Any]:
    configured = (
        os.environ.get("RESEARCHCHEM_MCP_WORKSPACE", "").strip()
        or os.environ.get("RESEARCHCHEMBENCH_WORKSPACE", "").strip()
    )
    if configured:
        path = Path(configured).expanduser().resolve() / "_toolbox_catalog.json"
        if path.is_file():
            value = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(value, dict) and value.get("catalog_hash"):
                return value
    return catalog_snapshot(include_health=True)


def active_catalog_hash() -> str:
    return str(active_catalog_snapshot()["catalog_hash"])


def progressive_toolbox_overview(
    *,
    persistent: bool | None = None,
    snapshot: dict[str, Any] | None = None,
) -> str:
    """Compact first-layer index for on-demand, neutral catalog discovery."""

    actions = (
        list(snapshot.get("actions", []))
        if snapshot is not None
        else [specification.as_dict() for specification in visible_action_specs().values()]
    )
    backends = (
        list(snapshot.get("backends", []))
        if snapshot is not None
        else [specification.as_dict() for specification in visible_backend_specs().values()]
    )
    resources = (
        list(snapshot.get("resources", []))
        if snapshot is not None
        else visible_resources(resource_snapshot())
    )
    budget = (
        dict(snapshot.get("evaluation_resource_budget") or {})
        if snapshot is not None
        else resource_budget_record()
    )
    if not budget:
        budget = resource_budget_record()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for action in actions:
        grouped[str(action.get("category", ""))].append(action)

    scientific_count = sum(not bool(action.get("data_action")) for action in actions)
    data_count = len(actions) - scientific_count
    lines = [
        "The chemistry catalog frozen for this run "
        "is loaded progressively instead of placing every Action schema in the initial context. "
        f"The frozen catalog contains {len(actions)} predefined Actions "
        f"({scientific_count} Scientific Actions and {data_count} Data Actions), "
        f"{len(backends)} Backend entries, and {len(resources)} registered scientific resources. "
        "No task-specific retrieval, recommendation, ranking, automatic backend selection, retry, "
        "or fallback is performed.",
        "",
        _agent_resource_contract(budget),
        "",
        "If you do not know the exact Action id, use `search_actions` with your own scientific terms, "
        "or call `list_action_domains` for domain names and counts. Request include_action_ids=true "
        "only when you need the complete visible ID index. Use an exact category/backend "
        "filter. Call `inspect_action` before a new "
        "Action to obtain its exact inputs, provider policy, provider-specific field types, "
        "conditional rules, output contract, and fill-in `execute_action` request template; use "
        "`inspect_backend` to see one Backend's capabilities. Scientific files and model/data "
        "families are found with `search_resources` and resolved exactly with `inspect_resource`. "
        "These discovery operations only return catalog facts.",
        "",
        "Run a selected predefined Action through `execute_action`. Its request contains an explicit "
        "action_id plus backend_id, component_backends, source_id, inputs, method_spec, "
        "action_settings, and resource_limits. Numerical Actions require the provider choices "
        "declared by `inspect_action`; fixed-source and deterministic internal Actions do not accept "
        "invented provider choices. The dispatcher validates exactly what you provide and never "
        "substitutes another choice. " + action_execution_description(persistent),
        "Prepare the complete unique list of independent inputs and group those sharing the same "
        "batch_safe Action, Backend, and settings into `submit_action_batch_async` calls. The toolbox "
        "queues excess items, preserves independent results and provenance, and returns stable "
        "terminal/running/queued updates through `wait_execution_events`. Reuse pilot results; do "
        "not split a stage into overlapping batches or poll internal status files.",
        "",
        "For capabilities outside the predefined Action layer, the software-native and programmable "
        "layers remain peers. Discover exact installed programs with `list_software`, retrieve one "
        "reviewed invocation guide with `inspect_software`, and search its cached manuals with "
        "`search_software_documentation`. You may instead author a complete Python analysis program "
        "and explicitly select a listed runtime. For a calculation longer than a synchronous Action "
        "permits, author the complete native input, call `submit_native_job`, and supervise one or "
        "more native/analysis jobs with `wait_execution_jobs`; inspect one failed job or request "
        "its full collection only when needed. Submission does not change the selected software "
        "or parameters. You "
        "decide whether and how to interleave all three layers.",
        "",
        "Available Action domains:",
    ]
    for category, label in CATEGORY_LABELS.items():
        values = grouped.get(category, [])
        if not values:
            continue
        scientific = sum(not bool(value.get("data_action")) for value in values)
        data = len(values) - scientific
        kind_text = f"{scientific} scientific"
        if data:
            kind_text += f", {data} data"
        lines.append(f"- `{category}` — {label} ({kind_text} Actions).")
    lines.extend(
        [
            "",
            "An unavailable Backend remains discoverable. If an exact call fails, inspect its result "
            "and independently decide the next scientific step; the framework does not add defaults "
            "or redirect the call.",
        ]
    )
    return "\n".join(lines)


def toolbox_overview(
    *,
    persistent: bool | None = None,
    snapshot: dict[str, Any] | None = None,
) -> str:
    overview = progressive_toolbox_overview(snapshot=snapshot, persistent=persistent)
    return (
        'Chemistry MCP tools take one top-level `request` object, including parameterless calls: '
        '`{"request": {}}`. Fill-in request templates describe the fields inside `request`; '
        'wrap a filled template exactly once. For `next_tool_calls`, use the supplied `arguments` unchanged.\n\n'
        + overview
    )


def markdown_catalog(*, include_health: bool = True) -> str:
    snapshot = catalog_snapshot(include_health=include_health)
    from .paths import CONFIG_ROOT
    manifest = json.loads((CONFIG_ROOT / "public_toolbox_manifest_v2.json").read_text())
    software = manifest["software_catalog_ids"]
    backend_by_id = {backend["id"]: backend for backend in snapshot["backends"]}
    lines = [
        "# ResearchChem Atomic Tool Catalog",
        "",
        f"Catalog hash: `{snapshot['catalog_hash']}`",
        "",
        f"{len(snapshot['actions'])} predefined Actions and {len(software)} software/tool families. "
        "The backend table lists execution providers, not software families.",
        "",
        "These predefined Actions are the validated common-operation layer. They are exposed to every task but are not mandatory; the MCP server also exposes native-software and programmable-analysis layers. Provider selection follows each Action's policy.",
        "",
        "| Action | Category | Primary output | Selection policy | Providers | Required inputs | Description |",
        "|---|---|---|---|---|---|---|",
    ]
    for action in snapshot["actions"]:
        required = ", ".join(action["required_inputs"])
        if not required:
            contracts = []
            for backend_id in action["backend_ids"]:
                fields = backend_by_id[backend_id]["required_input_fields"].get(
                    action["id"], []
                )
                if fields:
                    contracts.append(f"{backend_id}({','.join(fields)})")
            required = "backend-specific: " + "; ".join(contracts) if contracts else "none"
        lines.append(
            "| {id} | {category} | {primary_output} | {policy} | {backends} | {required} | {description} |".format(
                id=action["id"],
                category=action["category"],
                primary_output=action["primary_output"],
                policy=action["selection_policy"],
                backends=", ".join(action["backend_ids"]),
                required=required,
                description=action["description"].replace("|", "\\|"),
            )
        )
    lines.extend(
        [
            "",
            "## Software and tool families",
            "",
            ", ".join(f"`{name}`" for name in software),
            "",
            "## Registered scientific resources",
            "",
            "| Resource | Kind | Backends | Version | Format | Status | Explicit selection syntax | Coverage |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for resource in snapshot["resources"]:
        coverage = _resource_coverage(resource)
        lines.append(
            "| {id} | {kind} | {backends} | {version} | {format} | {status} | {syntax} | {coverage} |".format(
                id=resource["id"],
                kind=resource.get("kind", "-"),
                backends=", ".join(resource.get("compatible_backends") or []),
                version=resource.get("version", "-"),
                format=resource.get("format", "-"),
                status=("available" if resource.get("available") else "unavailable") if include_health else "not_probed",
                syntax=resource.get("selection_syntax", "runtime-managed"),
                coverage=coverage,
            )
        )
    lines.extend(
        [
            "",
            "## Backend installation and health",
            "",
            "| Backend | Runtime | Status | Conda packages | Pip packages | Executables | External scientific data | License |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for backend in snapshot["backends"]:
        health_item = backend.get("health") or {}
        lines.append(
            "| {id} | {runtime} | {status} | {conda} | {pip} | {executables} | {data} | {license} |".format(
                id=backend["id"],
                runtime=backend["runtime"],
                status=health_item.get("status", "not_probed"),
                conda=", ".join(backend["conda_packages"]),
                pip=", ".join(backend["pip_packages"]),
                executables=", ".join(backend["executables"]),
                data="; ".join(backend["required_data_resources"]).replace("|", "\\|"),
                license=backend["license_class"],
            )
        )
    return "\n".join(lines) + "\n"
