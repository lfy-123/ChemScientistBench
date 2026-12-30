# 论文结果与研究报告

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../results.md) · [任务设计](tasks.md) · [评分方法](grading.md)

压缩包收录了被评估智能体提交的 **960 份研究报告及计算证据**。其中 560 份自主科研报告和 240 份方法引导报告计入排行榜，另有 160 份补充报告。

[**从 Hugging Face 下载**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true)（ZIP，2.72 GB）

[在线阅读 T03 报告](../../examples/sample_report/report.md) · [报告导读](../../examples/sample_report/README.md)

解压后约占 22.5 GB。如需[为报告评分](run.md#独立评分)，请使用完整运行目录。

<a id="scores"></a>

## 如何查分

[补充数据 1（Excel）](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true) 可以单独下载。例如，要核对 T22 的 29.20 分，在以下工作表中筛选 `Task ID = T22` 和 `Agent = MiniMax-M3`，研究模式选 `Autonomous research`。

| 工作表 | 可以查到什么 |
| --- | --- |
| S4 Autonomous Research / S7 Method-Guided Research | 两种模式下每份报告的科学得分 |
| S5 Resource Use | 计算作业总数、正常结束的作业数及其他资源用量 |
| Criterion Scores (Three Judges) | 每项满分、各裁判评分和汇总分 |
| JudgeEval / Expert Scores by Item | 裁判评估结果和专家逐项评分 |

[对照三个科研案例阅读评分表](../../examples/cases/README_zh.md)

## 两种模式的成绩

下表列出自主科研（AR）和方法引导（MG）的平均分，每项均覆盖 40 题。空缺表示该智能体未参加方法引导实验。

| 智能体 | AR | MG | MG − AR | AR 平均标准差 | MG 平均标准差 |
|---|---:|---:|---:|---:|---:|
| Claude Opus-5.5 | **64.67** | – | – | 8.68 | – |
| GPT-6-astra | 62.29 | – | – | 3.93 | – |
| GPT-6.1-sol | 60.96 | – | – | 5.24 | – |
| DeepSeek-v4.1-flash | 51.82 | **63.16** | +11.34 | 10.76 | 9.82 |
| Qwen4-max | 51.70 | – | – | 11.05 | – |
| Qwen3.8-flash | 50.03 | 53.18 | +3.15 | 12.12 | 11.75 |
| Nex-N2.6 | 45.72 | 56.83 | +11.11 | 11.11 | 11.50 |
| MiniMax-M3 | 43.23 | – | – | 9.60 | – |
| MiniMax-M3.1-Flash | 40.89 | 50.46 | +9.57 | 9.35 | 11.57 |
| GLM-5.3 | 37.90 | – | – | 12.33 | – |
| Kimi-K3.1-pro | 34.44 | – | – | 8.38 | – |
| Gemini-3.8-flash | 30.97 | 39.02 | +8.05 | 9.93 | 11.14 |
| GLM-5.3-flash | 21.81 | 33.86 | **+12.05** | 11.08 | 11.68 |
| DeepSeek-v4-pro | 13.54 | – | – | 5.21 | – |

**平均标准差反映裁判对同一份报告的评分分歧。** 每位裁判独立评分三次，先取各自的均分。每题计算这三个均分的样本标准差（分母为 2），再对 40 题的标准差取算术平均。全程保留原始精度，表中显示两位小数。它不衡量不同题目之间的难度差异，也不是均分的置信区间。

[下载全部 24 组结果（CSV）](../mean_judge_sd.csv) · [从原始评分复算](../../scripts/mean_judge_sd.py)。重复实验和高推理强度实验单独统计。

```bash
uv run scripts/mean_judge_sd.py ChemScientistBench_Supplementary_Data_1.xlsx
```

## 论文图表与分析

[![图 5a：14 个智能体各完成 40 道题。蓝色为平均科学得分，绿色为平均模型响应次数，橙色为平均有效科研小时数。](../../assets/figure-5a.svg)](../../assets/autonomous-research.png)

*图 5a。误差线表示科学得分均值 ± 裁判间平均标准差。点击图表可查看完整图 5。*

[**自主科研**](../../assets/autonomous-research.png) · 14 个智能体的平均科学得分为 **13.54–64.67 分**（满分 100 分）。按 560 份自主科研报告分别统计，计算作业成功率平均为 **82.45%**，与科学得分仅呈弱正相关（Spearman ρ = 0.22）。

[**方法引导**](../../assets/method-guidance.png) · 参加两种评估的 6 个智能体主要来自自主科研得分较低的一组。获得研究方案后，它们的均分从 **40.21** 升至 **49.42**，平均每题净增 **9.21 分**。其中仅 **1.59 分**来自原先未得分的评分项，主要增益来自自主科研时已获得部分分数的评分项。

## 逐题比较

DeepSeek-v4.1-flash 和 Qwen4-max 的自主科研均分分别为 51.82 分和 51.70 分，逐题绝对分差却平均达到 **17.39** 分。在下面两道题中，领先者发生了反转。

| 研究问题 | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · 钌二聚体的稳定性][T28] | 1.33 | **88.56** |
| [T30 · 螺烯的非线性光学响应][T30] | **65.59** | 34.68 |

T28 中，DeepSeek 使用不同方法得到的稳定性排序不一致，未能确定哪种排列更有利。T30 中，Qwen 虽然完成了四个模型的计算，其中三个碳骨架却与题设不符。

## 计算顺利结束，科学问题就解决了吗？

在 [T22][T22] 中，MiniMax-M3 实际执行了 318 项计算作业，307 项正常完成，科学得分却只有 **29.20/100**。它算出了苯甲酸根捕获前后的能量差，却没有比较竞争路径的活化能垒。这些结果不足以判断哪条路径更快。

## 裁判与专家的一致性

在 40 份研究报告上，裁判组评分与专家评分的 Spearman 秩相关系数为 **0.901**。同题报告两两比较时，80 对中有 **74 对（92.5%）** 的相对排序与专家一致。

[T22]: ../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T28]: ../../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T30]: ../../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
