"""Antigravity 1.5.0 stream events, without treating a user turn as a response."""


def normalize_antigravity_event(event):
    value = {"provider": "antigravity", "kind": "unparsed", "raw": event,
             "session_id": event.get("conversation_id"), "phase": None,
             "call_id": None, "status": "unknown"}
    kind = event.get("event")
    if kind == "init":
        value.update(kind="session", phase="started", model=event.get("init", {}).get("model"))
    elif kind == "step_update":
        step = event.get("step_update", {})
        value["session_id"] = step.get("conversation_id") or value["session_id"]
        state = step.get("state")
        phase = "completed" if state in {"DONE", "ERROR", "CANCELED", "CANCELLED"} else "started"
        status = "success" if state == "DONE" else "failed" if phase == "completed" else "running"
        if step.get("step_type") == "tool":
            info = step.get("tool_info", {})
            name = step.get("tool_name") or info.get("name", "unknown")
            arguments = info.get("parameters", {})
            server = None
            if name == "call_mcp_tool":
                server, name = arguments.get("ServerName"), arguments.get("ToolName", name)
                arguments = arguments.get("Arguments", {})
            value.update(kind="mcp_tool" if server or name.startswith("mcp_") else "native_tool",
                         tool=name, server=server, arguments=arguments,
                         call_id=str(step["step_index"]), phase=phase, status=status,
                         result_preview=info.get("output"), error=info.get("error"))
        elif step.get("step_type") in {"agent_response", "user_input"}:
            value.update(kind="message", role="assistant" if step["step_type"] == "agent_response" else "user",
                         text=step.get("text_delta", ""), phase=phase, status=status, usage=step.get("usage"))
    elif kind == "result":
        result = event.get("result", {})
        success = (result.get("status") == "SUCCESS" and not result.get("finished_reason")) or event.get("_rcb_historical_error", False)
        value.update(kind="turn", phase="completed" if success else "failed",
                     status="success" if success else "failed", error=result.get("error"),
                     session_id=result.get("conversation_id"), usage=result.get("usage"))
        if event.get("_rcb_historical_error"):
            value["historical_cli_error"] = result.get("error")
            value["error"] = None
    elif event.get("type") == "error":
        value.update(kind="error", status="failed", error=event.get("error"))
    return value
