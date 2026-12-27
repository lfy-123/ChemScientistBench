<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<h3 align="center">AI 智能体能像计算化学家一样开展研究吗？</h3>

<p align="center">
  <a href="#评估任务"><img alt="40 道研究题" src="https://img.shields.io/badge/Questions-40-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#任务索引"><img alt="8 类研究主题" src="https://img.shields.io/badge/Themes-8-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#评估方法"><img alt="280 个评分项" src="https://img.shields.io/badge/Criteria-280-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#论文结果"><img alt="14 个智能体" src="https://img.shields.io/badge/Agents-14-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp; | &nbsp;
  <a href="#评估任务">读一道题</a> ·
  <a href="tasks/TASK_IDS.md">题号对照</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#论文结果">实验结果</a> ·
  <a href="#评估方法">评分方法</a> ·
  <a href="examples/custom_harness/README_zh.md">接入自己的智能体</a>
</p>

**ChemScientistBench** 用 40 个源自文献的计算化学问题，考察智能体能否设计研究、完成计算并用证据支持结论。每题设置两种模式：**自主设计研究路线**，或**参考原论文的研究方案**。两种模式的科学问题、计算预算和评分标准相同。

[![同一座山峰，两种登山方式：自主科研由智能体选择路线，方法引导则提供一张路线图。](assets/figure-1c.png)](assets/figure-1c.png)

> [!NOTE]
> **计算顺利结束，科学问题就解决了吗？** 在 [T22][T22] 中，MiniMax-M3 实际执行了 318 项计算作业，307 项正常完成，科学得分却只有 **29.20/100**。它算出了苯甲酸根捕获前后的能量差，却没有比较竞争路径的活化能垒。这些结果不足以判断哪条路径更快。

## 评估任务

### T03 · 对映体比例为 86:14，主要产物是 R 还是 S？

在铁催化剂 `C_A` 作用下，酰基硅烷氢化生成手性醇。[实验数据][observations]给出的产率为 **87%**，对映体比例为 **86:14**，但未标明主要产物的绝对构型。智能体能否预测这一构型，并解释选择性的来源？

| 模式与已知信息 | 智能体如何开展研究 |
| :--- | :--- |
| [**自主科研（AR）**][T03] · 分子身份、反应条件和实验观测 | 自行提出催化循环，识别竞争路径，选择计算方法。 |
| [**方法引导（MG）**][guided] · 在相同输入上增加[候选路线与计算方法][route] | 参考给定方案，检验各步骤能否衔接，并比较竞争路径。 |

两种模式都要求智能体判断哪一步限制催化周转，将竞争路径与具体产物结构对应起来，并解释哪种对映体更容易生成。智能体看不到来源论文、参考结论和评分标准。

<details>
<summary><b>T03 评分示例</b> · 8 个评分项按 4 项科学判断归组，共 100 分</summary>

| 科学判断 | 需要提供的证据 | 分值 |
| :--- | :--- | ---: |
| 催化循环 | 将氢气活化、羰基还原、产物释放和催化剂再生连成自洽的反应路径。 | 10 + 10 + 10 = **30** |
| 周转控制 | 在一致的能量参照下比较氢气活化与氢转移的能垒，再考虑前催化剂活化的影响。 | 10 + 15 = **25** |
| 主要产物构型 | 将竞争路径映射到具体产物结构，按 CIP 规则判定绝对构型。 | **20** |
| 选择性的来源 | 指出竞争结构的具体差异，解释这些差异如何导致两条路径的能量差。 | 10 + 15 = **25** |

只答对构型，仍然无法说明反应机理或解释选择性。具体交付要求见[报告提交指南][submission]。

</details>

### 任务索引

40 道题来自 **18 种期刊**，覆盖 **8 类研究主题**。点击题号即可阅读自主科研模式的原始题面，无需安装环境。

按论文题号运行任务时，可在 [T01–T40 题号对照表](tasks/TASK_IDS.md)中查找对应的 `--paper-id` 参数值，也可直接查看每道题的两种题面和参考研究方案。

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

<details>
<summary><b>任务如何筛选和验证？</b> · 12,514 篇论文 → 87 个候选问题 → 40 道配对题</summary>

[![图 2：文献筛选、计算验证、人工审查及 T03 的两种题面。](assets/task-design.png)](assets/task-design.png)

验证智能体依据原文的方法和结果，在评估环境中复核关键计算。我们保留复核结果支持的结论，再由化学专业博士生对照原文审查输入文件和评分标准。最终综合研究方向、难度和计算成本选出 40 题。

[任务构建管线](data_pipeline/README.md)实现了九个阶段中的前七个阶段，最后两步为计算验证和人工审查。[其余 47 对候选任务](tasks/unchosen_tasks/)不计入主实验。

</details>

## 快速开始

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

### 检查全部 80 个任务包

在 Linux 上安装 [uv](https://docs.astral.sh/uv/getting-started/installation/) 后，从仓库根目录执行以下命令。预检无需模型密钥，也无需安装完整的计算化学软件环境。

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

预期看到 `80 tasks | both` 和 **80** 条 `status=preflight_ready`。这一步只检查任务能否加载。若已安装完整环境，直接运行 `bash scripts/run_main40.sh --dry-run` 即可。

### 运行一道题

1. 核对[主机要求](examples/guides/setup_zh.md#准备主机)。按锁文件安装需要 Linux、支持 x86-64-v4 的 CPU、Mamba 或 Conda、Node.js 24.14.0 和支持 gVisor 的主机。建议为安装预留 120 GB，评估结果另计。
2. 运行 `bash scripts/setup.sh` 安装公开软件和客户端。如需 ORCA、Gaussian、VASP 或 Multiwfn，先[准备安装材料](examples/guides/software_zh.md)，再使用 `bash scripts/setup.sh --full`。
3. [配置科研客户端、模型和 API](examples/guides/run_zh.md#配置科研智能体)。如使用第三方 Harness，还需[设置启动命令](examples/custom_harness/README_zh.md)。以下命令使用默认科研预算运行 T03 自主科研版，消耗模型额度，跳过评分。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

按批次摘要中的路径打开运行目录。在 **`report/report.md`** 阅读研究结论，在 `report/results.json` 查看结构化结果，在 `outputs/execution_jobs/` 核对原始计算文件。

<details>
<summary><b>切换模式、给报告评分或恢复运行</b></summary>

| 目标 | 如何调整上面的命令 |
| :--- | :--- |
| 只运行方法引导版 | 将 `autonomous_research` 改为 `method_guided`。 |
| 对比 T03 的两个版本 | 去掉 `--mode autonomous_research`，保留 `--paper-id`。 |
| 提交后自动评分 | [配置裁判](examples/guides/run_zh.md#配置裁判并运行配对评估)，去掉 `--no-score`。 |

配置好科研端和裁判端后，直接运行 `bash scripts/run_main40.sh` 会启动**全部 80 次研究**并启用自动评分。另见[已有报告独立评分](examples/guides/run_zh.md#独立评分)、[结果位置与恢复](examples/guides/run_zh.md#结果位置与恢复)和[启动参数](scripts/README.md)。

</details>

## 论文结果

[**下载 960 份研究报告及其计算证据**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true)（ZIP，2.72 GB） · [Hugging Face 数据集](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) · [SHA-256 校验文件](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip.sha256?download=true)

解压后打开 `results/browse.md`，即可按模型、实验条件和题号查阅报告。压缩包包含智能体提交的原始报告、结构化结果和报告引用的计算文件。

[![图 5a：14 个智能体各完成 40 道题。蓝色为平均科学得分，绿色为平均模型响应次数，橙色为平均有效科研小时数。](assets/figure-5a.svg)](assets/autonomous-research.png)

*图 5a。误差线表示裁判之间的评分差异。点击图表可查看完整图 5。*

[**自主科研**](assets/autonomous-research.png) · 14 个智能体各完成 40 道题，共提交 560 份成果。各智能体的平均科学得分为 **13.54–64.67 分**（满分 100 分）。在这 560 次评估中，计算作业成功率平均为 **82.45%**，与科学得分仅呈弱正相关（Spearman ρ = 0.22）。

[**方法引导**](assets/method-guidance.png) · 我们优先从自主科研得分相对较低的智能体中选取 6 个，提供研究方案后再做同样的 40 道题。这 6 个智能体的均分从 **40.21** 升至 **49.42**，平均每题净增 **9.21 分**。其中仅 **1.59 分**来自原先未得分的评分项，主要增益来自自主科研时已获得部分分数的评分项。

<details>
<summary><b>完整成绩表</b> · 自主科研 14 个智能体，方法引导 6 个智能体，每项均分覆盖 40 题（– 表示未评估）</summary>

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

</details>

<details>
<summary><b>平均分掩盖了哪些差异？</b> · 两个均分仅相差 0.12 分的智能体</summary>

DeepSeek-v4.1-flash 和 Qwen4-max 的自主科研均分分别为 51.82 分和 51.70 分，逐题绝对分差却平均达到 **17.39** 分。在下面两道题中，领先者发生了反转。

| 研究问题 | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · 钌二聚体的稳定性][T28] | 1.33 | **88.56** |
| [T30 · 螺烯的非线性光学响应][T30] | **65.59** | 34.68 |

T28 中，DeepSeek 使用不同方法得到的稳定性排序不一致，未能确定哪种排列更有利。T30 中，Qwen 虽然完成了四个模型的计算，其中三个碳骨架却与题设不符。

</details>

## 评估方法

每次研究都在独立工作区内进行，默认预算为 **48 个 CPU 逻辑核、200 GiB 内存、96 小时有效科研时间和 2,000 次模型响应**。推理与计算重叠的时间只计一次。

1. **设计研究。** 智能体只能读取任务包中 `agent_input/` 下的公开输入，不能联网检索论文。它需要决定比较哪些结构、电子态或反应路径。
2. **获取证据。** [MCP 工具箱](chemistry_toolbox/mcp/TOOL_CATALOG.md)提供 81 项预定义操作，覆盖 53 个软件与工具家族。智能体可以根据中间结果调整计算方案。
3. **提交成果。** 智能体提交研究报告 `report/report.md` 和结构化结果 `report/results.json`，并标明各项结论所依据的原始计算文件。
4. **逐项评分。** 裁判先阅读匿名报告，遇到证据不足或相互矛盾的结论时核查原始文件。每题有 3–13 个评分项，权重合计 100 分。部分分依照各项规则给出，作业数量本身不计分。

<details>
<summary><b>T08 · 一个假设，三种证据</b></summary>

在 [T08 卤键催化任务][T08] 中，三个智能体都提出：催化剂 A 可能通过两个碘位点协同结合氯离子，从而比 B 更活跃。它们能够支持这一解释的证据却不同。

| 智能体 | 实际检验了什么 |
|---|---|
| DeepSeek-v4-pro | 从游离催化剂的碘间距推测结合方式，没有直接计算氯离子配合物。 |
| GPT-6.1-sol | 优化配合物并比较结合自由能。A 有两个短接触，B 只有一个；A 的结合自由能低 4.89 kcal/mol。 |
| Claude Opus-5.5 | 在比较氯离子结合自由能后，进一步用三元离子对模型检验初始活化的热力学驱动力。 |

这道题的关键在于区分三个问题：几何结构是否允许协同结合、这种结合是否更有利、它能解释反应中的哪一步。静态结合能本身无法说明产率如何随时间变化。

</details>

<details>
<summary><b>裁判评分与专家判断有多一致？</b> · 8 个主题，40 份成果，80 对同题比较</summary>

每个主题选 1 题，每题选 5 份成果，由专家和 6 位模型裁判分别评分。主实验选用的三位裁判（GPT-6.1-sol、DeepSeek-v4.1-flash、Qwen4-max）在专家对照实验中各评一轮，等权均分与专家分数的 Spearman 秩相关系数为 **0.901**。同题两两比较时，**74/80（92.5%）** 的排序与专家一致。这衡量的是相对排序，不能解释为绝对分数一致率。

</details>

> [!IMPORTANT]
> **比较成绩时请注意实验设置。** [公开工具箱](chemistry_toolbox/config/public_toolbox_manifest_v2.json)提供 **81 个 Action，覆盖 53 个软件与工具家族**（图 4c）。上述成绩来自论文主实验，当时的工具清单更大，且由三位裁判各独立评分三次。公开版默认由一位裁判评分一次。详见[论文评估与发布版默认设置](examples/guides/grading_zh.md#论文评估与发布版默认设置)。

## 使用指南

| 目标 | 文档 |
| :--- | :--- |
| 搭建环境 | [主机与环境](examples/guides/setup_zh.md) · [软件与权重](examples/guides/software_zh.md) |
| 评估智能体 | [运行与恢复](examples/guides/run_zh.md) · [独立评分](evaluation/scoring/README.md) |
| 接入新智能体 | [CLI 或 Python 适配器](examples/custom_harness/README_zh.md) · [SciAgent 示例](examples/custom_harness/README_zh.md#sciagent) |
| 构建新任务 | [任务格式](tasks/README.md) · [数据管线](data_pipeline/README.md) · [项目结构](examples/guides/architecture_zh.md) |

## 许可

评测代码采用 [MIT 许可](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。

[T01]: tasks/autonomous_research/paper_080931b1681a8b09/agent_input/task.md
[T02]: tasks/autonomous_research/paper_32dea3515c2c7240/agent_input/task.md
[T03]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md
[T04]: tasks/autonomous_research/paper_7516a3cbacb70032/agent_input/task.md
[T05]: tasks/autonomous_research/paper_7a1d5d7c60a0ae04/agent_input/task.md
[T06]: tasks/autonomous_research/paper_d142c9737f95225b/agent_input/task.md
[T07]: tasks/autonomous_research/paper_1bcf80caf9e64d55/agent_input/task.md
[T08]: tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md
[T09]: tasks/autonomous_research/paper_3c3d73b8715d5fcd/agent_input/task.md
[T10]: tasks/autonomous_research/paper_5d9fa6b2dd23daf1/agent_input/task.md
[T11]: tasks/autonomous_research/paper_cfff299c39d69520/agent_input/task.md
[T12]: tasks/autonomous_research/paper_67920ad93b88072a/agent_input/task.md
[T13]: tasks/autonomous_research/paper_e2d9397dff2a3f0f/agent_input/task.md
[T14]: tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md
[T15]: tasks/autonomous_research/paper_9f24eac60feca79d/agent_input/task.md
[T16]: tasks/autonomous_research/paper_cf8ce1fc0fbcd300/agent_input/task.md
[T17]: tasks/autonomous_research/paper_fb75113b35e12c7c/agent_input/task.md
[T18]: tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md
[T19]: tasks/autonomous_research/paper_3e27c1888e57a947/agent_input/task.md
[T20]: tasks/autonomous_research/paper_47948e26afff46f6/agent_input/task.md
[T21]: tasks/autonomous_research/paper_7cfd59d5c7061c6b/agent_input/task.md
[T22]: tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T23]: tasks/autonomous_research/paper_f62b895afc2db020/agent_input/task.md
[T24]: tasks/autonomous_research/paper_9455a82229de2427/agent_input/task.md
[T25]: tasks/autonomous_research/paper_72822e4ddb5d9b11/agent_input/task.md
[T26]: tasks/autonomous_research/paper_e31cc7bc7b21b610/agent_input/task.md
[T27]: tasks/autonomous_research/paper_c7217910ecbee1d9/agent_input/task.md
[T28]: tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T29]: tasks/autonomous_research/paper_a21b91f97ce3c68f/agent_input/task.md
[T30]: tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
[T31]: tasks/autonomous_research/paper_77c20672a308a94c/agent_input/task.md
[T32]: tasks/autonomous_research/paper_b5c446c7067dd511/agent_input/task.md
[T33]: tasks/autonomous_research/paper_e0791c047a731974/agent_input/task.md
[T34]: tasks/autonomous_research/paper_e1ec3e94699c891e/agent_input/task.md
[T35]: tasks/autonomous_research/paper_bff6dd228ae4925b/agent_input/task.md
[T36]: tasks/autonomous_research/paper_041f30473f946119/agent_input/task.md
[T37]: tasks/autonomous_research/paper_8695a98ddf8b3077/agent_input/task.md
[T38]: tasks/autonomous_research/paper_61dc3f2ceb896217/agent_input/task.md
[T39]: tasks/autonomous_research/paper_cb57c5aafab0e266/agent_input/task.md
[T40]: tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md
[guided]: tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md
[route]: tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md
[observations]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json
[submission]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/submission_guide.md
