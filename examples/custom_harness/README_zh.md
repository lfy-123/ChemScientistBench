# 接入第三方 Harness

[项目首页](../../README_zh.md) · [English](README.md) · [直接运行 SciAgent 示例](#sciagent)

先完成[环境准备](../guides/setup_zh.md)和[本机软件安装](../guides/software_zh.md)，在仓库根目录执行命令。接入时无需改评估代码。

| 已有智能体 | 需要做什么 |
|---|---|
| 已有非交互式 CLI，支持读题、加载 stdio MCP 配置和写文件 | 将现有参数映射到下面的占位符。 |
| 只有 SDK，或输入、工具和交付格式不同 | 编写适配器，读取标准请求并调用已有的智能体。参考 [SciAgent 适配器](sciagent_adapter.py)。 |

## 映射已有命令

假设你的脚本叫 `main.py`。把示例中的参数名换成它实际接受的名称。原生可执行程序不填 `--external-python`，直接把程序名放在 `--external-command` 后面。

```bash
bash scripts/run_main40.sh --agent external --check-harness \
  --external-root /opt/my-agent --external-python /opt/my-agent/.venv/bin/python \
  --external-command main.py --prompt-file '{instructions}' \
    --model '{model}' --mcp-config '{mcp_config}' --cwd '{workspace}'
```

`--check-harness` 选取一题，在沙箱中检查可执行文件、输入文件和 MCP 连接。结果位于 `workspaces/harness_checks/`。此检查不启动第三方程序，也不验证模型 API。

开始评估时，去掉 `--check-harness`，并按[运行指南](../guides/run_zh.md#配置科研智能体)配置模型和 API。将选题与评分选项放在 `--external-command` **之前**，其余参数直接传给智能体，不经过 shell。

经常使用同一个智能体时，也可在 [run_main40.sh](../../scripts/run_main40.sh) 顶部替换对应的变量和数组，之后只需使用[通用评估命令](../guides/run_zh.md)：

```bash
export RCB_AGENT=external
export RCB_EXTERNAL_ROOT=/opt/my-agent
export RCB_EXTERNAL_PYTHON=/opt/my-agent/.venv/bin/python
RCB_EXTERNAL_COMMAND=(main.py --prompt-file '{instructions}' --model '{model}'
                      --mcp-config '{mcp_config}' --cwd '{workspace}')
```

### 命令占位符

| 占位符 | 值 |
|---|---|
| `{instructions}`、`{prompt}` | 完整任务指令的文件路径、正文。优先用文件，避免系统命令长度限制。 |
| `{workspace}`、`{submission_schema}` | 当前工作区、交付格式文件路径。 |
| `{mcp_config}`、`{request}` | 沙箱内的临时 `mcpServers` JSON、标准请求路径。 |
| `{model}`、`{api_base}`、`{effort}` | 模型 ID、受控网关、推理强度。是否生效取决于客户端和模型。 |
| `{max_turns}`、`{report_reserve}`、`{timeout_seconds}` | 响应总额度、其中预留给收尾的次数、有效科研秒数。 |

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

检查通过时输出 `PASS`，结果保存在 `workspaces/harness_checks/`。

### 运行钯催化任务

[这道题](../../tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md)使用支持流式 Chat Completions 和工具调用的模型服务。请确认上下文能容纳完整题面与工具定义，并替换示例地址和模型 ID。

```bash
export RCB_API_BASE='https://your-provider.example/v1'
export RCB_MODEL='your-model-id'
read -rs -p 'Research API key: ' RCB_API_KEY
export RCB_API_KEY
bash scripts/run_main40.sh --agent external --no-score \
  --mode autonomous_research --paper-id paper_8cd7be72ae518048 \
  --external-python .cache/harness/sciagent-test/bin/python \
  --external-command examples/custom_harness/sciagent_adapter.py
```

此命令使用科研模型额度。要在提交后自动评分，请先[配置裁判](../guides/run_zh.md#配置裁判并运行配对评估)，再去掉 `--no-score`。

## 适配器协议

1. 命令无占位符时自动追加 `--request PATH`，也可显式写 `--request '{request}'`。从该路径或 `RCB_AGENT_REQUEST` 加载 [rcb-agent-request-v1](../../evaluation/agent_plugins/protocol.py)。按 `instructions_file` 读完整指令，`public_input_files` 相对 `workspace`，模型设置在 `options`。
2. 智能体在工作区启动。独立源码目录和 Python 虚拟环境只读；使用专用目录，不要挂载整个仓库。通过 `tools.config_file` 加载 `rcb-tools-v1`，按 `env_from` 从环境取值，启动 stdio MCP 并遵守 `disabled_tools`。不要复制或打印临时 MCP 配置。
3. 读取 `OPENAI_BASE_URL`、`OPENAI_API_KEY`、`RCB_MODEL`、`RCB_EFFORT`。密钥只放在环境里，命令会存档。没有自由外网。网关对所有角色共用一份响应预算，按完成的推理请求计数。临近有效时间或进入预留额度时，向 Chat Completions、Responses、Messages 请求加入收尾提示，耗尽后返回 429。缩小 `--max-turns` 时同步调低 `--report-reserve`，后者须小于前者。上游未提供完整 Token 时不会将其按零处理。
4. 等待科学作业结束，按 `submission_schema_file` 写好 `report/report.md` 和 `report/results.json`，成功退出（代码 0）。仅打印答案不算交付。第三方科研会话暂不支持断点恢复。

可选：每行向标准输出打印一个 `rcb-agent-event-v1` JSON，包含 `run_id`、`agent_id`、`event_id`、`event`（`message`、`usage` 或 `error`）及对应的 `text`、`model` 或 `usage`，参见[示例](sciagent_adapter.py)。自报用量与网关统计分开处理。

## 批量评估配置（可选）

使用通用 CLI 时，在已有任务列表旁添加以下 YAML 配置。未指定 `model_budget_enforcement` 时采用 `agent_cooperative`；主实验启动脚本使用 `gateway`。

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
