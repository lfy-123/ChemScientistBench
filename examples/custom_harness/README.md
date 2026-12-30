# Bring your own harness

[ChemScientistBench](../../README.md) · [简体中文](README_zh.md) · [Try SciAgent](#sciagent)

Complete the [environment](../../docs/setup.md) and [software](../../docs/software.md) setup first. Run the commands from the repository root.

| Starting point | Integration |
|---|---|
| A non-interactive CLI that accepts instructions, stdio MCP configuration and a workspace | Map its flags to the placeholders below. No changes to the benchmark. |
| An SDK or a different input, tool or submission format | Write a small adapter around your existing agent loop. See [SciAgent](sciagent_adapter.py). |

## Map an existing CLI

Replace these example flags with the ones your program accepts. For a binary, omit `--external-python` and start the command with the executable.

### 1. Check the integration

Replace both local paths and the example flags in every command. Place all benchmark options before `--external-command`: the remaining arguments go to your program.

```bash
bash scripts/run_main40.sh --agent external --check-harness \
  --mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

This checks executable access, task inputs, sandbox startup and MCP tool discovery for T03. It does not start your agent or call a model. Check `.cache/runtime/checks/` for the result.

### 2. Run T03 only

Your CLI must read `OPENAI_BASE_URL` and `OPENAI_API_KEY` in the sandbox. Use `{api_base}` for an explicit endpoint flag. If your client expects different variable names, map them in the adapter. The integration check does not test these settings.

Use a provider supported by your agent. Set these in one Bash session. This live run uses model credits and the [default budget](../../scripts/README.md#options), with no automatic grading.

```bash
export CSB_MODEL='<your-model-id>'
export CSB_API_BASE='https://your-provider.example/v1'
export CSB_API_KEY
read -rsp 'Research API key: ' CSB_API_KEY
```

```bash
bash scripts/run_main40.sh --agent external \
  --mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

### 3. Inspect the submission

Find the run directory in the batch summary. For a completed task, open `report/report.md`, check `report/results.json` and follow the evidence into `outputs/execution_jobs/`. Interrupted external research sessions cannot be resumed.

### 4. Grade the submission

[Configure the judge](../../docs/run.md#configure-a-judge-and-run-the-paired-benchmark), then [grade the completed workspace](../../docs/run.md#grade-a-saved-submission). Inspect `scores/summary.json` and the criterion decisions in `scores/<judge>/round_01.json`.

### 5. Run all 40 pairs

Only after testing one task, keep the same research and judge settings and use the following for **80 research runs with automatic grading**. Both modes run for each paper. Omitting the task filters also selects all 80 by default.

```bash
bash scripts/run_main40.sh --agent external \
  --mode both \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

### Command placeholders

| Placeholder | Value |
|---|---|
| `{instructions}`, `{prompt}` | Path to the complete instructions, or their text. Prefer the file to avoid OS argument limits. |
| `{workspace}`, `{submission_schema}` | Workspace and submission schema paths. |
| `{mcp_config}`, `{request}` | Temporary sandbox-only `mcpServers` JSON and standard request paths. |
| `{model}`, `{api_base}`, `{effort}` | Model ID, gateway URL and requested reasoning effort. Client and model support determine whether effort applies. |
| `{max_turns}`, `{report_reserve}`, `{timeout_seconds}` | Response cap, responses within that cap reserved for reporting and effective research seconds. |
| `{context_window_tokens}`, `{auto_compact_token_limit}` | Requested context window and compaction threshold. The adapter must implement both; the gateway does not compact conversations. |

## SciAgent

The [adapter](sciagent_adapter.py) registers the benchmark MCP tools and local file access with the [SciAgent 2.1.2](https://github.com/sciagent-ai/sciagent-cli/tree/000a69fc306870cfb5290935095351c6add65e59) agent loop.

### Install SciAgent in a separate environment

```bash
git clone https://github.com/sciagent-ai/sciagent-cli.git .cache/harness/sciagent-src
git -C .cache/harness/sciagent-src checkout 000a69fc306870cfb5290935095351c6add65e59
venv=.cache/harness/sciagent-test
uv venv --python .cache/envs/general-modern-openmpi5/bin/python "$venv"
uv pip install --python "$venv/bin/python" .cache/harness/sciagent-src mcp==1.30.0 litellm==1.115.1
```

### Check the integration without an API key

The [integration check](smoke.py) uses fixed responses to verify sandbox access, MCP calls, response counting, the reporting reminder and both submission formats. It makes no model calls, runs no scientific calculations and produces no score.

```bash
.cache/harness/sciagent-test/bin/python -B examples/custom_harness/smoke.py
```

Expect `PASS` and an output path under `.cache/runtime/checks/`.

### Run the palladium catalysis task

For [this task](../../tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md), choose a streaming Chat Completions endpoint with tool calling and enough context for the instructions and tool definitions. Replace the sample URL and model ID.

```bash
export CSB_API_BASE='https://your-provider.example/v1'
export CSB_MODEL='your-model-id'
export CSB_API_KEY
read -rs -p 'Research API key: ' CSB_API_KEY
```

```bash
bash scripts/run_main40.sh --agent external --no-score \
  --mode autonomous_research --paper-id paper_8cd7be72ae518048 \
  --external-python .cache/harness/sciagent-test/bin/python \
  --external-command examples/custom_harness/sciagent_adapter.py
```

This command uses your research API credits. For a completed run, [grade the saved workspace](../../docs/run.md#grade-a-saved-submission) without rerunning research. For automatic grading on a **new run**, [configure a judge](../../docs/run.md#configure-a-judge-and-run-the-paired-benchmark) and remove `--no-score`.

## Adapter contract

1. With no placeholders the runner appends `--request PATH`. Alternatively, pass `--request '{request}'`. Read [csb-agent-request-v1](../../evaluation/agent_plugins/protocol.py) at that path or `CSB_AGENT_REQUEST`. Load `instructions_file`, resolve `public_input_files` relative to `workspace` and read model settings from `options`.
2. The agent starts in the workspace. Its dedicated source directory and virtual environment are read-only. Do not mount the repository root. Read `csb-tools-v1` from `tools.config_file`, resolve `env_from` against the environment, connect over stdio and honor `disabled_tools`. Never log or copy the temporary MCP configuration.
3. Read `OPENAI_BASE_URL`, `OPENAI_API_KEY`, `CSB_MODEL` and `CSB_EFFORT`. Keep keys out of archived command arguments. Internet access is restricted. The gateway counts completed inference calls across roles, inserts a reporting reminder in Chat Completions, Responses and Messages requests near the time or response limit and returns 429 at exhaustion. Keep `--report-reserve` below `--max-turns`. Missing provider token counts are not reported as zero.
4. Wait for scientific jobs to finish. Write `report/report.md` and `report/results.json` per `submission_schema_file` and exit with status 0. Printing an answer is insufficient. External research sessions do not support resume.

Optional: emit one `csb-agent-event-v1` JSON object per stdout line with `run_id`, `agent_id`, `event_id`, `event` (`message`, `usage` or `error`) and applicable `text`, `model` or `usage` fields. See the [adapter](sciagent_adapter.py). Agent-reported usage is separate from gateway counts.

## Optional batch configuration

For the generic CLI, add this YAML fragment alongside your task list. Omitting `model_budget_enforcement` selects `agent_cooperative`. The main launcher selects `gateway`. The gateway rejects a total `max_tokens` limit because providers may omit usage. Only set it with a cooperative adapter that enforces it. The request's `model_budget` also carries `context_window_tokens` and `auto_compact_token_limit` for the adapter.

```yaml
agents: [my_lab]
execution_mode: local
resume: false
recovery_enabled: false
agent_allow_internet: false
agent_definitions:
  my_lab:
    kind: external
    root: /opt/my-agent
    command: [/opt/my-agent/.venv/bin/python, /opt/my-agent/adapter.py]
    model_budget_enforcement: gateway
    options: {model: your-model-id, effort: medium}
```
