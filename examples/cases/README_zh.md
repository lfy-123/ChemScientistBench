# 三道研究题，五份智能体报告

[返回首页](../../README_zh.md) · [English](README.md) · [T03](#t03) · [T08](#t08) · [T22](#t22)

这五份报告都来自**自主科研模式**，计算方法由智能体自己选择。读每个案例前，可以先打开原始题面，想一想：你会用什么证据检验自己的判断？

<a id="t03"></a>

## T03 · 对映体比例为 86:14，能确定主要产物的构型吗？

铁催化剂将酰基硅烷氢化为手性醇，产率为 87%。对映体比例告诉我们反应的**选择性有多强**，却没有告诉我们**哪种构型占优**。[阅读题面](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)。

**Claude Opus-5.5 的做法。** 智能体追踪两条氢转移路径各自生成的产物，按 Si > O > 苯基碳 > H 的优先顺序判定新手性中心的绝对构型，再比较通向 *R* 与 *S* 的过渡态。

| 报告中的证据 | 能说明什么 |
| :--- | :--- |
| 在 353.15 K 下，实验比例对应的能垒差约为 1.27 kcal/mol。 | 可以估算两条路径的能垒相差多少，但无法判断哪条更低。 |
| 比较两条路径各自最低的过渡态，得到 ΔG‡(*R*) − ΔG‡(*S*) = +1.33 kcal/mol。 | 通向 *S* 的路径能垒更低，因此智能体预测 **S** 为主要产物。 |
| 对 17 个不同的过渡态进行玻尔兹曼加权后，差值为 +0.94 kcal/mol。 | 仍预测 *S* 占优，比例约为 79:21，与实验的 86:14 有差距。 |
| 在通向 *R* 的路径中，三甲基硅基更靠近配体的一条侧臂。 | 报告将这条路径较高的能量与更大的底物形变和更弱的相互作用联系起来。 |

**得分：87.67/100。** 主要产物构型一项得到 18.56/20，周转控制部分得到 16.94/25。报告还讨论了另一层不确定性：如果醇或水参与氢气活化，限制催化周转的步骤可能随之改变。

[阅读报告原文](../sample_report/report.md#answers-in-brief) · [查看报告中的局限性](../sample_report/report.md#limitations) · [对照评分标准](../../docs/zh/tasks.md#t03-如何评分)

<a id="t08"></a>

## T08 · 三个智能体提出了相同的假设，证据有什么不同？

反应 4 小时后，催化剂 A 的产率为 **76%**，B 为 **39%**。三个智能体都提出，A 的两个碘位点可能协同结合氯离子。它们分别验证到了哪一步？[阅读题面](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) · [查看实验观测](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/data/observations.json)。

| 智能体 | 如何检验假设 | A/B 对比（30 分） | 全题（100 分） |
| :--- | :--- | ---: | ---: |
| DeepSeek-v4-pro | 根据游离催化剂中两个碘原子间的距离推测结合方式，未直接模拟氯离子配合物。 | 7.41 | 28.78 |
| GPT-6.1-sol | 优化两种氯离子配合物。A 有两个碘与氯离子形成短接触，B 只有一个。A 的结合自由能比 B 低 4.89 kcal/mol。 | **30.00** | 82.25 |
| Claude Opus-5.5 | 进一步引入底物，计算三元离子对形成的自由能变化，A 和 B 分别为 −7.99 和 −4.54 kcal/mol。 | 29.76 | **96.58** |

**为什么单项和整题的排名不同？** GPT-6.1-sol 在 A/B 对比中拿到了满分。其余部分还涉及另外三种催化剂和无催化剂对照。Claude Opus-5.5 还考察了催化剂构象之间转换的难易程度。仅凭某个构象的结合自由能，无法判断这种构象在溶液中出现的比例。

[对照三种解法](../../docs/zh/tasks.md#t08--一个假设三种证据) · [查看评分项](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/evaluation/scoring_rules.json)

<a id="t22"></a>

## T22 · 307 个计算作业正常完成，为什么只得了 29.20 分？

[七种结构相近的烷氧胺](../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md)在苯甲酸根取代反应和电化学测量中表现不同。同一组分子特征能否同时解释这两类观测？

**MiniMax-M3 做了哪些计算？** 智能体比较了七种底物的键解离能、自由基离子的性质和苯甲酸根捕获反应的能量变化，也考虑了夺氢等竞争反应。318 个计算作业中，**307 个**正常结束。

| 物理量 | 能回答的问题 |
| :--- | :--- |
| 反应能 | 反应物与产物之间的能量相差多少？ |
| 活化能垒 | 沿某条反应路径需要跨越多高的能垒？ |

**缺少什么证据？** 智能体计算了前者，却没有比较竞争路径的能垒。即使产物在能量上更有利，反应也可能更慢。仅凭反应能无法判断苯甲酸根捕获能否快过竞争反应，因而仍难解释各底物的产率差异。

**得分：29.20/100。** 羰基官能团对比得到 10.41/35，侧链效应得到 9.97/35，一级和二级取代位点的酮类底物对比得到 8.83/30。总分按各项未四舍五入的原始得分计算。

[查看任务输入](../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/data/system.json) · [查看 560 份报告中作业成功率与得分的关系](../../docs/zh/results.md#论文图表与分析)

---

### 如何核对分数

单独下载[补充数据 1（Excel，1.08 MB）](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true)，按题号、智能体和 `Autonomous research` 筛选。在 **S4 Autonomous Research** 查看总分，在 **S5 Resource Use** 查看作业数，在 **Criterion Scores (Three Judges)** 查看逐项评分。T08 表中的 A/B 对比分数为两个 `axial_activity_contrast` 评分项之和。

如需核对原文，解压[报告与计算证据压缩包](../../README_zh.md#reports)，在 `results/reading_index.csv` 中按 `task` 和 `model` 筛选，从 `results/` 目录打开 `read` 列对应的文件。例如，查找 T08 中 `gpt-6.1-sol` 的报告时，选择 `condition = autonomous_research_medium`，在报告中搜索 `4.889` 即可定位结合自由能差。

[自己试跑 T03](../../README_zh.md#快速开始)
