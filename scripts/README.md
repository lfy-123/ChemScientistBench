# ChemScientistBench 主实验

[run_main40.sh](run_main40.sh) 是统一入口，参数集中在该文件中，由 [run_main40.py](run_main40.py) 调用评估框架。默认在当前机器上按顺序执行 [自主科研](../tasks/autonomous_research/) 40 题，再执行 [方法引导](../tasks/method_guided/) 40 题。两种模式使用相同的论文 ID，各自拥有独立的工作区。框架日志中的 `paper_reproduction` 对应方法引导。

在仓库根目录执行 `bash scripts/setup.sh` 安装公开组件。按[本地软件说明](environment/NATIVE.md)准备授权软件后，执行 `bash scripts/setup.sh --full` 安装并严格核验全部组件。所有安装和缓存默认放在 `.cache/`，任务结果单独放在 `workspaces/`。安装依赖统一放在 [scripts/environment](environment/README.md)，三个环境的手动步骤见[项目 README](../README.md#reproducing-the-three-environments)。

## 离线预检

在仓库根目录、已安装框架依赖的 Python 环境中运行：

```bash
bash scripts/run_main40.sh --dry-run
```

不指定 Agent 时使用 mock 做结构校验。预检不启动模型、计算或评分，不验证 API 额度。应看到 `80 tasks` 和 80 条 `preflight_ready`。实际评估前需安装对应的 Agent CLI、运行隔离环境及题目所需的计算软件，并使其在当前环境中可用。

## 提交

直接编辑 [run_main40.sh](run_main40.sh) 顶部的研究端和裁判端参数。模型 ID 和服务地址可以写在脚本中，密钥可以通过环境变量传入。只做科研时加 `--no-score`。程序不再读取 `config.local.env`。批次输出中的 `config.json` 是运行记录，无需手工准备。

也可以在终端设置以下变量，非空环境变量优先于脚本内的值。请使用不含密钥的服务地址；提交代码前请清空脚本中的密钥。

```bash
export RCB_AGENT=codex
export RCB_MODEL='<研究模型 ID>'
export RCB_API_BASE='<研究模型 API 地址>'
export RCB_API_KEY='<研究模型密钥>'
export JUDGE_MODEL_NAME='<裁判模型 ID>'
export JUDGE_API_BASE='<裁判 Responses API 地址>'
export JUDGE_API_KEY='<裁判密钥>'

bash scripts/run_main40.sh
```

研究端可选 `codex`、`claude`、`antigravity`，服务需支持对应客户端使用的协议。默认在每个任务正常交付后进行一次轻量评分。仅运行科研时指定 `--no-score`，无需配置裁判。未指定 `--resume` 时，每次调用都会新建一个批次。

单题测试可加 `--mode autonomous_research --paper-id paper_041f30473f946119`。不加 `--mode` 时同一篇会跑两种模式。

只选一种模式时，任选下面一条命令：

```bash
bash scripts/run_main40.sh --mode autonomous_research
bash scripts/run_main40.sh --mode method_guided
```

## 恢复单个任务

将下方路径替换为原任务目录，单独使用 `--resume`。科研已完成但评分失败时，只需配置原裁判的 `JUDGE_API_KEY`，框架会在原批次中恢复评分，不重跑科研。科研也中断时，还需恢复原科研端环境和密钥。

```bash
bash scripts/run_main40.sh --resume 'workspaces/main40/<编号>/cli_runs/<批次>/<任务目录>'
```

## 默认参数

脚本顶部可选填环境和缓存的绝对路径，留空使用项目默认目录。解释器优先使用 `RCB_PYTHON`，其次是通用框架环境中的 `bin/python`（默认 `.cache/envs/general-modern-openmpi5/bin/python`），找不到时使用 `python3`。任务参数集中在 `params` 数组中，命令行可覆盖这些值，完整列表见 `bash scripts/run_main40.sh --help`。

主实验固定为本机运行。脚本末尾的 OpenCode 和分布式选项仅供通用 CLI 使用，按需取消注释后执行 `source scripts/run_main40.sh` 即可加载环境变量，不会启动任务。分布式清单使用 JSON。

| 参数 | 默认值 | 含义 |
|---|---:|---|
| `--timeout-seconds` | 345600 | 每题 96 小时有效预算，计算和推理重叠的时间不重复计入。新任务提前 2 小时提醒收尾，最多预留总时长的一半 |
| 单项计算、快速操作超时 | 345600 秒 | 仍受整题剩余预算限制；MCP 调用超时 345660 秒 |
| `--job-review-seconds` | 86400 | 每个作业实际运行 24 小时后提醒检查，继续等待后重新计时，不强制终止 |
| `--job-wait-heartbeat-seconds` | 172800 | 新任务等待期间，若没有更早的作业事件、检查或收尾提醒，48 小时后返回一次心跳。恢复旧 Codex 任务时沿用原等待策略 |
| `--job-internal-poll-interval-seconds` | 2 | 工具在等待时内部轮询的间隔，不直接请求模型 |
| 事件稳定窗口、最长聚合 | 60 秒、300 秒 | 合并近期完成的作业结果 |
| `--available-cpu-cores` | 48 | 每题可使用的 CPU 核数 |
| `--available-memory-mb` | 204800 | 每题内存；默认 GPU 数为 0 |
| `--max-turns` | 2000 | 每题最大模型响应次数 |
| `--report-reserve` | 100 | 响应次数预留，须小于 `--max-turns`。设为 0 仅关闭按响应次数收尾，时间提醒仍生效 |
| 上下文、自动压缩 | 500000、400000 tokens | 适用于支持这些设置的客户端 |
| `--effort` | medium | Codex、Claude Code、Antigravity 共用，支持 medium 或 high。新任务的设置优先于 `CLAUDE_CODE_EFFORT_LEVEL`，恢复时沿用保存的档位。 |
| `--max-concurrent-runs` | 1 | 本地并发任务数；增加时须按每题资源预算考虑总容量 |
| `--repeats` | 1 | 每种模式每题运行次数，每次独立建档 |
| `--judge-effort` | high | 单轮轻评的裁判推理强度，独立于科研端 `--effort` |

批次输出位于 `workspaces/main40/<UTC时间_随机编号>/`。其中 `config.json` 记录任务清单和配置；`cli_runs/<批次>/results.json`、`eval_report.md` 记录结果与进度。预检也有独立的批次目录。
