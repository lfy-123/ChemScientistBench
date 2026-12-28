# 运行评估

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../run.md)

[环境准备](setup.md) · [软件与权重](software.md) · **运行评估** · [评分与复算](grading.md) · [项目结构](architecture.md)

使用自建智能体请先看[第三方 Harness 接入](../../examples/custom_harness/README_zh.md)。本页的科研会话恢复命令适用于内置客户端。

## 配置科研智能体

两种模式使用[同一个启动脚本](../../scripts/run_main40.sh)。可以编辑脚本顶部的参数，也可以导出同名环境变量。请替换示例模型 ID 和地址，真实密钥仅在终端输入。以下以 Codex 和支持 **Responses** 的服务为例。填写基础地址，不要在末尾加 `/responses`。[其他客户端](software.md#智能体客户端)使用的协议不同。

Codex 默认上下文为 500,000 tokens，自动压缩阈值为 400,000。若模型上下文较短，短测和正式运行均需调整这两个参数。例如 128k 模型可在启动命令中追加 `--context-window-tokens 128000 --auto-compact-token-limit 96000`，压缩阈值须低于窗口上限。

```bash
export RCB_AGENT=codex
export RCB_MODEL='<research-model-id>'
export RCB_API_BASE='https://your-provider.example/v1'
export RCB_API_KEY
read -rsp 'Research API key: ' RCB_API_KEY
```

## 先跑一题

以下命令使用模型额度，最多分配 360 秒有效科研时间、22 次响应（含 8 次收尾响应）、4 核 CPU 和 8 GiB 内存。短时检查不计入论文成绩。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

如果状态为 `budget_exhausted` 且退出码为 1，请检查 `workspace=` 指向的目录和日志。这可能只是预算耗尽。`--resume` 不会追加预算。

### 正式运行 T03（96 小时、2,000 次响应上限）

以 [T03 · 铁催化不对称氢化](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) 为例，使用默认科研预算，暂不评分：

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

批次摘要会列出结果目录。查看 `report/report.md`、`report/results.json` 和 `outputs/execution_jobs/`，分别获取报告、结构化结果和计算文件。

## 配置裁判并运行配对评估

自动评分使用独立的 **Responses** 接口配置。即便两个角色使用同一服务，也请分别配置。指定 `--no-score` 时可省略这三个变量。

```bash
export JUDGE_MODEL_NAME='<judge-model-id>'
export JUDGE_API_BASE='https://your-judge.example/v1'
export JUDGE_API_KEY
read -rsp 'Judge API key: ' JUDGE_API_KEY
```

### 独立评分

设置裁判环境变量，把 `RUN` 替换为已完成的任务目录。以下命令新增一轮评分：

```bash
RUN='workspaces/<harness>_<model>/<task>_<time>'
.cache/envs/general-modern-openmpi5/bin/python -m evaluation.scoring.cli \
  --workspace "$RUN"
```

查看 `$RUN/scores/<裁判>/round_01.json` 中的分项和理由，汇总见 `$RUN/scores/summary.json`。再次执行会新增一轮；加 `--resume` 会恢复该裁判的最近一轮，已成功则复用。

### 启动完整评估

运行两种模式，共 80 次科研任务。每项任务达到 `completed` 状态后自动评分。

```bash
bash scripts/run_main40.sh
```

| 目标 | 追加在 `bash scripts/run_main40.sh` 后面的参数 |
|---|---|
| 只跑自主科研 / 只跑方法引导 | `--mode autonomous_research` / `--mode method_guided` |
| 一篇论文，两种模式 | `--paper-id paper_6d19b537a0030e5a` |
| 只跑一篇自主科研，不评分 | `--mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score` |
| 每个任务独立**研究**三次 | `--repeats 3` |
| 只查看参数 | `--help` |

默认在本机前台串行执行，先自主科研，再方法引导。命令行参数优先于脚本设置。除 `--resume` 外，每次调用都会创建新批次。详见[参数说明](../../scripts/README_zh.md)。

## 结果位置与恢复

```text
workspaces/<harness>_<model>/<task>_<time>/
├── config.json
├── task.md
├── data/  code/  research/
├── report/{report.md,results.json}
├── outputs/execution_jobs/
├── logs/
├── scores/<judge>/round_01.json
├── scores/summary.json
├── results.json
└── .runtime/
```
任务标识由模式和论文 ID 前四位组成，例如 `AR-a389`（自主科研）或 `MG-a389`（方法引导）。时间为 UTC，精确到微秒。`results.json` 汇总用时、模型用量、工具及成绩。预检记录在 `.cache/runtime/checks/`，批次摘要在 `.cache/runtime/batches/`，任务并发由 `--max-concurrent-runs` 控制。

恢复时指定**单次运行目录**，不要填批次目录。科研未结束时先恢复原来的 `RCB_AGENT`、`RCB_MODEL`、`RCB_API_BASE` 和 `RCB_API_KEY`。原配置启用了裁判时还要设置 `JUDGE_API_KEY`。

单独传入 `--resume`：

```bash
bash scripts/run_main40.sh --resume 'workspaces/<harness>_<model>/<task>_<time>'
```

如果只是评分失败，恢复时会复用已完成的科研成果。未出分的任务按缺失处理，不计零分。

**恢复材料。** 原地保留任务目录及 `.runtime/`。评分未完成时还要保留 `.cache/runtime/.judge-materials/` 下的匿名副本。评分成功后框架清理本轮匿名副本。客户端快照可能含有凭据，请只分享核对过的交付物。

<details>
<summary>从一个默认批次分别计算 AR、MG 的均分及配对增益</summary>

批次摘要是启动器结束时的快照。以下示例按批次清单读取各任务最新的 `results.json`，并检查重复、缺分和题目配对。多裁判实验请另行核对[评分轮次](grading.md)。

```bash
python3 - '.cache/runtime/batches/<batch>/results.json' <<'PY'
import json, statistics, sys
from pathlib import Path
batch = json.loads(Path(sys.argv[1]).read_text())
ar, mg = {}, {}
modes = {"autonomous_research": ar, "paper_reproduction": mg}
for entry in batch["runs"]:
    row = json.loads((Path(entry["run"]["workspace"]) / "results.json").read_text())
    task, score = row["task"], row["score"]
    target, paper = modes[task["task_type"]], task["paper_id"]
    if paper in target or score["total"] is None or score["maximum"] != 100:
        raise SystemExit(f"Duplicate or invalid score: {paper}")
    target[paper] = score["total"]
expected = {p.name for p in Path("tasks/autonomous_research").glob("paper_*") if p.is_dir()}
if batch["unstarted_runs"] or len(expected) != 40 or ar.keys() != expected or mg.keys() != expected:
    raise SystemExit("Expected 40 complete pairs")
print("AR", statistics.mean(ar.values()), "MG", statistics.mean(mg.values()))
print("Mean paired gain", statistics.mean(mg[p] - ar[p] for p in ar))
PY
```

</details>

## 评估协议

| 每次运行的默认设置 | 数值 |
|---|---|
| 有效研究时间 | 96 小时，取模型推理与科学计算时间段的并集，重叠部分只计一次 |
| 计算资源 | 48 个逻辑 CPU 核，204,800 MiB 内存，不使用 GPU |
| 模型响应 | 共 2,000 次，含预留给报告的 100 次 |
| 上下文 / 自动压缩 | 客户端支持时为 500,000 / 400,000 tokens |
| 长作业检查 | 单项作业实际计算满 24 小时唤醒智能体。若继续计算，从智能体重新进入等待时再计时。 |
| 等待心跳 | 没有更早更新时为 48 小时 |

24 小时检查不会终止作业，队列等待不计入这段时间。单项作业预算和研究总预算仍有效。一次评分会话可能包含多次请求。详见[启动脚本默认值](../../scripts/run_main40.sh)。
