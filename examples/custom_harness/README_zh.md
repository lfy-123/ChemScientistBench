# 接入第三方 Harness

[项目首页](../../README_zh.md) · [English](README.md) · [直接运行 SciAgent 示例](#sciagent)

先完成[环境准备](../../docs/zh/setup.md)和[本机软件安装](../../docs/zh/software.md)，在仓库根目录执行命令。接入时无需改评估代码。

| 已有智能体 | 需要做什么 |
|---|---|
| 已有非交互式 CLI，支持读题、加载 stdio MCP 配置和写文件 | 将现有参数映射到下面的占位符。 |
| 只有 SDK，或输入、工具和交付格式不同 | 编写适配器，读取标准请求并调用已有的智能体。参考 [SciAgent 适配器](sciagent_adapter.py)。 |

## 映射已有命令

假设你的脚本叫 `main.py`。把示例中的参数名换成它实际接受的名称。原生可执行程序不填 `--external-python`，直接把程序名放在 `--external-command` 后面。

### 1. 检查接入

每条命令中的程序路径、Python 路径和示例参数名都需要按实际情况替换。选题和评分参数必须放在 `--external-command` 前面，后面的参数全部交给你的程序。

```bash
bash scripts/run_main40.sh --agent external --check-harness \
  --mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

这一步只检查 T03 的可执行文件、任务输入、沙箱和 MCP 工具发现，不启动你的程序，也不调用模型。检查结果保存在 `.cache/runtime/checks/`。

### 2. 只运行 T03

请确认沙箱内的程序读取 `OPENAI_BASE_URL` 和 `OPENAI_API_KEY`。如需显式传入服务地址，使用 `{api_base}`；如程序使用其他变量名，在适配器内做映射。接入检查不验证这些设置。

在同一 Bash 终端配置智能体支持的模型服务。这一步会消耗模型额度，使用[默认预算](../../scripts/README_zh.md#默认参数)，暂不自动评分。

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

### 3. 检查提交

在批次摘要中找到运行目录。任务完成后阅读 `report/report.md`，核对 `report/results.json` 和 `outputs/execution_jobs/` 中的计算证据。第三方科研会话中断后不能续跑。

### 4. 为报告评分

[配置裁判](../../docs/zh/run.md#配置裁判并运行配对评估)，再[为已完成的任务评分](../../docs/zh/run.md#独立评分)。查看 `scores/summary.json` 的总分和 `scores/<judge>/round_01.json` 的逐项判定。

### 5. 运行完整评估

确认单题流程正常后，保留模型和裁判配置，运行下面的命令将**启动 80 次科研并自动评分**。每道题运行两个版本。不指定题号和模式时，默认也会运行全部 80 个任务。

```bash
bash scripts/run_main40.sh --agent external \
  --mode both \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

### 命令占位符

| 占位符 | 值 |
|---|---|
| `{instructions}`、`{prompt}` | 完整任务指令的文件路径、正文。优先用文件，避免系统命令长度限制。 |
| `{workspace}`、`{submission_schema}` | 当前工作区、交付格式文件路径。 |
| `{mcp_config}`、`{request}` | 沙箱内的临时 `mcpServers` JSON、标准请求路径。 |
| `{model}`、`{api_base}`、`{effort}` | 模型 ID、受控网关、推理强度。是否生效取决于客户端和模型。 |
| `{max_turns}`、`{report_reserve}`、`{timeout_seconds}` | 响应总额度、其中预留给收尾的次数、有效科研秒数。 |
| `{context_window_tokens}`、`{auto_compact_token_limit}` | 上下文窗口和压缩阈值。两者由适配器执行，网关不负责压缩会话。 |

## SciAgent

[SciAgent 适配器](sciagent_adapter.py)将化学工具箱的 MCP 工具和本地文件读写接入 [SciAgent 2.1.2](https://github.com/sciagent-ai/sciagent-cli/tree/000a69fc306870cfb5290935095351c6add65e59) 的 `AgentLoop`。

### 安装独立环境

```bash
git clone https://github.com/sciagent-ai/sciagent-cli.git .cache/harness/sciagent-src
git -C .cache/harness/sciagent-src checkout 000a69fc306870cfb5290935095351c6add65e59
venv=.cache/harness/sciagent-test
uv venv --python .cache/envs/general-modern-openmpi5/bin/python "$venv"
uv pip install --python "$venv/bin/python" .cache/harness/sciagent-src mcp==1.30.0 litellm==1.115.1
```

### 检查接口（无需密钥）

[接口检查](smoke.py)使用固定响应验证沙箱、MCP 工具调用、响应计数、收尾提醒和两份交付文件的格式。此命令不调用模型、不执行科学计算，也不产生分数。

```bash
.cache/harness/sciagent-test/bin/python -B examples/custom_harness/smoke.py
```

检查通过时输出 `PASS`，结果保存在 `.cache/runtime/checks/`。

### 运行钯催化任务

[这道题](../../tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md)使用支持流式 Chat Completions 和工具调用的模型服务。请确认上下文能容纳完整题面与工具定义，并替换示例地址和模型 ID。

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

此命令使用科研模型额度。已完成的任务可以[独立评分](../../docs/zh/run.md#独立评分)，无需重跑科研。仅在**新开任务**并希望自动评分时，先[配置裁判](../../docs/zh/run.md#配置裁判并运行配对评估)，再去掉 `--no-score`。

## 适配器协议

1. 命令无占位符时自动追加 `--request PATH`，也可显式写 `--request '{request}'`。从该路径或 `CSB_AGENT_REQUEST` 加载 [csb-agent-request-v1](../../evaluation/agent_plugins/protocol.py)。按 `instructions_file` 读完整指令，`public_input_files` 相对 `workspace`，模型设置在 `options`。
2. 智能体在工作区启动。独立源码目录和 Python 虚拟环境只读；使用专用目录，不要挂载整个仓库。通过 `tools.config_file` 加载 `csb-tools-v1`，按 `env_from` 从环境取值，启动 stdio MCP 并遵守 `disabled_tools`。不要复制或打印临时 MCP 配置。
3. 读取 `OPENAI_BASE_URL`、`OPENAI_API_KEY`、`CSB_MODEL`、`CSB_EFFORT`。密钥只放在环境里，命令会存档。没有自由外网。网关对所有角色共用一份响应预算，按完成的推理请求计数。临近有效时间或进入预留额度时，向 Chat Completions、Responses、Messages 请求加入收尾提示，耗尽后返回 429。缩小 `--max-turns` 时同步调低 `--report-reserve`，后者须小于前者。上游未提供完整 Token 时不会将其按零处理。
4. 等待科学作业结束，按 `submission_schema_file` 写好 `report/report.md` 和 `report/results.json`，成功退出（代码 0）。仅打印答案不算交付。第三方科研会话暂不支持断点恢复。

可选：每行向标准输出打印一个 `csb-agent-event-v1` JSON，包含 `run_id`、`agent_id`、`event_id`、`event`（`message`、`usage` 或 `error`）及对应的 `text`、`model` 或 `usage`，参见[示例](sciagent_adapter.py)。自报用量与网关统计分开处理。

## 批量评估配置（可选）

使用通用 CLI 时，在已有任务列表旁添加以下 YAML 配置。未指定 `model_budget_enforcement` 时采用 `agent_cooperative`；主实验启动脚本使用 `gateway`。由于服务商可能不返回用量，网关不接受总量上限 `max_tokens`。仅在适配器自行执行该上限时使用 `agent_cooperative` 并设置此项。标准请求的 `model_budget` 也会将 `context_window_tokens` 和 `auto_compact_token_limit` 传给适配器。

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
