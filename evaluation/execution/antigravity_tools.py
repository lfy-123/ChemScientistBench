"""Shared exposure policy and native PreToolUse guard for Antigravity."""
import json
import sys

FILE_TOOLS = {"read_file", "write_file", "edit_file", "view_file", "list_dir", "find_by_name", "grep_search", "write_to_file",
              "replace_file_content", "multi_replace_file_content", "sed_file"}


def allowed(name, servers, arguments=None):
    if name in FILE_TOOLS:
        return True
    if name == "call_mcp_tool":
        return arguments is None or (arguments.get("ServerName") in servers and
            arguments.get("ToolName") not in servers[arguments["ServerName"]])
    return any(name.startswith("mcp_" + server + "_") and
               name[len(server) + 5:] not in disabled for server, disabled in servers.items())


if __name__ == "__main__":
    servers = json.loads(sys.argv[1])
    call = json.load(sys.stdin).get("toolCall", {})
    permitted = allowed(call.get("name", ""), servers, call.get("args", {}))
    print(json.dumps({"decision": "allow" if permitted else "deny",
                      **({} if permitted else {"reason": "Use the scoped chemistry MCP for computation and job waiting."})}))
