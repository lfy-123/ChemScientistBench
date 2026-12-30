"""Launch an external system without importing its dependencies into the runner."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from .registry import AgentConfigError, check_harness_path, evaluator_environment, sensitive_name

BASE_ENVIRONMENT = ("PATH", "LANG", "LC_ALL", "LC_CTYPE", "TZ", "SYSTEMROOT", "LD_LIBRARY_PATH", "SSL_CERT_FILE", "SSL_CERT_DIR")


def main40_definition(args):
    command = list(args.external_command)
    if args.external_root and (Path(args.external_root) / command[0]).is_file():
        command[0] = str((Path(args.external_root) / command[0]).absolute())
    if args.external_python:
        if not Path(command[0]).is_file():
            raise AgentConfigError("External Python entry point not found: " + command[0])
        command = [args.external_python, str(Path(command[0]).absolute()), *command[1:]]
    from .registry import validate_external_definition
    definition = validate_external_definition("external", {
        "command": command, "root": args.external_root,
        "options": {"model": args.model, "effort": args.effort},
        "model_budget_enforcement": "gateway",
    }, config_dir=Path.cwd())
    if args.api_base:
        from urllib.parse import urlsplit
        url = urlsplit(args.api_base)
        if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password or url.query or url.fragment:
            raise AgentConfigError("Use an HTTP(S) base URL without credentials or query parameters")
    return definition


def preflight_external(runner) -> None:
    if runner.recovery_enabled or runner.resume_enabled:
        raise AgentConfigError("external_resume_unsupported: external agents do not use the Codex recovery lifecycle")
    if runner.execution_mode != "local":
        raise AgentConfigError("external_execution_mode_unsupported: only local is currently validated")
    if runner.model_wait_strategy != "provider_default":
        raise AgentConfigError("external_wait_strategy_unsupported")
    if runner.agent["model_budget_enforcement"] == "gateway":
        if runner.max_tokens is not None:
            raise AgentConfigError("The external gateway enforces max_turns, not max_tokens; use agent_cooperative for a client-managed token limit")
        if runner.agent_allow_internet:
            raise AgentConfigError("Gateway accounting requires the isolated model network")
        if runner.report_reserve >= runner.max_turns:
            raise AgentConfigError("Set --report-reserve below --max-turns, or use 0")
    command = runner.agent["command"]
    executable = shutil.which(command[0])
    if not executable:
        raise AgentConfigError(f"External executable not found or not executable: {command[0]}")
    # Keep venv symlinks intact: resolving them can select a different Python environment.
    command[0] = os.path.abspath(executable)
    check_harness_path(Path(command[0]))
    prefix = Path(command[0]).parent.parent
    if (prefix / "pyvenv.cfg").is_file():
        check_harness_path(prefix)
    runner.agent["model"] = str(runner.agent["options"].get("model", ""))
    build_external_argv(runner, preflight=True)
    missing = [name for name in runner.agent["env_allowlist"] if name not in os.environ]
    if missing:
        raise AgentConfigError(f"Required external environment variables are unset: {missing}")


def build_external_argv(runner, *, preflight=False):
    workspace = runner.workspace.resolve()
    request = workspace / "_agent_protocol/request.json"
    command = runner.agent["command"]
    fields = {
        "instructions": runner.instructions_path.resolve(), "workspace": workspace,
        "submission_schema": workspace / "submission_schema.json", "request": request,
        "mcp_config": "/tmp/csb-mcp.json", "model": runner.agent.get("model", ""),
        "api_base": getattr(runner, "_network_env", {}).get("OPENAI_BASE_URL", ""),
        "effort": runner.agent["options"].get("effort", ""), "max_turns": runner.max_turns,
        "timeout_seconds": runner.timeout_seconds, "report_reserve": runner.report_reserve,
        "context_window_tokens": runner.context_window_tokens or "",
        "auto_compact_token_limit": runner.auto_compact_token_limit or "",
    }
    def replace(match):
        key = match[1]
        if key == "prompt":
            return "" if preflight else runner.instructions_path.read_text()
        if key not in fields:
            raise AgentConfigError(f"Unknown external command placeholder: {match[0]}")
        return str(fields[key])
    token = re.compile(r"\{([a-zA-Z_]\w*)\}")
    if not any(token.search(arg) for arg in command[1:]):
        return [*command, "--request", str(request)]
    return [command[0], *(token.sub(replace, arg) for arg in command[1:])]


def build_external_environment(runner, definition) -> dict[str, str]:
    env = {name: os.environ[name] for name in BASE_ENVIRONMENT if name in os.environ}
    env.setdefault("PATH", os.defpath)
    env.update({name: os.environ[name] for name in definition["env_allowlist"] if name in os.environ})
    if definition["model_budget_enforcement"] == "gateway":
        env.update(OPENAI_BASE_URL=os.getenv("CSB_API_BASE") or "http://127.0.0.1:1/v1",
                   OPENAI_API_KEY=os.getenv("CSB_API_KEY", ""), CSB_MODEL=definition["model"],
                   CSB_EFFORT=str(definition["options"].get("effort", "")))
    home = runner.workspace / "_agent_protocol" / "home"
    home.mkdir(parents=True, exist_ok=True)
    env.update(HOME=str(home), XDG_CONFIG_HOME=str(home / ".config"),
               XDG_CACHE_HOME=str(home / ".cache"), XDG_DATA_HOME=str(home / ".local/share"),
               PYTHONUNBUFFERED="1", GIT_CEILING_DIRECTORIES=str(runner.workspace.parent),
               CSB_AGENT_REQUEST=str(runner.workspace / "_agent_protocol/request.json"))
    # Tool credentials are transported in the environment, never embedded in JSON.
    for spec in runner._mcp_server_specs():
        for name, value in spec.get("environment", {}).items():
            if sensitive_name(name) and not evaluator_environment(name):
                env[name] = str(value)
    return env


def check(runner):
    """Run the actual relay in a disposable sandbox, without invoking the model."""
    from ..execution import sandbox
    runner.setup_workspace()
    status = "failed"
    try:
        sandbox.prepare(runner)
        env = runner._agent_environment()
        env.pop("OPENAI_API_KEY", None)
        proc = sandbox.launch(runner, [sys.executable, str(Path(__file__).with_name("guest.py")), "--probe",
                                      runner.agent["command"][0]], env, start_new_session=True)
        try:
            if proc.wait(timeout=120):
                raise AgentConfigError("Harness sandbox or MCP probe failed")
            status = "preflight_ready"
        except subprocess.TimeoutExpired:
            runner._agent_sandbox.stop(force=True)
            proc.wait(timeout=10)
            raise AgentConfigError("Harness probe timed out")
    finally:
        sandbox.close(runner)
        runner._write_meta(status)


def finalize_external_jobs(runner, *, reason, grace_seconds=7.0):
    """Close submission admission and drain evaluator-owned work before archival."""
    import time
    from chemistry_toolbox.mcp.job_manager import JobManager
    from chemistry_toolbox.src.execution_states import ACTIVE_STATES, TERMINAL_STATES

    manager = JobManager(runner.workspace, run_id=runner.run_id)
    initial = manager.reconcile()
    control = manager.store.get_record("control", "current", {})
    if control.get("command") != "cancel":
        manager.store.put_record("control", "current", {"command": "finalize", "reason": reason})
    # Retain evidence of active work even if the daemon cancels it immediately
    # after admission closes. A quick cancellation must not turn an early exit
    # into a valid completion.
    after_close = manager.reconcile()
    seen = {item["entity_id"] for item in initial["results"]}
    initial["results"].extend(item for item in after_close["results"] if item["entity_id"] not in seen)
    states = [item["state"] for item in initial["results"]]
    initial["summary"] = {"total": len(states), "active": sum(s in ACTIVE_STATES for s in states),
                          "terminal": sum(s in TERMINAL_STATES for s in states),
                          "needs_reconciliation": states.count("needs_reconciliation")}
    errors = []
    for row in manager.store.list_jobs():
        if row["state"] not in TERMINAL_STATES:
            try:
                manager.cancel_entity(row["entity_id"], row["entity_type"],
                                      reason="deadline" if reason == "timeout" else "cancel")
            except Exception as exc:
                errors.append(f"{row['entity_id']}: {type(exc).__name__}: {exc}")
    deadline = time.monotonic() + grace_seconds
    final = manager.reconcile()
    while (final["summary"]["active"] or final["summary"]["needs_reconciliation"]) and time.monotonic() < deadline:
        time.sleep(0.1)
        final = manager.reconcile()
    return {"reason": reason, "initial_reconciliation": initial,
            "final_reconciliation": final, "errors": errors}
