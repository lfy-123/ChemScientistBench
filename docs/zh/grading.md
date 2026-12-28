# 评分与复算

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../grading.md)

[环境准备](setup.md) · [软件与权重](software.md) · [运行评估](run.md) · **评分与复算** · [项目结构](architecture.md)

## 从研究到评分

每次研究都在独立工作区内进行，默认预算为 **48 个 CPU 逻辑核、200 GiB 内存、96 小时有效科研时间和 2,000 次模型响应**。推理与计算重叠的时间只计一次。

1. **设计研究。** 智能体只能读取任务包中 `agent_input/` 下的公开输入，不能联网检索论文。它需要决定比较哪些结构、电子态或反应路径。
2. **获取证据。** [MCP 工具箱](../../chemistry_toolbox/mcp/TOOL_CATALOG.md)提供 81 项预定义操作，覆盖 53 个软件与工具家族。智能体可以根据中间结果调整计算方案。
3. **提交成果。** 智能体提交研究报告 `report/report.md` 和结构化结果 `report/results.json`，并标明各项结论所依据的原始计算文件。
4. **逐项评分。** [裁判](../../evaluation/scoring/lightweight.py)先读匿名报告，遇到证据不清、缺失或矛盾的结论，再核查结构化结果与原始计算文件，不重新运行计算。

40 道题共有 **280 个评分项**。每题有 3–13 项，权重合计 100 分。每项得分为该项满分乘以给分比例，部分分由题目规则决定。主实验两种模式各自的 280 项均为 `semantic`，由裁判按证据判断。仅显式标记为 `numeric` 的规则才会触发程序的数值容差检查。作业数量本身不计分。参见[评分示例](tasks.md#t03-如何评分)。

## 论文评估与发布版默认设置

图 4c 展示的是公开工具箱。论文成绩对应下表的主实验配置。每次评估的计算作业成功率为正常结束的作业数除以实际执行的作业数。对 560 次自主科研评估的成功率等权平均，得到 82.45%。在这 560 次评估中，计算作业成功率与科学得分的 Spearman 相关系数为 0.224，正文保留两位小数为 0.22。

| 设置 | 论文主实验 | 发布版 |
|---|---|---|
| 工具清单 | 94 个 Action，覆盖 80 个软件与工具家族 | [81 个 Action，覆盖 53 个软件与工具家族](../../chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| 整理报告 | 预留 1 小时；超额仅可用于收尾和提交 | [剩余 2 小时时提醒](../../chemistry_toolbox/src/research_time.py)，短任务最多按预算的一半。[原时间与响应上限仍然有效](../../evaluation/execution/network.py)。 |
| 评分 | 3 位裁判，各自独立评分 3 次 | 默认 1 位裁判轻量评分 1 次 |
| 主实验推理强度 | GPT-6-astra、GPT-6.1-sol 和 Claude Opus-5.5 使用 Medium | 适用的科研客户端默认 `medium`，裁判默认 `high` |

**主实验。** 每位裁判独立评分三轮。先计算各自的均分，再对三位裁判的均分取算术平均。每个智能体在每种模式下的成绩为 40 道题的等权均分。

**专家对照（JudgeEval）。** 6 位裁判各对 40 份成果（8 题 × 5 个智能体）评分一次。主实验的三裁判均值与专家在 80 对同题成果中有 74 对排序一致，Spearman 秩相关系数为 0.901。Qwen4-max 单独评分的秩相关系数为 0.925。

可在[论文结果页](results.md)下载研究报告及计算证据。以下命令需要使用你自己评估时保存的完整运行目录。比较不同实验时，请同时报告软件清单、模型及裁判配置。

## 对同一份报告评分九次

新实验建议科研阶段先加 `--no-score`，避免额外产生一次默认评分。保留任务快照与作业记录。设置 `JUDGE_API_BASE` 和 `JUDGE_API_KEY`，示例假定同一 Responses 接口支持三个模型。替换实际运行目录；若服务商使用其他模型 ID，要同时修改下面两段中的名称。在同一个终端、仓库根目录依次运行。每份报告最多发起 9 个**付费评分会话**。

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
RUN='workspaces/<harness>_<model>/<task>_<time>'
for judge in Qwen4-max DeepSeek-v4.1-flash GPT-6.1-sol; do
  for round in 1 2 3; do
    JUDGE_MODEL_NAME="$judge" "$PY" -m evaluation.scoring.cli \
      --workspace "$RUN" || break 2
  done
done
```

每次调用都会新增一轮。中断后先用相同裁判执行 `--workspace "$RUN" --resume`，再补剩余轮次。不要直接重复整个循环。`scores/summary.json` 按裁判分别计算成功轮次均分，再将各裁判均分等权平均。

## 计算裁判组均值

```bash
"$PY" - "$RUN" <<'PY'
import json, statistics, sys
from pathlib import Path
run = Path(sys.argv[1])
meta = json.loads((run / "_meta.json").read_text())
summary = json.loads((run / "scores" / "summary.json").read_text())
if summary["run_id"] != meta["run_id"]:
    raise SystemExit("Check run ID")
judges = ("Qwen4-max", "DeepSeek-v4.1-flash", "GPT-6.1-sol")
if len(set(judges)) != 3:
    raise SystemExit("Expected three distinct judge IDs")
means = []
for judge in judges:
    rounds = summary["judges"].get(judge, {})
    if set(rounds) != {"1", "2", "3"}:
        raise SystemExit(f"Check {judge}: expected rounds 1, 2, 3")
    scores = [rounds[r] for r in ("1", "2", "3")]
    means.append(statistics.mean(scores))
    print(judge, scores, means[-1])
print("Panel score:", statistics.mean(means))
PY
```

不要把缺失或失败的评分纳入均值。复现实验时，在评分前为每题、每种模式选定一份报告。详见[独立评分入口](../../evaluation/scoring/README_zh.md)。
