# 论文结果与研究报告

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../results.md) · [任务设计](tasks.md) · [评分与复算](grading.md)

这里收录了被评估智能体在实验中提交的 960 份研究报告及相应的计算证据。

[**从 Hugging Face 下载**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true)（ZIP，2.72 GB） · [SHA-256 校验文件](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip.sha256?download=true)

[在线阅读 T03 的一份完整报告](../../examples/sample_report/README.md) · 完整压缩包解压后约占 22.5 GB。报告和证据供查阅，不能代替评分所需的[完整工作区](run.md#独立评分)。

| 实验 | 报告数 |
| --- | ---: |
| 自主科研：14 个智能体 × 40 题 | 560 |
| 方法引导：6 个智能体 × 40 题 | 240 |
| Nex-N2.6 自主科研额外重复两轮 | 80 |
| GPT-6-astra 与 GPT-6.1-sol 高推理强度实验 | 80 |
| 合计 | 960 |

排行榜使用前两组。专家对照复用其中 40 份报告，不重复计数。

## 两种模式的成绩

下表列出自主科研（AR）和方法引导（MG）的平均分，每项均覆盖 40 题。空缺表示该智能体未参加方法引导实验。

| 智能体 | AR | MG | MG − AR |
|---|---:|---:|---:|
| Claude Opus-5.5 | **64.67** | – | – |
| GPT-6-astra | 62.29 | – | – |
| GPT-6.1-sol | 60.96 | – | – |
| DeepSeek-v4.1-flash | 51.82 | **63.16** | +11.34 |
| Qwen4-max | 51.70 | – | – |
| Qwen3.8-flash | 50.03 | 53.18 | +3.15 |
| Nex-N2.6 | 45.72 | 56.83 | +11.11 |
| MiniMax-M3 | 43.23 | – | – |
| MiniMax-M3.1-Flash | 40.89 | 50.46 | +9.57 |
| GLM-5.3 | 37.90 | – | – |
| Kimi-K3.1-pro | 34.44 | – | – |
| Gemini-3.8-flash | 30.97 | 39.02 | +8.05 |
| GLM-5.3-flash | 21.81 | 33.86 | **+12.05** |
| DeepSeek-v4-pro | 13.54 | – | – |

> [!IMPORTANT]
> **比较成绩时请注意实验设置。** [公开工具箱](../../chemistry_toolbox/config/public_toolbox_manifest_v2.json)提供 **81 个 Action，覆盖 53 个软件与工具家族**（图 4c）。上述成绩来自论文主实验，当时的工具清单更大，且由三位裁判各独立评分三次。公开版默认由一位裁判评分一次。详见[论文评估与发布版默认设置](grading.md#论文评估与发布版默认设置)。

## 论文图表与分析

[![图 5a：14 个智能体各完成 40 道题。蓝色为平均科学得分，绿色为平均模型响应次数，橙色为平均有效科研小时数。](../../assets/figure-5a.svg)](../../assets/autonomous-research.png)

*图 5a。误差线表示裁判之间的评分差异。点击图表可查看完整图 5。*

[**自主科研**](../../assets/autonomous-research.png) · 14 个智能体各完成 40 道题，共提交 560 份成果。各智能体的平均科学得分为 **13.54–64.67 分**（满分 100 分）。在这 560 次评估中，计算作业成功率平均为 **82.45%**，与科学得分仅呈弱正相关（Spearman ρ = 0.22）。

[**方法引导**](../../assets/method-guidance.png) · 我们优先从自主科研得分相对较低的智能体中选取 6 个，提供研究方案后再做同样的 40 道题。这 6 个智能体的均分从 **40.21** 升至 **49.42**，平均每题净增 **9.21 分**。其中仅 **1.59 分**来自原先未得分的评分项，主要增益来自自主科研时已获得部分分数的评分项。

## 逐题比较

DeepSeek-v4.1-flash 和 Qwen4-max 的自主科研均分分别为 51.82 分和 51.70 分，逐题绝对分差却平均达到 **17.39** 分。在下面两道题中，领先者发生了反转。

| 研究问题 | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · 钌二聚体的稳定性][T28] | 1.33 | **88.56** |
| [T30 · 螺烯的非线性光学响应][T30] | **65.59** | 34.68 |

T28 中，DeepSeek 使用不同方法得到的稳定性排序不一致，未能确定哪种排列更有利。T30 中，Qwen 虽然完成了四个模型的计算，其中三个碳骨架却与题设不符。

### T22

**计算顺利结束，科学问题就解决了吗？** 在 [T22][T22] 中，MiniMax-M3 实际执行了 318 项计算作业，307 项正常完成，科学得分却只有 **29.20/100**。它算出了苯甲酸根捕获前后的能量差，却没有比较竞争路径的活化能垒。这些结果不足以判断哪条路径更快。

## 裁判与专家的一致性

8 个主题各选 1 题，每题选 5 份报告，共 40 份，由专家和 6 位模型裁判分别评分。每题形成 10 对报告，共 80 对。主实验选用的三位裁判（GPT-6.1-sol、DeepSeek-v4.1-flash、Qwen4-max）在专家对照实验中各评一轮，等权均分与专家分数的 Spearman 秩相关系数为 **0.901**。同题两两比较时，**74/80（92.5%）** 的排序与专家一致。这衡量的是相对排序，不能解释为绝对分数一致率。

[T22]: ../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T28]: ../../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T30]: ../../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
