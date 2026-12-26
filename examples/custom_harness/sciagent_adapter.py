"""Use SciAgent's AgentLoop with the benchmark MCP server and local file I/O."""
import argparse
import json
import os
from contextlib import ExitStack
from pathlib import Path

os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"

from anyio.from_thread import start_blocking_portal
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from sciagent import AgentConfig, AgentLoop, FunctionTool, LLMClient, ToolRegistry
from sciagent.tools.atomic.file_ops import FileOpsTool


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--request", type=Path, required=True)
    args = parser.parse_args()
    request = json.loads(args.request.read_text())
    options = request["options"]
    config = AgentConfig(model="openai/" + options["model"], reasoning_effort=options["effort"],
                         working_dir=request["workspace"], state_dir=str(Path.home() / "sessions"),
                         max_iterations=request["model_budget"]["max_turns"], verbose=False)
    llm = LLMClient(model=config.model, base_url=os.environ["OPENAI_BASE_URL"],
                    reasoning_effort=config.reasoning_effort)
    tools = ToolRegistry()
    tools.register(FileOpsTool(config.working_dir))
    with start_blocking_portal() as portal, ExitStack() as stack:
        def enter(cm):
            return stack.enter_context(portal.wrap_async_context_manager(cm))

        servers = json.loads(Path(request["tools"]["config_file"]).read_text())["servers"]
        for server in servers:
            env = {k: os.environ[v] for k, v in server["env_from"].items()}
            params = StdioServerParameters(command=server["command"], args=server["args"], env=env)
            session = enter(ClientSession(*enter(stdio_client(params))))
            portal.call(session.initialize)
            for tool in portal.call(session.list_tools).tools:
                if tool.name in server["disabled_tools"]:
                    continue
                def call(*, _name=tool.name, _session=session, **kwargs):
                    result = portal.call(_session.call_tool, _name, kwargs)
                    text = "\n".join(item.text for item in result.content if item.type == "text")
                    if result.isError:
                        raise ValueError(text)
                    return text
                tools.register(FunctionTool(call, tool.name, tool.description, tool.inputSchema))
        agent = AgentLoop(config=config, tools=tools, llm=llm,
                          system_prompt="Use the provided research tools. Read and write workspace files with file_ops.")
        final = agent.run(Path(request["instructions_file"]).read_text())
        print(json.dumps({"protocol": "rcb-agent-event-v1", "run_id": request["run_id"],
                          "agent_id": "sciagent", "model": options["model"], "event": "message",
                          "event_id": "final", "text": final}))
        if final.startswith("(Error:"):
            raise SystemExit(1)


if __name__ == "__main__":
    main()
