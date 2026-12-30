"""Unified FastMCP server with progressive chemistry-tool discovery."""

from __future__ import annotations

import argparse
import logging
import os
import sys

from .feedback_server import FeedbackFastMCP as FastMCP

from chemistry_toolbox.src.catalog import toolbox_overview

from .registry import load_tool_config, register_catalog_resources, register_public_tools
from .software_catalog import open_execution_prompt
from .workspace import workspace_root


def create_server(*, wait_only: bool = False) -> FastMCP:
    if wait_only:
        from .open_tools import wait_execution_jobs, TOOL_DESCRIPTIONS
        from .async_action_tools import wait_execution_events
        server = FastMCP(name="ChemScientistBench managed waits", instructions="These calls hold until a meaningful computation event. No periodic model polling is needed.")
        server.tool(name="wait_execution_jobs", description=TOOL_DESCRIPTIONS["wait_execution_jobs"])(wait_execution_jobs)
        server.tool(name="wait_execution_events")(wait_execution_events)
        return server
    config = load_tool_config()
    server = FastMCP(
        name=str(config.get("server_name", "ChemScientistBench Atomic Chemistry Toolbox")),
        instructions=toolbox_overview() + open_execution_prompt(),
    )
    register_public_tools(server)
    register_catalog_resources(server)
    return server


class AuthenticatedMCP:
    """Scope HTTP access to the controller's per-run capability."""
    def __init__(self, app, token):
        self.app, self.authorization = app, ('Bearer ' + token).encode()

    async def __call__(self, scope, receive, send):
        if scope['type'] == 'http':
            authorized = dict(scope['headers']).get(b'authorization') == self.authorization
            if not authorized or scope['path'] == '/health':
                await send({'type': 'http.response.start', 'status': 200 if authorized else 401, 'headers': []})
                await send({'type': 'http.response.body', 'body': b'ready' if authorized else b'unauthorized'})
                return
        await self.app(scope, receive, send)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wait-only", action="store_true")
    parser.add_argument(
        "--transport",
        choices=["stdio", "streamable_http"],
        default="stdio",
    )
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9010)
    parser.add_argument("--listen-fd", type=int)
    args = parser.parse_args()

    logging.basicConfig(stream=sys.stderr, level=logging.INFO)
    root = workspace_root()
    os.environ.setdefault("CSB_TOOL_LOG_DIR", str(root / "tool_logs"))
    os.chdir(root)
    server = create_server(wait_only=args.wait_only)
    if args.transport == "streamable_http":
        import uvicorn

        app = AuthenticatedMCP(server.streamable_http_app(), os.environ['CSB_MCP_AUTH_TOKEN'])
        uvicorn.run(app, host=args.host, port=args.port, fd=args.listen_fd)
    else:
        server.run(transport="stdio")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
