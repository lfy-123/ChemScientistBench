# 评分与复算

[ChemScientistBench](../../README_zh.md) · [English](grading.md)

[环境准备](setup_zh.md) · [软件与权重](software_zh.md) · [运行评估](run_zh.md) · **评分与复算** · [项目结构](architecture_zh.md)

[裁判](../../evaluation/scoring/lightweight.py)先读报告。遇到不清楚、相互矛盾或证据不足的结论，再检查结构化结果和相应的原始计算文件，不重新做计算。每项得分为该项满分乘以给分比例，受该题部分分和数值规则约束。作业数量不单独给分。

## 论文评估与发布版默认设置

| 设置 | 论文主实验 | 发布版 |
|---|---|---|
| 工具清单 | 94 个 Action、80 个家族 | [81 个 Action、53 个家族](../../chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| 整理报告 | 预留 1 小时；超额仅可用于收尾和提交 | [剩余 2 小时时提醒](../../chemistry_toolbox/src/research_time.py)，短任务最多按预算的一半。[原时间与响应上限仍然有效](../../evaluation/execution/network.py)。 |
| 评分 | 3 位裁判，各自独立评分 3 次 | 默认 1 位裁判轻量评分 1 次 |
| 主实验推理强度 | GPT-6-astra、GPT-6.1-sol 和 Claude Opus-5.5 使用 Medium | 适用的科研客户端默认 `medium`，裁判默认 `high` |

**主实验。** 每位裁判独立评分三轮。先计算各自的均分，再对三位裁判的均分取算术平均。每个智能体在每种模式下的成绩为 40 道题的等权均分。

**专家对照（JudgeEval）。** 6 位裁判各对 40 份成果（8 题 × 5 个智能体）评分一次。主实验的三裁判均值与专家在 80 对同题成果中有 74 对排序一致，Spearman 秩相关系数为 0.901。Qwen4-max 单独评分的秩相关系数为 0.925。

仓库提供任务包与评分代码，未包含全部原始提交物和逐轮判词。以下命令使用你保存的科研成果。比较不同实验时，请同时报告软件清单、模型及裁判配置。

## 对同一份报告评分九次

新实验建议科研阶段先加 `--no-score`，避免额外产生一次默认评分。保留任务快照与作业记录。设置 `JUDGE_API_BASE` 和 `JUDGE_API_KEY`，示例假定同一 Responses 接口支持三个模型。替换实际运行目录；若服务商使用其他模型 ID，要同时修改下面两段中的名称。在同一个终端、仓库根目录依次运行。每份报告最多发起 9 个**付费评分会话**。

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
RUN='workspaces/main40/<id>/cli_runs/<batch>/<run>'
PANEL="workspaces/panels/$(basename "$RUN")"
for judge in Qwen4-max DeepSeek-v4.1-flash GPT-6.1-sol; do
  for round in 1 2 3; do
    JUDGE_MODEL_NAME="$judge" "$PY" -m evaluation.scoring.cli \
      --workspace "$RUN" --output-dir "$PANEL/$judge/$round" --resume || break 2
  done
done
```

每个新目录对应一次独立评分。再次执行循环会复用已完成的判词、恢复中断的会话。更改裁判或配置时请使用新的 `PANEL` 路径。不加 `--publish` 会保留原分数。评分结果应保密，存放在 `RUN` 目录之外。

## 计算裁判组均值

```bash
"$PY" - "$PANEL" "$RUN" <<'PY'
import json, statistics, sys
from pathlib import Path
panel, run = map(Path, sys.argv[1:])
meta = json.loads((run / "_meta.json").read_text())
means = []
for judge in ("Qwen4-max", "DeepSeek-v4.1-flash", "GPT-6.1-sol"):
    scores = []
    for r in ("1", "2", "3"):
        v = json.loads((panel / judge / r / "verdict.json").read_text())
        if (v["status"], v["run_id"], v["judge_model"]) != ("scored", meta["run_id"], judge):
            raise SystemExit(f"Check {judge} round {r}")
        scores.append(v["score"])
    means.append(statistics.mean(scores))
    print(judge, scores, means[-1])
print("Panel score:", statistics.mean(means))
PY
```

不要把缺失或失败的评分纳入均值。复现实验时，在评分前为每题、每种模式选定一份报告。详见[独立评分入口](../../evaluation/scoring/README.md)。
