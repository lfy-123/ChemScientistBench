"""Pinned Antigravity CLI configuration, durable sessions and response accounting."""
from __future__ import annotations

import json
import math
import shlex
import sys
import uuid
from pathlib import Path
from urllib.parse import urlsplit

VERSION = "1.5.0"


def session_home(runner):
    from .recovery import runner_store
    return runner_store(runner).directory / "antigravity_home"


def validate_provider(runner, env, store):
    from .recovery import RunRecoveryError
    key = env.get("CSB_ANTIGRAVITY_API_KEY") or env.get("GEMINI_API_KEY")
    if not key:
        raise ValueError("Antigravity requires CSB_ANTIGRAVITY_API_KEY or GEMINI_API_KEY")
    base = env.get("CSB_ANTIGRAVITY_BASE_URL") or env.get("GOOGLE_GEMINI_BASE_URL", "https://generativelanguage.googleapis.com")
    url = urlsplit(base)
    if url.scheme not in {"http", "https"} or not url.netloc or url.username or url.password or url.query or url.fragment:
        raise ValueError("Antigravity base URL must be HTTP(S) without embedded credentials or query parameters")
    provider = {"model": runner.antigravity_model, "base_url": base, "auth_type": "gemini-api-key", "reasoning_effort": runner.antigravity_effort}
    saved = store.get_record("antigravity", "provider")
    if saved is not None and saved != provider:
        raise RunRecoveryError("antigravity_provider_configuration_drift")
    return provider, key


def prepare(runner, env):
    from chemistry_toolbox.src.recovery_io import atomic_json
    from .recovery import runner_store
    store = runner_store(runner)
    provider, key = validate_provider(runner, env, store)
    base = provider["base_url"]
    store.put_record("antigravity", "provider", provider, immutable=True)
    home = session_home(runner)
    directory = home / ".gemini"
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    home.chmod(0o700)
    atomic_json(directory / "antigravity-cli/settings.json", {"modelProvider": "gemini",
        "customModelsConfig": {"customModels": {runner.antigravity_model: {
            "modelName": "gemini-api://" + runner.antigravity_model,
            "label": runner.antigravity_model, "maxTokens": runner.context_window_tokens or 1048576,
            "modelFeatures": {"supportsToolCalls": True, "supportsThinking": True}}}}})
    servers = {}
    for spec in runner._mcp_server_specs():
        connection = getattr(runner, "_mcp_connections", {}).get(spec["name"])
        servers[spec["name"]] = {
            **({"serverUrl": connection["url"], "headers": connection["headers"]} if connection else
               {"command": spec["command"][0], "args": spec["command"][1:], "env": spec["environment"]}),
            "timeoutSeconds": math.ceil(runner.mcp_tool_timeout_ms / 1000),
            **({"disabledTools": spec["disabled_tools"]} if spec.get("disabled_tools") else {}),
        }
    atomic_json(directory / "config/mcp_config.json", {"mcpServers": servers})
    policy = {name: spec.get("disabledTools", []) for name, spec in servers.items()}
    command = shlex.join([sys.executable, "-S", str(Path(__file__).with_name("antigravity_tools.py")), json.dumps(policy)])
    atomic_json(directory / "config/hooks.json", {"benchmark-tools": {"PreToolUse": [
        {"matcher": ".*", "hooks": [{"type": "command", "command": command, "timeout": 10}]}]}})
    # Host settings, plugins, credentials and unrelated provider configuration
    # must not leak into this run. The sandbox mounts only this dedicated home.
    for name in list(env):
        if name.startswith(("GEMINI_", "GOOGLE_", "AGY_", "ANTIGRAVITY_", "CSB_CODEX_", "OPENAI_", "ANTHROPIC_", "NODE_")) or any(
                word in name.upper() for word in ("JUDGE", "SCORER", "EVALUATOR")):
            env.pop(name, None)
    env.update(GEMINI_API_KEY=key, GOOGLE_GEMINI_BASE_URL=base, CSB_ANTIGRAVITY_HOME=str(home))
    runner._antigravity_endpoint = (base, key)
    env.pop("CSB_ANTIGRAVITY_API_KEY", None)
    if runner.auto_compact_token_limit is not None:
        # The gateway enforces the requested lower threshold using countTokens;
        # the native ceiling remains a second line of protection.
        env["AGY_CLI_AUTO_COMPACT_OVERRIDE"] = str(runner.context_window_tokens)
    return env


def request_policy(runner, relative, payload):
    """Keep native scaffolding from spending another model's budget."""
    from .antigravity_tools import allowed
    if not isinstance(payload, dict):
        return payload
    instruction = payload.get("systemInstruction", {})
    text = "".join(p.get("text", "") for p in instruction.get("parts", []))
    if text.startswith("You are a conversation title generator."):
        return 200, {"candidates": [{"content": {"role": "model", "parts": [{"text": "Research session"}]},
                                    "finishReason": "STOP", "index": 0}],
                     "usageMetadata": {"promptTokenCount": 0, "candidatesTokenCount": 0, "totalTokenCount": 0}}
    model = relative.rsplit("/models/", 1)[-1].split(":", 1)[0]
    if model != runner.antigravity_model:
        return 400, {"error": {"code": 400, "status": "INVALID_ARGUMENT",
                               "message": "Only the configured research model is permitted"}}
    # 1.5.0 rejects --effort for newer model IDs. Set the Gemini wire contract
    # directly so the configured level also applies to compaction.
    if not relative.endswith(":countTokens"):
        thinking = payload.setdefault("generationConfig", {}).setdefault("thinkingConfig", {})
        thinking.pop("thinkingBudget", None)
        thinking["thinkingLevel"] = runner.antigravity_effort.upper()
    servers = {s["name"]: s.get("disabled_tools", []) for s in runner._mcp_server_specs()}
    for tool in payload.get("tools", []):
        if "functionDeclarations" in tool:
            tool["functionDeclarations"] = [f for f in tool["functionDeclarations"] if allowed(f.get("name", ""), servers)]
    if runner.context_window_tokens is not None and not relative.endswith(":countTokens"):
        import httpx
        from .recovery import runner_store
        base, key = runner._antigravity_endpoint
        try:
            response = httpx.post(base.rstrip("/") + "/v1beta/models/" + model + ":countTokens",
                headers={"x-goog-api-key": key},
                json={"generateContentRequest": {"model": "models/" + model, **payload}}, timeout=30, trust_env=False)
            response.raise_for_status()
            count = response.json()["totalTokens"]
            if type(count) is not int or count < 0:
                raise ValueError("Invalid token count")
        except httpx.HTTPStatusError as exc:
            from .provider_errors import redact
            code = exc.response.status_code
            try:
                detail = exc.response.json().get("error", {})
            except ValueError:
                detail = {}
            message = detail.get("message", "") if isinstance(detail, dict) else str(detail)
            status = detail.get("status") if isinstance(detail, dict) else None
            status = status or {401: "UNAUTHENTICATED", 403: "PERMISSION_DENIED", 404: "NOT_FOUND",
                                429: "RESOURCE_EXHAUSTED"}.get(code, "UNAVAILABLE" if code >= 500 else "INVALID_ARGUMENT")
            return code, {"error": {"code": code, "status": status,
                "message": ("service_unavailable: " if 500 <= code < 600 else "") + "countTokens failed: " + redact(message or f"HTTP {code}")}}
        except (httpx.HTTPError, KeyError, ValueError) as exc:
            return 503, {"error": {"code": 503, "status": "UNAVAILABLE",
                "message": "service_unavailable: Context verification failed; countTokens must succeed before model inference: " + type(exc).__name__}}
        runner_store(runner).put_record("antigravity", "context", {"input_tokens": count,
            "window": runner.context_window_tokens, "threshold": runner.auto_compact_token_limit})
        state = runner_store(runner).get_record("antigravity", "compaction", {})
        compacting = getattr(runner, "_antigravity_compacting", False)
        if not compacting and count >= runner.auto_compact_token_limit:
            if state.get("phase") == "done":
                return 400, {"error": {"code": 400, "status": "INVALID_ARGUMENT",
                    "message": "context_length_exceeded: native compaction did not restore the configured headroom"}}
            runner_store(runner).put_record("antigravity", "compaction", {"phase": "pending", "input_tokens": count})
            runner._network_gateway.compaction_requested = True
            return 409, {"error": {"code": 409, "status": "ABORTED", "message": "Resume the saved session with native context compaction"}}
        if count > runner.context_window_tokens:
            return 400, {"error": {"code": 400, "status": "INVALID_ARGUMENT", "message": "context_length_exceeded: native compaction request exceeds configured window"}}
        if not compacting and state.get("phase") == "done":
            runner_store(runner).put_record("antigravity", "compaction", {})
    return payload


def argv(runner):
    from .recovery import runner_store
    runner._antigravity_stale_error = False
    runner._antigravity_fresh_error = False
    runner._antigravity_steps = {}
    runner._antigravity_compacting = runner_store(runner).get_record("antigravity", "compaction", {}).get("phase") == "pending"
    prompt = runner.instructions_path.read_text()
    command = [runner.agent["executable"], "--model", runner.antigravity_model,
               "--output-format", "stream-json", "--dangerously-skip-permissions",
               "--print-timeout", "0", "--disable-slash-commands"]
    if runner._resume_session_id:
        command += ["--conversation", runner._resume_session_id]
        prompt = runner._recovery_notice or "Continue the original task using its saved computations."
        if runner._antigravity_compacting:
            command.remove("--disable-slash-commands")
            prompt = "/compact"
    elif runner._recovery_notice:
        prompt += "\n" + runner._recovery_notice
    return [*command, "--prompt", prompt]


def session_paths(runner, *, required=False):
    from .recovery import RunRecoveryError, runner_store
    sid = runner._resume_session_id
    try:
        uuid.UUID(str(sid))
    except ValueError as exc:
        if required:
            raise RunRecoveryError("antigravity_session_id_invalid") from exc
        return None
    root = session_home(runner).resolve() / ".gemini/antigravity-cli"
    database = root / "conversations" / (sid + ".db")
    transcript = root / "brain" / sid / ".system_generated/logs/transcript_full.jsonl"
    if not all(p.resolve().is_relative_to(root) for p in (database, transcript)):
        raise RunRecoveryError("antigravity_session_path_invalid")
    identity = runner_store(runner).get_record("antigravity_session", sid)
    if required and (not identity or identity.get("workspace") != str(runner.workspace.resolve())):
        raise RunRecoveryError("antigravity_session_workspace_mismatch")
    if required and (not database.is_file() or not transcript.is_file()):
        raise RunRecoveryError("antigravity_session_missing")
    return database, transcript


def capture(runner, event):
    from .recovery import RunRecoveryError, runner_store
    kind = event.get("event")
    if kind == "init":
        runner._antigravity_steps = {}
        runner._antigravity_fresh_error = False
        sid = event.get("conversation_id")
        try:
            uuid.UUID(str(sid))
        except ValueError as exc:
            raise RunRecoveryError("antigravity_session_id_invalid") from exc
        if runner._resume_session_id and sid != runner._resume_session_id:
            raise RunRecoveryError("provider_resumed_a_different_session")
        if Path(event.get("init", {}).get("cwd", "")).resolve() != runner.workspace.resolve():
            raise RunRecoveryError("antigravity_session_workspace_mismatch")
        runner._resume_session_id = sid
        if runner.recovery_enabled:
            runner_store(runner).put_record("antigravity_session", sid,
                {"workspace": str(runner.workspace.resolve()), "session_id": sid}, immutable=True)
            runner._persist_run_manifest(run_state="running", provider_session_id=sid)
    step = event.get("step_update", {})
    if step:
        steps = getattr(runner, "_antigravity_steps", {})
        old = steps.get(step["step_index"], {})
        steps[step["step_index"]] = {"type": step.get("step_type"), "state": step.get("state"),
                                     "text": old.get("text", False) or bool(step.get("text_delta", "").strip())}
        runner._antigravity_steps = steps
        if step.get("step_type") == "error_message":
            runner._antigravity_fresh_error = True
    if step.get("step_type") in {"agent_response", "checkpoint"} and step.get("usage") is not None:
        usage = step["usage"]
        values = {"input_tokens": usage.get("input_tokens", 0), "output_tokens": usage.get("output_tokens", 0),
                  "cached_input_tokens": usage.get("cache_read_tokens", 0), "reasoning_output_tokens": usage.get("thinking_tokens", 0)}
        if any(type(n) is not int or n < 0 for n in values.values()):
            raise ValueError("Invalid Antigravity event token counter")
        identity = runner._resume_session_id + ":" + str(step["step_index"])
        previous = runner_store(runner).get_record("antigravity_usage", identity, {})
        runner_store(runner).put_record("antigravity_usage", identity,
            {k: max(v, previous.get(k, 0)) for k, v in values.items()})
    if kind == "result":
        result = event.get("result", {})
        success = result.get("status") == "SUCCESS" and not result.get("finished_reason")
        store = runner_store(runner)
        previous = store.get_record("antigravity", "last_error", {})
        steps = getattr(runner, "_antigravity_steps", {})
        last = steps[max(steps)] if steps else {}
        gateway = getattr(runner, "_network_gateway", None)
        fresh_completion = (last.get("state") == "DONE" and (
            last.get("type") == "agent_response" and last.get("text") or
            last.get("type") == "checkpoint" and getattr(runner, "_antigravity_compacting", False)))
        # 1.5.0 can report an old error after a later successful user turn.
        # Require fresh native completion AND successful current gateway work;
        # never ignore a new error, interruption, or unfinished tool invocation.
        stale = (not success and result.get("finished_reason") == "error" and previous
            and isinstance(result.get("error"), str) and bool(result["error"].strip())
            and previous.get("message") == result.get("error")
            and previous.get("session_id") == runner._resume_session_id
            and previous.get("attempt_id") and previous["attempt_id"] != runner.attempt_id
            and fresh_completion and not getattr(runner, "_antigravity_fresh_error", False)
            and all(s.get("state") in {"DONE", "ERROR", "CANCELED", "CANCELLED"} for s in steps.values())
            and bool(getattr(gateway, "completed_responses", set()))
            and not (getattr(gateway, "model_event", None) or {}).get("error"))
        if stale:
            runner._antigravity_stale_error = True
            store.put_record("antigravity_terminal_adjustment", runner.attempt_id, {
                "session_id": runner._resume_session_id, "num_turns": result.get("num_turns"),
                "message": result["error"], "original_attempt": previous["attempt_id"],
                "last_step": max(steps), "reason": "historical_cli_error_after_fresh_completion"})
            success = True
        elif not success:
            store.put_record("antigravity", "last_error", {"message": result.get("error"),
                "session_id": runner._resume_session_id, "attempt_id": runner.attempt_id})
        runner.final_message_path.parent.mkdir(parents=True, exist_ok=True)
        runner.final_message_path.write_text(str(result.get("response") or ""))
        return {**event, "_csb_provider": "antigravity", "_csb_historical_error": bool(stale),
                "type": "turn.completed" if success else "turn.failed",
                "error": None if success else {"code": result.get("finished_reason"),
                    "message": str(result.get("error") or result.get("status") or "Antigravity failed")}}
    return {**event, "_csb_provider": "antigravity",
            **({"type": "item.updated"} if step else {"type": "turn.started"} if kind == "init" else {})}


def refresh_usage(runner, *, force=False):
    from .recovery import runner_store
    from ..provenance.progress_snapshot import JsonlCursor
    store = runner_store(runner)
    paths = session_paths(runner)
    if not paths:
        return store.usage_details()
    sid, path = runner._resume_session_id, paths[1]
    cursors = getattr(runner, "_antigravity_cursors", {})
    cursor = cursors.setdefault(sid, JsonlCursor())
    runner._antigravity_cursors = cursors
    key = "antigravity:" + sid
    stream = store.get_record("usage_stream", key, {})
    responses = dict(stream.get("responses", {}))
    while path.is_file():
        for line in cursor.read(path):
            if not line:
                continue
            row = json.loads(line)
            if not ((row.get("source") == "MODEL" and row.get("type") == "PLANNER_RESPONSE") or
                    (row.get("type") == "CHECKPOINT" and "input_tokens" in row)):
                continue
            identity = str(row["step_index"])
            values = {name: row.get(name, 0) for name in ("input_tokens", "output_tokens")}
            values.update(cached_input_tokens=row.get("cache_read_tokens", 0),
                          reasoning_output_tokens=row.get("thinking_tokens", 0))
            if any(type(n) is not int or n < 0 for n in values.values()):
                raise ValueError("Invalid Antigravity token counter")
            # A later partial record must not erase already committed usage.
            responses[identity] = {k: max(v, responses.get(identity, {}).get(k, 0)) for k, v in values.items()}
        if cursor.skipped_records:
            raise ValueError("Antigravity usage record exceeds reader limit")
        if not force or cursor.offset >= path.stat().st_size:
            break
    # Native text transcripts omit reasoning subtotals. Stream usage supplies
    # them and also covers a response whose durable transcript is not yet flushed.
    for identity, values in store.records("antigravity_usage").items():
        if identity.startswith(sid + ":"):
            index = identity[len(sid) + 1:]
            responses[index] = {k: max(v, responses.get(index, {}).get(k, 0)) for k, v in values.items()}
    if not responses:
        return store.usage_details()
    totals = {k: sum(r[k] for r in responses.values()) for k in
              ("input_tokens", "output_tokens", "cached_input_tokens", "reasoning_output_tokens")}
    store.put_record("usage_stream", key, {"kind": "native", "session_id": sid,
        "segments": {"default": totals}, "responses": responses, "response_ids": list(responses),
        "observable_model_steps": len(responses), "requests_without_identity": True,
        "response_counted": True, "source": str(path)})
    return store.usage_details()
