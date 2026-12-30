"""Write stdio connection details only inside the sandbox's private tmpfs."""
import json
import os
from pathlib import Path
import sys


async def probe(request, servers, executable):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    if not os.access(executable, os.X_OK):
        raise RuntimeError(f"Executable unavailable inside sandbox: {executable}")
    for key in ("instructions_file", "submission_schema_file"):
        if not Path(request[key]).read_bytes():
            raise RuntimeError(f"Missing {key}")
    for name, spec in servers.items():
        async with stdio_client(StdioServerParameters(**spec)) as streams, ClientSession(*streams) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            if not tools:
                raise RuntimeError(f"No tools from {name}")
            print(f"Sandbox: executable and inputs accessible; {name}: {len(tools)} MCP tools. Model not called.")


if __name__ == "__main__":
    request = json.loads(Path(os.environ["CSB_AGENT_REQUEST"]).read_text())
    tools = json.loads(Path(request["tools"]["config_file"]).read_text())
    servers = {s["name"]: {"command": s["command"], "args": s["args"],
                           "env": {k: os.environ[v] for k, v in s["env_from"].items()}}
               for s in tools["servers"]}
    if sys.argv[1] == "--probe":
        import asyncio
        asyncio.run(probe(request, servers, sys.argv[2]))
    else:
        os.umask(0o077)
        Path("/tmp/csb-mcp.json").write_text(json.dumps({"mcpServers": servers}))
        os.execv(sys.argv[1], sys.argv[1:])
