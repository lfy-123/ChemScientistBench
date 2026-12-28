# 评估启动脚本

[English](README.md) · [快速开始](../docs/zh/quickstart.md) · [安装环境](../docs/zh/setup.md) · [选择软件](../docs/zh/software.md)

在仓库根目录用 Bash 运行 [run_main40.sh](run_main40.sh)。脚本的 `params` 数组设置默认参数，命令行参数可覆盖这些值。[run_main40.py](run_main40.py) 检查任务配对并在本机启动评估。未指定题号和模式时，正式运行会启动 **80 次任务**。[附加任务](../tasks/README_zh.md#附加任务)请使用通用命令行工具。

## 选择任务

[配置科研智能体](../docs/zh/run.md#配置科研智能体)后，先单独运行 T03 的自主科研版，暂不评分：

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

| 追加在 `bash scripts/run_main40.sh` 后的参数 | 运行次数（不重复） |
| --- | ---: |
| `--dry-run` | 0（仅预检） |
| `--paper-id paper_6d19b537a0030e5a --mode autonomous_research` | 1 |
| `--paper-id paper_6d19b537a0030e5a` | 2 |
| `--mode autonomous_research` 或 `--mode method_guided` | 40 |
| 不加筛选参数 | 80 |

正式运行前请[配置裁判](../docs/zh/run.md#配置裁判并运行配对评估)，使用 `--no-score` 时可跳过。默认先运行自主科研，再运行方法引导（日志中为 `paper_reproduction`）。除[恢复内置客户端任务](../docs/zh/run.md#结果位置与恢复)外，每次调用都会创建新批次。

## 默认参数

| 参数 | 默认值 | 含义 |
| --- | ---: | --- |
| `--timeout-seconds` | 345600 | 每题 96 小时有效时间，计算与推理重叠的时间只计一次 |
| `--available-cpu-cores` | 48 | 每次运行的逻辑核数 |
| `--available-memory-mb` | 204800 | 每次运行 200 GiB，默认不分配 GPU |
| `--max-turns` | 2000 | 模型响应次数上限 |
| `--report-reserve` | 100 | 为报告预留的响应次数，须小于 `--max-turns` |
| `--effort` / `--judge-effort` | medium / high | 科研智能体与裁判的推理强度 |
| `--max-concurrent-runs` | 1 | 本机并发任务数，增加时需考虑每项任务的资源用量 |
| `--repeats` | 1 | 每题每种模式独立运行的次数，不影响评分轮数 |
| `--job-review-seconds` | 86400 | 作业运行满 24 小时时唤醒智能体检查，不终止作业 |
| `--job-wait-heartbeat-seconds` | 172800 | 等待时如无其他事件，48 小时后返回一次心跳 |

运行 `bash scripts/run_main40.sh --help` 查看全部参数。启动器优先使用 `RCB_PYTHON`，其次使用通用环境的 Python，最后尝试 `python3`。脚本末尾的 OpenCode 和分布式设置仅适用于通用命令行工具。

接入[第三方客户端](../examples/custom_harness/README_zh.md)时，所有评测参数都要放在 `--external-command` **之前**。第三方科研会话不支持恢复。内置客户端请参阅[结果位置与恢复](../docs/zh/run.md#结果位置与恢复)。
