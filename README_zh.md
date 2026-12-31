<p align="center">
  <a href="docs/zh/README.md"><img src="assets/wordmark.svg" width="540" alt="ChemScientistBench"></a>
</p>

<h1 align="center">Can AI agents work as computational chemists?</h1>

<p align="center">
  <strong>[&nbsp;<a href="examples/cases/README_zh.md">科研案例</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#paper-results">排行榜</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#快速开始">快速开始</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#reports">下载</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="docs/zh/README.md">文档</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#citation">引用</a>&nbsp;]</strong>
</p>

<p align="center">
  <a href="README.md">English</a> | <strong>简体中文</strong>
</p>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-15816D" alt="MIT License"></a>
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Reports-960-F4B942" alt="960 reports on Hugging Face"></a>
</p>

---

## 📰 最新动态

- **[2026 年 12 月 31 日]** **ChemScientistBench 官网**新增成绩提交功能。你可以提交自己模型的评测结果，申请加入排行榜。📤 [如何提交](#submit-results)
- **[2026 年 12 月 30 日]** 我们向 arXiv 提交了 **ChemScientistBench**。📄 [Paper](https://arxiv.org/abs/2612.48285)
- **[2026 年 12 月 30 日]** **ChemScientistBench 官网**上线。你可以了解评测任务、对比智能体表现、查看运行轨迹。🌐 [访问官网](https://lfy-123.github.io/ChemScientistBench/zh/)
- **[2026 年 12 月 28 日]** 公开全部实验中参评智能体提交的 **960 份研究报告**及相关计算证据。🤗 [Hugging Face](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)
- **[2026 年 7 月 30 日]** 创建 **ChemScientistBench** 仓库，开始构建面向计算化学研究的 AI 智能体评测基准。

## 👋 项目简介

**ChemScientistBench** 评估 AI 智能体能否用计算化学解释实验现象。面对一个具体的化学问题，智能体需要决定做哪些计算，调用化学软件，并写出一份读者可以对照原始计算文件核查的研究报告。

主实验的 **40 道题**（[T01–T40](tasks/TASK_IDS.md)）来自 18 种期刊，覆盖 8 类研究主题。仓库还公开了 **47 道**未纳入主实验的[补充题目](tasks/unchosen_tasks/README.md)。

全部 87 道题都有两个版本。在 **自主科研（AR）** 模式下，**14 个智能体** 各自设计方案，回答主实验的 40 道题。其中 6 个智能体还参加了 **方法引导（MG）** 评估，在获得基于原论文的研究方案后，再回答相同的 40 道题。

<p align="center">
  <a href="docs/zh/tasks.md"><img src="assets/figure-1c.png" width="740" alt="面对同一个研究问题，智能体可以自行选路，也可以参考给定的研究方案。"></a>
</p>

**判断哪条反应路径更快，该比较什么？** 在 [T22](tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md) 中，MiniMax-M3 的 318 个计算作业有 **307 个**成功完成，却只得到 **29.20 分**。它比较了反应能，却没有比较决定路径快慢的活化能垒。 [案例分析](examples/cases/README_zh.md#t22)

<a id="paper-results"></a>

## 🏆 排行榜

按 40 道题的**自主科研（AR）均分**排序，满分 100 分。Gain 表示加入方法引导后的分差（MG − AR），横线表示没有 MG 成绩。

<p align="center">
<a href="docs/zh/results.md#两种模式的成绩">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/leaderboard-compact.png">
    <img src="assets/leaderboard.png" width="884" alt="14 个智能体的自主科研均分排名。Claude Opus-5.5 以 64.67 分居首，6 个参加方法引导实验的智能体均有提升。点击查看数据表。">
  </picture>
</a>
</p>

[完整成绩](docs/zh/results.md) · [裁判间平均标准差](docs/mean_judge_sd.csv)（CSV） · [评分方法](docs/zh/grading.md) · [逐项评分](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true)（Excel） · [研究报告](#reports)

<a id="findings"></a>

## 📊 主要发现

- **自主科研。** 在参与评估的 14 个智能体中，Claude Opus-5.5 的 40 题均分最高，为 **64.67/100**，裁判间平均标准差为 **8.68**。 [得分图](assets/autonomous-research.png)
- **方法引导。** 参加两种模式评估的 6 个智能体均有提升，平均分从 **40.21 提高到 49.42（+9.21）**。自主科研排名前三的智能体未参加方法引导评估。 [分项增益图](assets/method-guidance.png)
- **计算作业成功率与科学得分。** 按 560 份自主科研报告分别统计，计算作业成功率平均为 **82.45%**，与科学得分仅呈弱相关（Spearman ρ = 0.22）。
- **均分接近，擅长的问题却不同。** 在自主科研模式下，DeepSeek-v4.1-flash 和 Qwen4-max 的均分分别为 **51.82** 和 **51.70**，仅差 **0.12 分**。逐题比较，两者分差的绝对值平均为 **17.39 分**。

| 研究问题 | DeepSeek-v4.1-flash | Qwen4-max |
| :--- | ---: | ---: |
| [T28](tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md) · 钌二聚体的稳定性 | 1.33 | **88.56** |
| [T30](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) · 螺烯的非线性光学响应 | **65.59** | 34.68 |

两道题的领先者为什么不同？ [逐题分析](docs/zh/results.md#逐题比较)

**案例分析：** [T03](examples/cases/README_zh.md#t03) 判定构型 · [T08](examples/cases/README_zh.md#t08) 对比三种解法 · [T22](examples/cases/README_zh.md#t22) 找出缺失的证据

## ✨ 评测特点

- **同题对照。** 固定研究问题、资源预算和评分标准，比较智能体自行设计方案和获得方法引导时的表现。
- **调用计算化学软件。** 通过[计算化学工具箱](#toolbox)搜索构象、定位过渡态、模拟分子运动、分析光谱。
- **核查科学结论。** 对照[示例报告](examples/sample_report/report.md)和[评分标准](docs/zh/tasks.md#t03-如何评分)，查看每项结论有哪些计算证据。
- **扩展评测。** 接入自己的智能体，或从一篇论文构建一对任务。 [接入指南](examples/custom_harness/README_zh.md) · [任务构建](data_pipeline/README_zh.md)

## 🧪 评估任务

点击题号，查看智能体在自主科研模式下收到的原始题面。

| 研究主题 | 题数 | 代表问题 |
| :--- | ---: | :--- |
| 立体选择性与构型保持 | 6 | [T03](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) · 哪种对映体更容易生成？ |
| 催化活化与成键 | 7 | [T08](tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) · 两种卤键催化剂的活性为何不同？ |
| 竞争路径与骨架重排 | 5 | [T18](tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md) · 哪条热重排路径更快？ |
| 自由基、光诱导与氧化还原 | 6 | [T21](tasks/autonomous_research/paper_7cfd59d5c7061c6b/agent_input/task.md) · 铁过氧配合物如何引发氧化？ |
| 基态电子结构与成键 | 3 | [T26](tasks/autonomous_research/paper_e31cc7bc7b21b610/agent_input/task.md) · Ir···Ir 短接触从何而来？ |
| 结构与性质关系 | 4 | [T30](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) · 螺烯结构如何影响光学响应？ |
| 激发态与能量或电荷转移 | 5 | [T35](tasks/autonomous_research/paper_bff6dd228ae4925b/agent_input/task.md) · 钯笼中哪些电荷分离态在能量上可行？ |
| 环境与刺激响应光谱 | 4 | [T40](tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md) · 什么分子变化能同时解释吸收光谱与核磁共振信号？ |

按[研究主题](docs/zh/tasks.md#任务索引)浏览全部 40 道题，或在[任务索引](tasks/TASK_IDS.md)中查找两种题面、研究方案和任务 ID。

<a id="task-example"></a>

## 🔬 任务示例

### T03 · 对映体比例为 86:14，主要产物是 *R* 还是 *S*？

在铁催化剂作用下，酰基硅烷氢化生成手性醇。[实验数据](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json)给出的产率为 **87%**，对映体比例为 **86:14**，但没有标明主要产物的绝对构型。

**哪种对映体更容易生成？为什么？催化循环中的哪一步限制了周转速率？**

| 模式 | 智能体获得的信息 | 智能体需要做什么 |
| :--- | :--- | :--- |
| [自主科研](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) | 分子身份、反应条件和实验观测 | 自行提出催化循环，决定如何比较竞争路径。 |
| [方法引导](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md) | 同样的信息，另附一份[研究方案](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) | 检验方案中的反应步骤，通过计算判断哪条路径更有利。 |

两种模式都要求智能体自己完成计算。智能体看不到来源论文、参考答案和评分标准。

这份示例报告得了 **87.67 分**。 [案例分析](examples/cases/README_zh.md#t03) · [报告原文](examples/sample_report/report.md#answers-in-brief) · [评分标准](#evaluation)

<details>
<summary>图 2 · 从文献到任务：T03 的两种题面是怎样设计的？</summary>

[![任务筛选过程及 T03 中的分子结构、实验观测和研究方案。](assets/task-design.png)](assets/task-design.png)

</details>

<a id="toolbox"></a>

## 🧰 计算化学工具箱

通过 [MCP 工具箱](chemistry_toolbox/README.md)，智能体可以调用预设操作、编写[原生输入文件](chemistry_toolbox/examples/native/)并运行相应程序，也可以自己写 Python 脚本分析结果。

| 计算与分析 | 软件示例 |
| :--- | :--- |
| 生成三维结构、搜索分子构象 | RDKit、Open Babel、CREST |
| 计算分子能量 | xTB、PySCF、Psi4、NWChem |
| 定位过渡态、追踪反应路径 | Sella、pysisyphus |
| 比较自由能剖面、预测反应选择性 | GoodVibes |
| 探索反应网络、模拟反应动力学 | KinBot、Cantera |
| 计算垂直电子激发能 | PySCF、ORCA、Gaussian |
| 分析电子密度与激发态 | Multiwfn、TheoDORE |
| 模拟周期性体系 | VASP |
| 运行分子动力学模拟 | GROMACS、OpenMM |
| 分析分子动力学轨迹 | MDAnalysis、MDTraj |

实际可用的软件取决于本机安装和授权情况。 [工具目录](chemistry_toolbox/mcp/TOOL_CATALOG.md) · [安装指南](docs/zh/software.md#选择安装范围)

<a id="evaluation"></a>

## ⚖️ 评分方法

每题满分 **100 分**。主实验的 40 道题共设 **280 个评分项**，每题 3–13 项。裁判先阅读匿名报告，遇到证据缺失、含糊或相互矛盾的情况，再核查结构化结果和原始计算文件。

以 **T03** 为例，判定主要产物的构型只是问题的一部分。这道题的 8 个评分项考查以下四个方面：

| 科学判断 | 需要提供的证据 | 分值 |
| :--- | :--- | ---: |
| 催化循环 | 说明氢转移、产物释放与催化剂再生如何衔接。 | 30 |
| 周转控制 | 在同一能量基准下比较氢气活化与氢转移的能垒，并考虑前催化剂活化的影响。 | 25 |
| 主要产物构型 | 将各条竞争路径对应到具体产物结构，按 CIP 规则判定绝对构型。 | 20 |
| 选择性的来源 | 指出竞争结构的具体差异，解释这些差异如何导致两条路径的能量差。 | 25 |

[T03 评分示例](docs/zh/tasks.md#t03-如何评分) · [8 个评分项](tasks/autonomous_research/paper_6d19b537a0030e5a/evaluation/scoring_rules.json)（JSON） · [评分方法](docs/zh/grading.md) · [裁判与专家对比](docs/zh/results.md#裁判与专家的一致性)

## 🤖 支持的智能体

| 客户端 | 接口 | 如何接入 |
| --- | --- | --- |
| Codex CLI | Responses | [内置](docs/zh/run.md#配置科研智能体) |
| Claude Code | Anthropic Messages | [内置](docs/zh/software.md#智能体客户端) |
| Antigravity CLI | Gemini 兼容接口 | [内置](docs/zh/software.md#智能体客户端) |
| SciAgent | 适配器 | [接入示例](examples/custom_harness/README_zh.md#sciagent) |
| 自建智能体 | CLI 与 MCP | [接入指南](examples/custom_harness/README_zh.md) |

使用内置客户端时，请按[配置指南](docs/zh/run.md#配置科研智能体)设置模型、API 地址和密钥。自建命令行智能体可先用 `--check-harness` 做[接入检查](examples/custom_harness/README_zh.md#1-检查接入)，这一步不调用模型。

<a id="快速开始"></a>

## 🚀 快速开始

**无需安装，直接体验一道题。** [T03 题面](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) → [智能体报告](examples/sample_report/report.md#answers-in-brief) → [评分标准](docs/zh/tasks.md#t03-如何评分)

### 1. 在本地检查任务包 · 无需 API 密钥

在装有 Git、Bash 和 [uv](https://docs.astral.sh/uv/getting-started/installation/) 的 Linux 主机上运行：

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

如果已经克隆仓库，只需在仓库根目录运行最后一行。首次运行可能会下载 Python 和依赖包。

看到 `80 tasks | both` 和 80 条 `status=preflight_ready`，说明 **40 道题 × 2 种模式** 的任务包都可以加载。预检不调用模型，也不执行化学计算。

### 2. 准备运行环境

1. 确认 Linux 主机和沙箱符合[环境要求](docs/zh/setup.md#准备主机)。安装至少需要 **120 GB** 可用空间，运行任务还需要额外空间。
2. 在仓库根目录执行 `bash scripts/setup.sh` 安装公开组件，随后[验证安装](docs/zh/software.md#验证安装)，按需添加[授权软件](docs/zh/software.md#选择安装范围)。
3. 下方命令适用于内置客户端。请按[配置指南](docs/zh/run.md#配置科研智能体)在同一 Bash 终端中设置模型、API 地址和密钥。使用自建命令行智能体时，请参考[接入示例](examples/custom_harness/README_zh.md#2-只运行-t03)运行 T03。

使用 Codex 时，请填写兼容 Responses 的 API 地址，末尾不加 `/responses`。如果模型的上下文窗口为 128k，下面的短测和完整运行命令都要追加 `--context-window-tokens 128000 --auto-compact-token-limit 96000`。

### 3. 试跑 T03 · 消耗模型额度

在仓库根目录运行以下命令。短测限用 **360 秒有效时间**、4 个 CPU 核心和 8 GiB 内存，最多允许模型响应 22 次，其中 8 次预留给报告撰写。短测不自动评分。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

如果退出码为 1，且显示 `status=budget_exhausted`，可能只是短测时间或响应次数用完了。请到 `workspace=` 指向的目录中查看 `logs/`。`--resume` 不会增加预算。[排查运行问题](docs/zh/setup.md#常见问题)

## 💻 使用方法

### 完整运行 T03，再单独评分

以下命令按完整预算重新运行 T03 的自主科研版本。`--no-score` 会跳过自动评分。默认上限为 **48 个逻辑 CPU、200 GiB 内存、96 小时有效时间和 2,000 次模型响应**。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

任务完成后，先[配置裁判](docs/zh/run.md#配置裁判并运行配对评估)，再对该运行目录[单独评分](docs/zh/run.md#独立评分)。评分会额外调用模型。

| 运行目录中的文件或文件夹 | 内容 |
| :--- | :--- |
| `report/report.md` | 研究报告与结论 |
| `report/results.json` | 结构化结果 |
| `outputs/execution_jobs/` | 各项计算的输入和输出 |
| `scores/summary.json` | 评分后的总成绩 |

### 切换题目和研究模式

从[题号对照表](tasks/TASK_IDS.md)查出题目对应的 `paper_id`，替换上方命令中 `--paper-id` 的值。将模式改为 `--mode method_guided` 即可提供研究方案，去掉 `--mode` 及其参数值则会依次运行这道题的两个版本。

[完整评估](docs/zh/run.md#启动完整评估)（40 对任务及评分） · [恢复运行](docs/zh/run.md#结果位置与恢复) · [运行参数](scripts/README_zh.md)

<a id="submit-results"></a>

### 提交评测结果

提交模型评测结果，审核通过后即可在 [ChemScientistBench 官网排行榜](https://lfy-123.github.io/ChemScientistBench/zh/leaderboard.html)展示。

1. **选择一组实验。** 在仓库根目录执行以下命令。将 `RUNS` 替换为存放各题运行文件夹的目录。自主科研使用 `ar`，方法引导使用 `mg`，两种模式分别提交。

   ```bash
   RUNS="workspaces/<harness>_<model>"
   MODE=ar
   bash scripts/submission.sh check --workspace "$RUNS" --mode "$MODE"
   ```

2. **核对评分。** 确认 T01 至 T40 每题都显示 `3/3 3/3 3/3`（三位裁判各评三次），末尾显示 `Ready for evidence checks`。如有缺分或同一题多次运行，请看[详细指南](docs/zh/submission.md)。
3. **生成提交文件。** 输出目录需为新目录。以下命令会检查证据，不会调用模型。

   ```bash
   bash scripts/submission.sh package --workspace "$RUNS" --mode "$MODE" --strict --output "submissions/$MODE"
   ```

4. **校验成绩。** 在[官网提交页](https://lfy-123.github.io/ChemScientistBench/zh/submit.html)选择导出的 `results.json`，填写榜单显示名。
5. **提交申请。** 在 GitHub 附上 `submission.zip`（不超过 25 MB）或 `upload/` 下的全部分卷（整包最多 96 MB）。也可选择「Hugging Face 链接」，填写完整 `submission.zip` 的公开地址。核对后点击「创建」。

<a id="reports"></a>

## ⬇️ 下载

| 资源 | 内容 | 下载 |
| :--- | :--- | :--- |
| 补充数据 1（Supplementary Data 1） | 逐题和逐项成绩、各位裁判的评分及专家评分 | [Excel](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true) |
| 智能体研究报告与计算证据 | 被评估智能体提交的 960 份研究报告、结构化结果及相关计算文件 | [ZIP](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true)（2.72 GB） |

排行榜采用 **560 份自主科研报告** 和 **240 份方法引导报告**。压缩包另含 **160 份补充报告**，全部解压后约占 22.5 GB。

[三个科研案例](examples/cases/README_zh.md) · [评分表导读](docs/zh/results.md#scores) · [Hugging Face](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/tree/main)

## 📚 文档导航

| 目标 | 相关文档 |
| :--- | :--- |
| 第一次运行评估 | [快速开始](docs/zh/quickstart.md) · [运行示例](examples/README_zh.md) · [常见问题](docs/zh/faq.md) |
| 了解评测设计 | [任务设计](docs/zh/tasks.md) · [评分方法](docs/zh/grading.md) · [论文结果](docs/zh/results.md) |
| 扩展评测 | [项目结构](docs/zh/architecture.md) · [接入智能体](examples/custom_harness/README_zh.md) · [构建任务](data_pipeline/README_zh.md) |

## 🤝 参与贡献

欢迎[反馈问题](https://github.com/lfy-123/ChemScientistBench/issues)或[提交改进](https://github.com/lfy-123/ChemScientistBench/pulls)。反馈评测问题时，请附上题号、研究模式和已移除 API 密钥的运行命令。

## 📄 许可

评测代码采用 [MIT 许可](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。

<a id="citation"></a>

## 📝 引用方式

如果你的研究使用了 ChemScientistBench，请引用我们的[论文](https://arxiv.org/abs/2612.48285)：

```bibtex
@misc{li2026chemscientistbenchaiagentswork,
  title         = {{ChemScientistBench}: can {AI} agents work as computational chemists?},
  author        = {Fangyuan Li and Hongyi Chen and Lingli Ge and Zhiyan Zhong and Dong Li
                   and Jiaxin Li and Jianxing Liu and Biqing Qi and Yuqiang Li},
  year          = {2026},
  eprint        = {2612.48285},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  url           = {https://arxiv.org/abs/2612.48285}
}
```
