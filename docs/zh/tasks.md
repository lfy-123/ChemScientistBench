# 任务设计与评分示例

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../tasks.md) · [评估流程](grading.md) · [论文结果](results.md)

## 任务索引

40 道题来自 **18 种期刊**，覆盖 **8 类研究主题**。点击题号即可阅读自主科研模式的原始题面，无需安装环境。

按论文题号运行任务时，可在 [T01–T40 题号对照表](../../tasks/TASK_IDS.md)中查找对应的 `--paper-id` 参数值，也可直接查看每道题的两种题面和参考研究方案。

| 主题与代表问题 | 自主科研题面 |
| :--- | :--- |
| **立体选择性与构型保持**<br>[哪种对映体更容易生成？][T03] | [T01][T01] [T02][T02] [T03][T03] [T04][T04] [T05][T05] [T06][T06] |
| **催化活化与成键**<br>[卤键催化剂的活性为何不同？][T08] | [T07][T07] [T08][T08] [T09][T09] [T10][T10] [T11][T11] [T12][T12] [T13][T13] |
| **竞争路径与骨架重排**<br>[哪条热重排路径更快？][T18] | [T14][T14] [T15][T15] [T16][T16] [T17][T17] [T18][T18] |
| **自由基、光诱导与氧化还原**<br>[铁过氧配合物如何引发氧化？][T21] | [T19][T19] [T20][T20] [T21][T21] [T22][T22] [T23][T23] [T24][T24] |
| **基态电子结构与成键**<br>[Ir···Ir 短接触从何而来？][T26] | [T25][T25] [T26][T26] [T27][T27] |
| **结构与性质关系**<br>[螺烯结构如何影响光学响应？][T30] | [T28][T28] [T29][T29] [T30][T30] [T31][T31] |
| **激发态与能量或电荷转移**<br>[钯笼中哪些电荷分离态在能量上可行？][T35] | [T32][T32] [T33][T33] [T34][T34] [T35][T35] [T36][T36] |
| **环境与刺激响应光谱**<br>[什么分子变化能同时解释吸收光谱与核磁共振信号？][T40] | [T37][T37] [T38][T38] [T39][T39] [T40][T40] |

## 从文献到评估任务

从 12,514 篇文献中筛选出 87 道候选题，最终选出 40 道题，每道题均有自主科研和方法引导两种版本。

[![图 2：文献筛选、计算验证、人工审查及 T03 的两种题面。](../../assets/task-design.png)](../../assets/task-design.png)

验证智能体依据原文的方法和结果，在评估环境中复核关键计算。我们保留复核结果支持的结论，再由化学专业博士生对照原文审查输入文件和评分标准。最终综合研究方向、难度和计算成本选出 40 题。

[任务构建管线](../../data_pipeline/README_zh.md)实现了九个阶段中的前七个阶段，最后两步为计算验证和人工审查。[其余 47 对候选任务](../../tasks/unchosen_tasks/README.md)不计入主实验。

## T03 · 对映体比例为 86:14，主要产物是 R 还是 S？

在铁催化剂 `C_A` 作用下，酰基硅烷氢化生成手性醇。[实验数据][observations]给出的产率为 **87%**，对映体比例为 **86:14**，但未标明主要产物的绝对构型。智能体能否预测这一构型，并解释选择性的来源？

| 模式与已知信息 | 智能体如何开展研究 |
| :--- | :--- |
| [**自主科研（AR）**][T03] · 分子身份、反应条件和实验观测 | 自行提出催化循环，识别竞争路径，选择计算方法。 |
| [**方法引导（MG）**][guided] · 在相同输入上增加[候选路线与计算方法][route] | 参考给定方案，检验各步骤能否衔接，并比较竞争路径。 |

两种模式都要求智能体判断哪一步限制催化周转，将竞争路径与具体产物结构对应起来，并解释哪种对映体更容易生成。智能体看不到来源论文、参考结论和评分标准。

### T03 如何评分

| 科学判断 | 需要提供的证据 | 分值 |
| :--- | :--- | ---: |
| 催化循环 | 证明羰基受氢、产物释放与催化剂再生，并说明前催化剂活化和氢气参与如何衔接到循环。 | 10 + 10 + 10 = **30** |
| 周转控制 | 在一致的能量参照下比较氢气活化与氢转移的能垒，再考虑前催化剂活化的影响。 | 10 + 15 = **25** |
| 主要产物构型 | 将竞争路径映射到具体产物结构，按 CIP 规则判定绝对构型。 | **20** |
| 选择性的来源 | 指出竞争结构的具体差异，解释这些差异如何导致两条路径的能量差。 | 10 + 15 = **25** |

只答对构型，仍然无法说明反应机理或解释选择性。具体交付要求见[报告提交指南][submission]。

[查看八项原始评分规则](../../tasks/autonomous_research/paper_6d19b537a0030e5a/evaluation/scoring_rules.json) · [在线阅读一份提交报告](../../examples/sample_report/report.md)

## T08 · 一个假设，三种证据

在 [T08 卤键催化任务][T08] 中，三个智能体都提出：催化剂 A 可能通过两个碘位点协同结合氯离子，从而比 B 更活跃。它们能够支持这一解释的证据却不同。

| 智能体 | 实际检验了什么 |
|---|---|
| DeepSeek-v4-pro | 从游离催化剂的碘间距推测结合方式，没有直接计算氯离子配合物。 |
| GPT-6.1-sol | 优化配合物并比较结合自由能。A 有两个短接触，B 只有一个；A 的结合自由能低 4.89 kcal/mol。 |
| Claude Opus-5.5 | 在比较氯离子结合自由能后，进一步用三元离子对模型检验初始活化的热力学驱动力。 |

这道题的关键在于区分三个问题：几何结构是否允许协同结合、这种结合是否更有利、它能解释反应中的哪一步。静态结合能本身无法说明产率如何随时间变化。

[T01]: ../../tasks/autonomous_research/paper_080931b1681a8b09/agent_input/task.md
[T02]: ../../tasks/autonomous_research/paper_32dea3515c2c7240/agent_input/task.md
[T03]: ../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md
[T04]: ../../tasks/autonomous_research/paper_7516a3cbacb70032/agent_input/task.md
[T05]: ../../tasks/autonomous_research/paper_7a1d5d7c60a0ae04/agent_input/task.md
[T06]: ../../tasks/autonomous_research/paper_d142c9737f95225b/agent_input/task.md
[T07]: ../../tasks/autonomous_research/paper_1bcf80caf9e64d55/agent_input/task.md
[T08]: ../../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md
[T09]: ../../tasks/autonomous_research/paper_3c3d73b8715d5fcd/agent_input/task.md
[T10]: ../../tasks/autonomous_research/paper_5d9fa6b2dd23daf1/agent_input/task.md
[T11]: ../../tasks/autonomous_research/paper_cfff299c39d69520/agent_input/task.md
[T12]: ../../tasks/autonomous_research/paper_67920ad93b88072a/agent_input/task.md
[T13]: ../../tasks/autonomous_research/paper_e2d9397dff2a3f0f/agent_input/task.md
[T14]: ../../tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md
[T15]: ../../tasks/autonomous_research/paper_9f24eac60feca79d/agent_input/task.md
[T16]: ../../tasks/autonomous_research/paper_cf8ce1fc0fbcd300/agent_input/task.md
[T17]: ../../tasks/autonomous_research/paper_fb75113b35e12c7c/agent_input/task.md
[T18]: ../../tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md
[T19]: ../../tasks/autonomous_research/paper_3e27c1888e57a947/agent_input/task.md
[T20]: ../../tasks/autonomous_research/paper_47948e26afff46f6/agent_input/task.md
[T21]: ../../tasks/autonomous_research/paper_7cfd59d5c7061c6b/agent_input/task.md
[T22]: ../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T23]: ../../tasks/autonomous_research/paper_f62b895afc2db020/agent_input/task.md
[T24]: ../../tasks/autonomous_research/paper_9455a82229de2427/agent_input/task.md
[T25]: ../../tasks/autonomous_research/paper_72822e4ddb5d9b11/agent_input/task.md
[T26]: ../../tasks/autonomous_research/paper_e31cc7bc7b21b610/agent_input/task.md
[T27]: ../../tasks/autonomous_research/paper_c7217910ecbee1d9/agent_input/task.md
[T28]: ../../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T29]: ../../tasks/autonomous_research/paper_a21b91f97ce3c68f/agent_input/task.md
[T30]: ../../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
[T31]: ../../tasks/autonomous_research/paper_77c20672a308a94c/agent_input/task.md
[T32]: ../../tasks/autonomous_research/paper_b5c446c7067dd511/agent_input/task.md
[T33]: ../../tasks/autonomous_research/paper_e0791c047a731974/agent_input/task.md
[T34]: ../../tasks/autonomous_research/paper_e1ec3e94699c891e/agent_input/task.md
[T35]: ../../tasks/autonomous_research/paper_bff6dd228ae4925b/agent_input/task.md
[T36]: ../../tasks/autonomous_research/paper_041f30473f946119/agent_input/task.md
[T37]: ../../tasks/autonomous_research/paper_8695a98ddf8b3077/agent_input/task.md
[T38]: ../../tasks/autonomous_research/paper_61dc3f2ceb896217/agent_input/task.md
[T39]: ../../tasks/autonomous_research/paper_cb57c5aafab0e266/agent_input/task.md
[T40]: ../../tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md
[guided]: ../../tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md
[route]: ../../tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md
[observations]: ../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json
[submission]: ../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/submission_guide.md
