from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from src.contracts import (
    PIPELINE_CONTRACT,
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    TASK_MODES,
)

MODEL_ROLES = (
    "stage02_screening",
    "stage03_screening",
    "stage05_boundary_reviewer",
    "stage05_feasibility_judge",
    "builder",
    "judge",
)

CODEX_WIRE_APIS = frozenset({"chat_completions", "responses"})
TOOL_CHOICE_POLICIES = frozenset({"auto", "required_until_artifact", "required", "none"})
RESPONSE_FORMAT_POLICIES = frozenset({"auto", "json_schema", "json_object", "none"})
MODEL_PROTOCOL_KEYS = (
    "codex_wire_api",
    "tool_choice_policy",
    "response_format_policy",
)
DEFAULT_MODEL_PROTOCOL = {
    "codex_wire_api": "chat_completions",
    "tool_choice_policy": "auto",
    "response_format_policy": "auto",
}

# These names belonged to the retired computational/balanced pipelines.  A
# breaking-change copy must reject them wherever they occur in a configuration
# tree; merely ignoring a nested occurrence would make a run appear to use the
# new contract while an old scientific route is still active.
RETIRED_CONFIG_KEYS = frozenset(
    {
        "workflow_inventory",
        "software_mappings",
        "software_coverage",
        "workflow_coverage",
        "phenomenon_card",
        "phenomenon_cards",
        "experimental_core_candidate",
        "v5_1_balanced_roles",
        "computational_mode",
        "two_mode",
        "task_modes",
        "validation_archetype",
        "grobid_extract",
        "grobid_quantities",
        "scientific_review_model_role",
        "converter_harness",
    }
)


def _normalize_late_stage_budget_fields(stage_name: str, section: dict[str, Any]) -> None:
    """Normalize historical Stage06/07 budget names once at config load.

    Older local templates used ``synthesis_*`` for Stage06 and generic budget
    names for Stage07.  Keeping the alias handling here makes the stage
    implementations consume one canonical contract and lets us reject a
    conflicting pair instead of silently choosing one value.
    """

    aliases = (
        {
            "synthesis_timeout_seconds": "timeout_seconds",
            "synthesis_max_tool_calls": "max_tool_calls",
            "synthesis_finalization_reserve": "finalization_reserve",
            "synthesis_recovery_max_tool_calls": "recovery_max_tool_calls",
        }
        if stage_name == "stage06"
        else {
            "max_tool_calls": "audit_repair_max_tool_calls",
            "finalization_reserve": "audit_repair_finalization_reserve",
            "recovery_max_tool_calls": "audit_repair_recovery_max_tool_calls",
        }
    )
    for old, canonical in aliases.items():
        if old not in section:
            continue
        if canonical in section and section[canonical] != section[old]:
            raise ValueError(
                f"{stage_name}.{old} conflicts with {stage_name}.{canonical}; "
                "keep only the canonical field"
            )
        section.setdefault(canonical, section[old])
        del section[old]


def _reject_retired_config_fields(value: Any, *, path: str = "$") -> None:
    """Fail closed on retired scientific fields at any nesting depth.

    This is intentionally a key scan rather than a permissive projection.  A
    caller must remove old fields from its template instead of relying on the
    loader to silently discard them.
    """

    findings: list[str] = []

    def visit(node: Any, node_path: str) -> None:
        if isinstance(node, dict):
            for key, child in node.items():
                key_text = str(key)
                child_path = f"{node_path}.{key_text}"
                if key_text in RETIRED_CONFIG_KEYS:
                    findings.append(child_path)
                visit(child, child_path)
        elif isinstance(node, list):
            for index, child in enumerate(node):
                visit(child, f"{node_path}[{index}]")

    visit(value, path)
    if findings:
        preview = ", ".join(sorted(findings)[:12])
        suffix = "..." if len(findings) > 12 else ""
        raise ValueError(f"config contains retired fields: {preview}{suffix}")


def default_config() -> dict[str, Any]:
    """Settings for scripts/run_pipeline.sh. Only key names go into run snapshots."""
    workspace = os.getenv("RUN_DIR", "runs/current")
    workers = int(os.getenv("SCREEN_WORKERS", "8"))
    screening = {
        "base_url": "https://api.example.invalid/v1",
        "base_url_env": "RCB_NEW_API_BASE_URL", "api_key_env": "RCB_NEW_API_KEY",
        "workers": workers, "use_proxy": False, "max_tokens": 12288,
    }
    review = {**screening, "timeout_seconds": 1200, "fallback_strategy": "random_one"}
    codex = {
        "base_url": "https://api.example.invalid/v1",
        "model": "gpt-5.6-sol", "reasoning_effort": "high", "workers": 4,
        "timeout_seconds": 1800, "chat_template_kwargs": {},
    }
    agent = {
        "workers": int(os.getenv("AGENT_WORKERS", "1")),
        "timeout_seconds": int(os.getenv("AGENT_TIMEOUT", "7200")),
        "retry_backoff_seconds": 5, "retry_max_seconds": 60,
        "codex_chat_json_schema": True, "filesystem_isolation": True,
    }
    return {
        "pipeline_contract": PIPELINE_CONTRACT, "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE, "task_archetype": TASK_ARCHETYPE,
        "workspace": workspace,
        "registry": {
            "database": f"{workspace}/registry/paper_screening_registry.sqlite",
            "export_jsonl": f"{workspace}/registry/exports/paper_screening_registry.jsonl",
        },
        "stop_after": os.getenv("STOP_AFTER", "stage07"),
        "source": {"root": os.getenv("PAPERS_DIR", "datasets/papers")},
        "resume_completed_stages": True,
        "stage01": {
            "package": {"workers": workers, "network_workers": workers, "enable_network": False},
            "normalization": {"grobid": {"workers": int(os.getenv("GROBID_WORKERS", "4"))}},
        },
        "stage02": {"workers": workers, "classification_max_tokens": 12288},
        "stage03": {"workers": workers},
        "stage04": {"mineru": {
            "enabled": True, "workers": int(os.getenv("MINERU_WORKERS", "1")),
            "request_batch_size": int(os.getenv("MINERU_BATCH_SIZE", "1")),
            "timeout_seconds": int(os.getenv("MINERU_TIMEOUT", "3000")),
        }},
        "stage05": {"workers": workers},
        "stage06": {**agent, "max_tool_calls": int(os.getenv("BUILDER_TOOL_CALLS", "120"))},
        "stage07": {
            **agent, "audit_repair_max_tool_calls": int(os.getenv("JUDGE_TOOL_CALLS", "120")),
            "blind_review_max_tool_calls": int(os.getenv("BLIND_REVIEW_TOOL_CALLS", "30")),
        },
        "models": {
            "stage02_screening": {**screening, "model": "DeepSeek-V4-Pro"},
            "stage03_screening": {**screening, "model": "Nex-N2-Pro"},
            "stage05_boundary_reviewer": {
                **review, "model": "Nex-N2-Pro", "model_env": "RCB_NEW_STAGE05_AUDITOR_MODEL",
                "max_tokens": 3072,
            },
            "stage05_feasibility_judge": {
                **review, "model": "Qwen3.8-27B", "model_env": "RCB_NEW_STAGE05_ROUTER_MODEL",
                "max_tokens": 8192,
            },
            "builder": {**codex, "max_tokens": 16384},
            "judge": {**codex, "max_tokens": 8192},
        },
        "microbatch": {
            "enabled": True, "size": int(os.getenv("MICROBATCH_SIZE", "10")),
            "concurrency": workers, "buffer_size": workers, "resume": True,
            "stage_concurrency": {"stage01": 2, "stage04": 1},
        },
    }


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    if path is None:
        source = Path(__file__).resolve().parents[1] / "scripts/run_pipeline.sh"
        raw = default_config()
    else:
        source = _logical_path(path)
        raw = json.loads(source.read_text(encoding="utf-8"))
    base = source.parent if path is not None else source.parent.parent
    _reject_retired_config_fields(raw)
    misplaced_stage03 = sorted(
        set(raw.get("stage03") or {})
        & {
            "toolbox_capabilities",
            "toolbox_capability_cards",
            "mechanism_toolbox_max_tokens",
            "resource_budget",
            "software_aliases",
            "external_software_aliases",
        }
    )
    misplaced_stage04 = sorted(
        set(raw.get("stage04") or {})
        & {"toolbox_capabilities", "toolbox_capability_cards"}
    )
    if misplaced_stage03 or misplaced_stage04:
        raise ValueError(
            "toolbox and feasibility configuration belongs only to stage05; misplaced fields: "
            + ", ".join(
                [
                    *(f"stage03.{key}" for key in misplaced_stage03),
                    *(f"stage04.{key}" for key in misplaced_stage04),
                ]
            )
        )
    if raw.get("pipeline_contract") != PIPELINE_CONTRACT:
        raise ValueError(
            f"pipeline requires pipeline_contract={PIPELINE_CONTRACT!r}; "
            f"received {raw.get('pipeline_contract')!r}"
        )
    for key, expected in (
        ("pipeline_mode", PIPELINE_MODE),
        ("task_type", TASK_TYPE),
        ("task_archetype", TASK_ARCHETYPE),
    ):
        if str(raw.get(key) or "").strip() != expected:
            raise ValueError(f"root {key} must be explicitly set to {expected!r}")
    config = raw
    modes = config.setdefault("stage06", {}).setdefault("output_modes", list(TASK_MODES))
    if not isinstance(modes, list) or len(modes) != len(TASK_MODES) or set(modes) != set(TASK_MODES):
        raise ValueError("stage06.output_modes must contain both task modes exactly once")
    for stage in ("stage06", "stage07"):
        section = config.get(stage, {})
        if section.get("task_mode") or set(section.get("output_modes", TASK_MODES)) != set(TASK_MODES):
            raise ValueError("Production Stage06/07 requires paired task modes")
    config["config_path"] = str(source)
    config["workspace"] = str(_resolve(base, config.get("workspace", "runs/current")))
    registry = config.setdefault("registry", {})
    registry.setdefault("enabled", True)
    registry["database"] = str(
        _resolve(
            base,
            registry.get("database", "registry/paper_screening_registry.sqlite"),
        )
    )
    registry["export_jsonl"] = str(
        _resolve(
            base,
            registry.get("export_jsonl", "registry/exports/paper_screening_registry.jsonl"),
        )
    )
    source_config = config.setdefault("source", {})
    if source_config.get("root"):
        source_config["root"] = str(_resolve(base, source_config["root"]))
    config.setdefault("stage03", {})
    stage01 = config.setdefault("stage01", {})
    normalization = stage01.setdefault("normalization", {})
    config.pop("execution", None)
    normalization.setdefault("grobid", {}).pop("base_url", None)
    stage02 = config.setdefault("stage02", {})
    # The verifier is part of the sole Stage02 contract, not a selectable
    # historical routing mode.
    stage02.setdefault("independent_evidence_verifier", True)
    stage04 = config.setdefault("stage04", {})
    mineru = stage04.setdefault("mineru", {})
    mineru.setdefault("workers", 1)
    mineru.setdefault("request_batch_size", 1)
    mineru.setdefault("cleanup_successful_intermediates", True)
    # Old templates must not override the public benchmark inventory.
    stage05 = config.setdefault("stage05", {})
    for key in ("toolbox_capabilities", "toolbox_capability_cards", "resource_budget"):
        stage05.pop(key, None)
    stage06 = config.setdefault("stage06", {})
    stage07 = config.setdefault("stage07", {})
    _normalize_late_stage_budget_fields("stage06", stage06)
    _normalize_late_stage_budget_fields("stage07", stage07)
    stage06.setdefault("max_tool_calls", 120)
    stage06.setdefault("finalization_reserve", 12)
    stage06.setdefault("recovery_max_tool_calls", 8)
    stage07.setdefault("audit_repair_max_tool_calls", 120)
    stage07.setdefault("audit_repair_finalization_reserve", 16)
    stage07.setdefault("audit_repair_recovery_max_tool_calls", 160)
    for stage in (stage06, stage07):
        stage.pop("toolbox_capabilities", None)
        stage.pop("toolbox_capability_cards", None)
        stage.setdefault("harness", "codex")
        stage.setdefault("idle_timeout_seconds", 300)
        stage.setdefault("max_tool_output_characters", 12000)
        stage.setdefault("model_context_window", 1_000_000)
        stage.setdefault("model_auto_compact_token_limit", 750_000)
        stage.setdefault("model_auto_compact_token_limit_scope", "total")
        stage.setdefault("workers", 1)
        stage.setdefault("timeout_seconds", 3600)
        # Source/identity review can legitimately occupy most of an Agent
        # attempt. Keep idle/overall limits without a shorter implicit deadline
        # that kills active work before its first validated scientific receipt.
        stage.setdefault("first_milestone_timeout_seconds", stage["timeout_seconds"])
        stage.setdefault("post_milestone_timeout_seconds", stage["timeout_seconds"])
        stage.setdefault("max_attempts", 3)
        stage.setdefault("retry_backoff_seconds", 2)
        stage.setdefault("retry_max_seconds", 30)
        stage.setdefault("resume", True)
    config.setdefault("microbatch", {})
    _normalize_model_roles(config)
    for name in ("stage02", "stage03", "stage04", "stage05", "stage06", "stage07"):
        config[name].update(pipeline_mode=PIPELINE_MODE, task_type=TASK_TYPE, task_archetype=TASK_ARCHETYPE)
    _validate(config)
    return config


def _apply_model_protocol_profile(value: dict[str, Any], inherited=None) -> None:
    name = str(value.get("model", "")).casefold()
    defaults = inherited or DEFAULT_MODEL_PROTOCOL
    if name in {"gpt-5.6-sol", "deepseek-v4-flash", "deepseek-v4-pro",
                "deepseek-v4-pro-0813", "deepseek-v4-pro-0814"}:
        defaults = {
            "codex_wire_api": "responses" if name == "gpt-5.6-sol" else "chat_completions",
            "tool_choice_policy": "required_until_artifact", "response_format_policy": "none",
        }
    for key in MODEL_PROTOCOL_KEYS:
        value.setdefault(key, defaults[key])


def _normalize_model_roles(config: dict[str, Any]) -> None:
    models = config.setdefault("models", {})
    retired_or_unknown = sorted(set(models) - set(MODEL_ROLES))
    if retired_or_unknown:
        raise ValueError(
            "models contains retired or unknown roles: " + ", ".join(retired_or_unknown)
        )
    missing_roles = [role for role in MODEL_ROLES if role not in models]
    if missing_roles:
        raise ValueError(
            "models must explicitly configure every current role; missing: "
            + ", ".join(missing_roles)
        )
    for role in MODEL_ROLES:
        value = models.setdefault(role, {})
        value.setdefault("enabled", True)
        value.setdefault("timeout_seconds", 900)
        value.setdefault("retries", 2)
        value.setdefault("max_tokens", 2048)
        # Vendor-specific thinking controls are opt-in. Sending even
        # {"type": "disabled"} breaks endpoints that only accept reasoning_effort.
        value.setdefault("thinking", None)
        value.setdefault("workers", 1)
        value.setdefault("cache", True)
        value.setdefault("api_key_env", f"RCB_{role.upper()}_API_KEY")
        fallbacks = value.setdefault("fallback_models", [])
        if not isinstance(fallbacks, list) or any(not isinstance(item, dict) for item in fallbacks):
            raise ValueError(f"models.{role}.fallback_models must be a list of objects")
        value.setdefault(
            "use_proxy",
            role
            in {
                "stage05_boundary_reviewer",
                "stage05_feasibility_judge",
                "builder",
                "judge",
            },
        )
        value.setdefault("proxy_url_env", "HTTPS_PROXY")
        env_prefix = f"RCB_{role.upper()}"
        base_url_env = str(value.get("base_url_env") or f"{env_prefix}_BASE_URL")
        model_env = str(value.get("model_env") or f"{env_prefix}_MODEL")
        value["base_url"] = os.environ.get(base_url_env) or value.get("base_url")
        # Do not proxy local model requests.
        try:
            hostname = urlparse(str(value.get("base_url") or "")).hostname
        except ValueError:
            hostname = None
        if hostname in {"127.0.0.1", "localhost", "::1"}:
            value["use_proxy"] = False
        model_override = os.environ.get(model_env)
        if model_override:
            if str(value.get("model") or "").casefold() != model_override.casefold():
                inferred = _model_thinking_kwargs(model_override)
                value["chat_template_kwargs"] = inferred or {}
                value["thinking"] = None
            value["model"] = model_override
        reasoning_effort = os.environ.get(f"{env_prefix}_REASONING_EFFORT")
        if reasoning_effort:
            value["reasoning_effort"] = reasoning_effort.strip().casefold()
        _apply_model_protocol_profile(value)
        for key in MODEL_PROTOCOL_KEYS:
            environment_value = os.environ.get(f"{env_prefix}_{key.upper()}")
            if environment_value:
                value[key] = environment_value.strip().casefold()
        if value.get("chat_template_kwargs") is None:
            inferred_kwargs = _model_thinking_kwargs(str(value.get("model") or ""))
            if inferred_kwargs:
                value["chat_template_kwargs"] = inferred_kwargs
                value["thinking"] = None
        fallback_env = os.environ.get(f"{env_prefix}_FALLBACK_MODELS", "").strip()
        if fallback_env:
            fallbacks[:] = [
                {"model": name.strip(), "chat_template_kwargs": _model_thinking_kwargs(name)}
                for name in fallback_env.split(",")
                if name.strip()
            ]
        fallback_strategy_env = os.environ.get(f"{env_prefix}_FALLBACK_STRATEGY", "").strip()
        if fallback_strategy_env:
            value["fallback_strategy"] = fallback_strategy_env.casefold()
        strategy = str(value.get("fallback_strategy", "sequential")).strip().casefold()
        if strategy not in {"sequential", "random_one", "random_single"}:
            raise ValueError(f"models.{role}.fallback_strategy must be sequential or random_one")
        value["fallback_strategy"] = "random_one" if strategy == "random_single" else strategy
        for fallback in fallbacks:
            fallback.setdefault("base_url", value.get("base_url"))
            fallback.setdefault("api_key_env", value.get("api_key_env"))
            fallback.setdefault("timeout_seconds", value.get("timeout_seconds"))
            fallback.setdefault("retries", value.get("retries"))
            fallback.setdefault("max_tokens", value.get("max_tokens"))
            fallback.setdefault("use_proxy", value.get("use_proxy"))
            _apply_model_protocol_profile(fallback, value)


def _model_thinking_kwargs(model: str) -> dict[str, bool]:
    name = model.casefold()
    if name.startswith("deepseek") or name.startswith("kimi"):
        return {"thinking": False}
    if name.startswith("glm") or name.startswith("qwen") or name == "nex-n2-pro":
        return {"enable_thinking": False}
    return {}


def _validate(config: dict[str, Any]) -> None:
    for stage in ("stage03", "stage05"):
        if (config.get(stage) or {}).get("model_pool") is not None:
            from src.core.paper_model_pool import validate_model_pool
            validate_model_pool(config[stage]["model_pool"], stage=stage)
    models = config["models"]
    for stage in ("stage06", "stage07"):
        harness = str(config[stage].get("harness") or "").casefold()
        if harness != "codex":
            raise ValueError(f"{stage}.harness must be codex for autonomous_research")
        config[stage]["harness"] = harness
        if int(config[stage].get("workers", 1)) < 1:
            raise ValueError(f"{stage}.workers must be at least 1")
        if int(config[stage].get("timeout_seconds", 1)) < 1:
            raise ValueError(f"{stage}.timeout_seconds must be positive")
        if int(config[stage].get("max_attempts", 1)) < 1:
            raise ValueError(f"{stage}.max_attempts must be at least 1")
        budget_fields = (
            ("max_tool_calls", "finalization_reserve", "recovery_max_tool_calls")
            if stage == "stage06"
            else (
                "audit_repair_max_tool_calls",
                "audit_repair_finalization_reserve",
                "audit_repair_recovery_max_tool_calls",
            )
        )
        for field in budget_fields:
            if int(config[stage].get(field, 0)) < 0:
                raise ValueError(f"{stage}.{field} must be non-negative")
        for field in (
            "idle_timeout_seconds",
            "first_milestone_timeout_seconds",
            "post_milestone_timeout_seconds",
        ):
            if float(config[stage].get(field, 0)) <= 0:
                raise ValueError(f"{stage}.{field} must be positive")
        if not isinstance(config[stage].get("resume"), bool):
            raise ValueError(f"{stage}.resume must be true or false")
    for role in MODEL_ROLES:
        model = models[role]
        if model.get("enabled", True) and (not model.get("base_url") or not model.get("model")):
            raise ValueError(f"models.{role} requires base_url and model")
        if int(model.get("workers", 1)) < 1:
            raise ValueError(f"models.{role}.workers must be at least 1")
        if not isinstance(model.get("use_proxy"), bool):
            raise ValueError(f"models.{role}.use_proxy must be true or false")
        if str(model.get("codex_wire_api") or "") not in CODEX_WIRE_APIS:
            raise ValueError(
                f"models.{role}.codex_wire_api must be one of {sorted(CODEX_WIRE_APIS)}"
            )
        if str(model.get("tool_choice_policy") or "") not in TOOL_CHOICE_POLICIES:
            raise ValueError(
                f"models.{role}.tool_choice_policy must be one of {sorted(TOOL_CHOICE_POLICIES)}"
            )
        if str(model.get("response_format_policy") or "") not in RESPONSE_FORMAT_POLICIES:
            raise ValueError(
                f"models.{role}.response_format_policy must be one of "
                f"{sorted(RESPONSE_FORMAT_POLICIES)}"
            )
        if role in {"builder", "judge"} and model.get("fallback_models"):
            raise ValueError(
                f"models.{role}.fallback_models must be empty; Stage06/07 model fallback is disabled"
            )
    for stage_name in ("stage06", "stage07"):
        stage = config[stage_name]
        for key, allowed in (
            ("tool_choice_policy", TOOL_CHOICE_POLICIES),
            ("response_format_policy", RESPONSE_FORMAT_POLICIES),
        ):
            if stage.get(key) is not None and str(stage[key]) not in allowed:
                raise ValueError(f"{stage_name}.{key} must be one of {sorted(allowed)}")
    for stage, dedicated_role in (
        ("stage02", "stage02_screening"),
        ("stage03", "stage03_screening"),
    ):
        configured_role = config[stage].get("model_role", dedicated_role)
        if configured_role != dedicated_role:
            raise ValueError(f"{stage}.model_role must be {dedicated_role}")
        config[stage]["model_role"] = dedicated_role
    for stage, expected in (
        ("stage05", "stage05_feasibility_judge"),
        ("stage06", "builder"),
        ("stage07", "judge"),
    ):
        role = config[stage].get("model_role", expected)
        if role != expected:
            raise ValueError(f"{stage}.model_role must be {expected}")
        config[stage]["model_role"] = expected
    boundary_role = config["stage05"].get(
        "boundary_model_role", "stage05_boundary_reviewer"
    )
    if boundary_role != "stage05_boundary_reviewer":
        raise ValueError(
            "stage05.boundary_model_role must be stage05_boundary_reviewer"
        )
    config["stage05"]["boundary_model_role"] = boundary_role
    stop_after = str(config.get("stop_after", "stage07"))
    if stop_after not in {f"stage{index:02d}" for index in range(1, 8)}:
        raise ValueError("stop_after must be stage01 through stage07")
    config["stop_after"] = stop_after
    if not isinstance(config["registry"]["enabled"], bool):
        raise ValueError("registry.enabled must be true or false")
    microbatch = config["microbatch"]
    for key in ("size", "concurrency", "buffer_size"):
        if int(microbatch.get(key, 1)) < 1:
            raise ValueError(f"microbatch.{key} must be at least 1")
    stage_concurrency = microbatch.setdefault("stage_concurrency", {})
    for stage, value in stage_concurrency.items():
        if stage not in {"stage01", "stage02", "stage03", "stage04", "stage05"}:
            raise ValueError(f"microbatch.stage_concurrency has unknown stage: {stage}")
        if int(value) < 1:
            raise ValueError(f"microbatch.stage_concurrency.{stage} must be at least 1")
    mineru = config["stage04"].get("mineru") or {}
    for key in ("workers", "request_batch_size"):
        if int(mineru[key]) < 1:
            raise ValueError(f"stage04.mineru.{key} must be at least 1")
    if not isinstance(mineru.get("cleanup_successful_intermediates"), bool):
        raise ValueError("stage04.mineru.cleanup_successful_intermediates must be true or false")


def _resolve(base: Path, value: str | Path) -> Path:
    return _logical_path(value, base=base)


def _logical_path(value: str | Path, *, base: Path | None = None) -> Path:
    path = Path(value).expanduser()
    if not path.is_absolute():
        logical_base = base or Path(os.environ.get("PWD") or os.getcwd())
        path = logical_base / path
    return Path(os.path.normpath(str(path)))
