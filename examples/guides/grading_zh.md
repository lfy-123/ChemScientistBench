# 评分与复算

[ChemScientistBench](../../README_zh.md) · [English](grading.md)

[环境准备](setup_zh.md) · [软件与权重](software_zh.md) · [运行评估](run_zh.md) · **评分与复算** · [项目结构](architecture_zh.md)

[裁判](../../evaluation/scoring/lightweight.py)先读报告。遇到不清楚、相互矛盾或证据不足的结论，再检查结构化结果和相应的原始计算文件，不重新做计算。每项得分为该项满分乘以给分比例，受该题部分分和数值规则约束。作业数量不单独给分。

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

可以在 [`results/`](../../results/) 中查阅已发布的报告。以下命令需要使用你自己评估时保存的完整运行目录。比较不同实验时，请同时报告软件清单、模型及裁判配置。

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
means = []
for judge in ("Qwen4-max", "DeepSeek-v4.1-flash", "GPT-6.1-sol"):
    scores = []
    for r in ("1", "2", "3"):
        v = json.loads((run / "scores" / judge / f"round_{int(r):02}.json").read_text())
        if (v["status"], v["run_id"], v["judge_model"]) != ("scored", meta["run_id"], judge):
            raise SystemExit(f"Check {judge} round {r}")
        scores.append(v["score"])
    means.append(statistics.mean(scores))
    print(judge, scores, means[-1])
print("Panel score:", statistics.mean(means))
PY
```

不要把缺失或失败的评分纳入均值。复现实验时，在评分前为每题、每种模式选定一份报告。详见[独立评分入口](../../evaluation/scoring/README.md)。
