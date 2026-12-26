<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<h3 align="center">AI 智能体能像计算化学家一样开展研究吗？</h3>

<p align="center">
  <a href="tasks/README.md"><img alt="40 paired tasks" src="https://img.shields.io/badge/Tasks-40_%C3%97_2-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/grading_zh.md"><img alt="280 scoring criteria" src="https://img.shields.io/badge/Scoring-280_criteria-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/setup_zh.md"><img alt="Linux, Python 3.11" src="https://img.shields.io/badge/Linux-Python_3.11-326D98?style=flat-square&amp;logo=python&amp;logoColor=white&amp;labelColor=14344B"></a>
  <a href="chemistry_toolbox/mcp/TOOL_CATALOG.md"><img alt="Model Context Protocol" src="https://img.shields.io/badge/MCP-Toolbox-326D98?style=flat-square&amp;logo=modelcontextprotocol&amp;logoColor=white&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;logo=opensourceinitiative&amp;logoColor=white&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp; | &nbsp;
  <a href="#评估任务">读一道题</a> · <a href="#评估方法">评估方法</a> · <a href="#论文结果">实验结果</a> · <a href="#快速开始">快速开始</a> · <a href="examples/custom_harness/README_zh.md">接入智能体</a>
</p>

**ChemScientistBench** 用 40 个来自化学文献的开放问题，考察智能体能否独立设计研究、运行真实计算，并判断所得证据究竟支持哪些科学结论。同一道题配有两个版本：一个要求智能体自行设计研究路线，另一个提供根据原论文整理的方法。两者使用相同的资源预算和评分标准。

[![图 1c：两位登山者面对同一座山峰。自主科研模式下，智能体自行选择路线；方法引导模式下，智能体获得路线图。](assets/figure-1c.png)](assets/figure-1c.png)

> [!NOTE]
> **计算成功，科学问题就解决了吗？** 在 560 份自主科研成果中，14 个智能体的平均作业正常完成率为 **82.51%**，但科学得分均值从 **13.54 到 69.08** 不等。两项指标的秩相关系数仅为 **0.23**。

## 评估任务

**T03 · 产物比例已知，究竟是哪种构型占优？** 铁催化酰基硅烷不对称氢化实验给出了产率和两个对映体的比例，却没有告诉智能体哪个是 *R*、哪个是 *S*。要作出预测，智能体需要构建分子模型，比较竞争路径，并把过渡态的几何结构对应到产物的绝对构型。

| 模式 | 智能体拿到的线索 | 仍需独立解决的问题 |
|---|---|---|
| [自主科研 · AR](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) | 分子身份、反应条件和[实验观测](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json) | 如何活化催化剂？哪些路径值得比较？哪一步限制催化周转？ |
| [方法引导 · MG](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md) | 额外提供[候选反应路线与计算方法](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) | 候选路线能否成立？哪条路径更有利？计算能否解释选择性？ |

两种模式都不提供论文、参考答案或评分标准，也不允许自由检索网页。即便有了路线，智能体仍要自己寻找过渡态、验证结构、解释数据。对比同一智能体在两种模式下的表现，可以检验**给出研究路线后，哪些科学判断得到了改善，哪些困难仍然存在**。

<details>
<summary><b>浏览更多科学问题</b> · 18 种期刊，8 类研究主题，5 类科学目标</summary>

| 科学目标 | 真实题面 |
|---|---|
| 机理解释 | [T08 · 卤键催化剂的哪些分子特征能解释活性差异？](tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) |
| 选择性与竞争 | [T18 · 环丙烷桥连多烯更可能沿哪条通道重排？](tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md) |
| 结构与稳定性 | [T28 · 钌二聚体的哪种手性排列在热力学上更有利？](tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md) |
| 性质比较 | [T30 · 四种螺烯的分子结构如何影响非线性光学响应？](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) |
| 光谱解释 | [T40 · 染料的哪些分子变化能同时解释吸收光谱和核磁共振观测？](tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md) |

研究覆盖 18 种期刊、8 类主题：立体化学、催化活化、路径竞争、自由基与光化学及氧化还原、电子结构、结构与性质关系、激发态和响应光谱。每题有 3–13 个评分项，共 280 项。[其余 47 对任务](tasks/unchosen_tasks/)不计入主实验。

</details>

<details>
<summary><b>任务如何筛选和验证？</b> · 12,514 篇论文 → 87 个候选问题 → 40 道配对题</summary>

[![论文筛选、人工复核、公开输入和 T03 两种题面的对照](assets/task-design.png)](assets/task-design.png)

构建任务时，验证智能体可以看到原文方法和结果，并在评估环境中复核关键计算。只把复核结果能支持的结论纳入题目范围。化学专业博士生再逐项核对原论文、输入文件与评分标准。最后综合研究方向、难度和计算成本，选出 40 题。

*论文图 2。九阶段流程包括已知结果的计算验证和人工审查。可选的[数据管线](data_pipeline/README.md)实现 Stage01–07，最后两步需要另行完成。*

</details>

## 评估方法

每次研究都从独立工作区开始。默认分配 **48 个 CPU 逻辑核、200 GiB 内存、96 小时有效科研时间和 2,000 次模型响应**。推理与计算重叠的时间只计一次。

1. **提出假设。** 智能体从题面和公开输入出发，决定哪些分子、电子态或反应路径值得计算。
2. **获得证据。** 通过 [MCP 工具箱](chemistry_toolbox/mcp/TOOL_CATALOG.md) 建模、提交计算、检查结果，必要时修正假设。发布版提供 81 个预定义 Action，覆盖 53 个软件与工具家族。
3. **提交研究报告。** 智能体在 `report/report.md` 解释结论，在 `report/results.json` 记录结构化结果，并保留计算输入、输出、几何结构和分析文件。
4. **按科学结论评分。** 裁判先阅读匿名报告，证据不足或相互矛盾时追查原始文件。每题有 3 至 13 个评分项，按预设权重合计 100 分。作业数量不计分。

### 一个假设，三种证据

在 [T08 卤键催化任务](tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) 中，三个智能体都提出：催化剂 A 可能通过两个碘位点协同结合氯离子，从而比 B 更活跃。它们能够支持这一解释的证据却不同。

| 智能体 | 实际检验了什么 |
|---|---|
| DeepSeek-v4-pro | 从游离催化剂的碘间距推测结合方式，没有直接计算氯离子配合物。 |
| GPT-6.1-sol | 优化配合物并比较结合自由能。A 有两个短接触，B 只有一个；A 的结合自由能低 4.89 kcal/mol。 |
| Claude Opus-5.5 | 在比较氯离子结合自由能后，进一步用三元离子对模型检验初始活化的热力学驱动力。 |

这道题的关键在于区分三个问题：几何结构是否允许协同结合、这种结合是否更有利、它能解释反应中的哪一步。静态结合能本身无法说明产率如何随时间变化。

## 论文结果

14 个智能体分别完成 40 道自主科研题。另选 6 个智能体进行同题方法引导实验，选取时优先考虑自主科研得分相对较低的智能体。以下数字来自论文图 5、图 6 及相应分析。

[![图 5a：14 个智能体在 40 道自主科研任务上的平均科学得分、模型响应次数和有效科研时间](assets/figure-5a.svg)](assets/autonomous-research.png)

图 5a · 蓝色为平均科学得分，绿色为模型响应次数，橙色为有效科研小时数。点击查看完整图 5。另见[图 6：方法引导的影响](assets/method-guidance.png)。

<details>
<summary>展开查看 14 个智能体的均分与配对差值（– 表示未评估）</summary>

| 智能体 | 自主科研 AR | 方法引导 MG | MG − AR |
|---|---:|---:|---:|
| Claude Opus-5.5 | **69.08** | – | – |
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

### 平均分掩盖了哪些差异？

DeepSeek-v4.1-flash 和 Qwen4-max 的自主科研均分只差 **0.12** 分，逐题绝对分差却平均达到 **17.39** 分。在下面两道题中，领先者发生了反转。

| 研究问题 | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · 钌二聚体的稳定性](tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md) | 1.33 | **88.56** |
| [T30 · 螺烯的非线性光学响应](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) | **65.59** | 34.68 |

T28 中，DeepSeek 使用不同方法得到的稳定性排序不一致，未能确定哪种排列更有利。T30 中，Qwen 虽然完成了四个模型的计算，其中三个碳骨架却与题设不符。

### 给出研究方案能解决多少困难？

获得方法引导后，同一组 6 个智能体的均分从 **40.21** 升至 **49.42**。平均每题净增 **9.21** 分，其中只有 **1.59** 分来自自主科研时得零分的评分项。引导的主要收益是帮助智能体补强已有判断的证据。[查看图 6](assets/method-guidance.png)

<details>
<summary><b>裁判评分与专家判断有多一致？</b> · 8 个主题，40 份成果，80 对同题比较</summary>

每个主题选 1 题，每题选 5 份成果，由专家和 6 位模型裁判分别评分。主实验选用的三位裁判（GPT-6.1-sol、DeepSeek-v4.1-flash、Qwen4-max）在专家对照实验中各评一轮，等权均分与专家分数的 Spearman 秩相关系数为 **0.901**。同题两两比较时，**74/80（92.5%）** 的排序与专家一致。这衡量的是相对排序，不能解释为绝对分数一致率。

</details>

> [!IMPORTANT]
> **复现实验时请区分两个版本。** 论文使用 94 个 Action 和 80 个软件与工具家族，三位裁判各独立评分三轮，先按裁判求均分，再等权平均。发布版提供 81 个 Action 和 53 个家族，默认单裁判单轮轻量评分。[如何复算论文评分](examples/guides/grading_zh.md)

## 快速开始

第一次使用可以先浏览[自主科研题面](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)和[对应的研究路线](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md)。要运行评估，请从仓库根目录执行以下命令。

### 📦 获取任务与环境

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

[任务目录](tasks/README.md)包含 40 道主实验题的两个版本。完整安装需要 Linux x86-64、Mamba 或 Conda、Node.js 和支持 gVisor 的主机。请先核对[系统要求与环境准备](examples/guides/setup_zh.md#准备主机)。

<details>
<summary>只检查任务包？使用 uv 预检，无需模型密钥或计算软件</summary>

在 Linux 上安装 [uv](https://docs.astral.sh/uv/getting-started/installation/) 后执行：

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

应看到 80 条 `preflight_ready`。这一步只检查任务能否加载。

</details>

### 🧰 安装科学软件和客户端

```bash
bash scripts/setup.sh
```

一键安装三个科研环境、公开计算软件、检索权重和智能体客户端。需要 ORCA、Gaussian、VASP 或 Multiwfn 时，按[软件与权重指南](examples/guides/software_zh.md)准备安装材料，再运行 `bash scripts/setup.sh --full`。

### 🧪 运行一道题

按[运行指南](examples/guides/run_zh.md#配置科研智能体)配置客户端、模型和 API。以下命令运行 T03 的自主科研版，使用模型额度，跳过评分：

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

在 `workspaces/main40/` 查看批次结果。去掉 `--mode` 可对同一道题运行两种模式。更多示例见[完整评估、结果目录与恢复](examples/guides/run_zh.md)。

### 📊 评分与复算

[配置裁判](examples/guides/run_zh.md#配置裁判并运行配对评估)后，运行时省略 `--no-score` 即可在提交后自动评分。已有报告可[独立评分](evaluation/scoring/README.md)，无需重跑科研。论文采用三位裁判、每位三轮的[等权评分方案](examples/guides/grading_zh.md)。

## 扩展评测

### 🔌 接入自己的智能体

[第三方 Harness 手册](examples/custom_harness/README_zh.md)介绍如何映射 CLI 参数或编写 Python 适配器。[SciAgent 示例](examples/custom_harness/README_zh.md#sciagent)提供无需密钥的接口检查和单题评估命令。

### 🧬 从论文构建新任务

[数据管线](data_pipeline/README.md)将论文及补充材料转换为配对任务。参阅[项目结构](examples/guides/architecture_zh.md)，了解公开题面、计算工作区和裁判证据的边界。

## 许可

评测代码采用 [MIT License](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。报告结果时请记录代码版本、任务 ID、模式、模型与客户端版本、推理强度、预算、工具清单哈希、可用后端及裁判设置。
