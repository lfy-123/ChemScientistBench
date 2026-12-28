<p align="center">
  <a href="docs/zh/README.md"><img src="assets/wordmark.svg" width="540" alt="ChemScientistBench"></a>
</p>

<h1 align="center">Can AI agents work as computational chemists?</h1>

<p align="center">
  <strong>[&nbsp;<a href="docs/zh/README.md">阅读文档</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#-排行榜">排行榜</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="docs/zh/quickstart.md">快速开始</a>&nbsp;]</strong>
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

- **[2026 年 12 月 28 日]** 已在 Hugging Face 公开被评估智能体提交的 [960 份研究报告及计算证据](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)。
- **[2026 年 12 月 26 日]** 发布 [40 对研究任务](docs/zh/tasks.md)与[评测框架](docs/zh/run.md)，支持[接入自己的智能体](examples/custom_harness/README_zh.md)。

## 👋 项目简介

**ChemScientistBench** 评估 AI 智能体能否设计研究方案、运行计算化学软件，并用计算证据支持科学结论。论文主实验使用了来自 18 种期刊的 [40 个评估任务（T01–T40）](tasks/TASK_IDS.md)。我们还公开了[另外 47 个未用于主实验的评估任务](tasks/unchosen_tasks/README.md)。

<p align="center">
  <a href="docs/zh/tasks.md"><img src="assets/figure-1c.png" width="740" alt="面对同一个研究问题，智能体可以自行选路，也可以参考给定的研究方案。"></a>
</p>

**试试 [T03](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)。** 铁催化反应得到两种对映体，比例为 86:14。主要产物是 *R* 还是 *S*？看看[研究方案](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md)提供了哪些线索，再对照[评分标准](docs/zh/tasks.md#t03-如何评分)。

## ✨ 评测特点

### 🧰 计算化学工具箱

智能体可以通过 MCP 调用[计算化学工具箱](chemistry_toolbox/README.md)中的预设操作，也可以为化学软件编写输入文件，或用 Python 分析计算结果。

| 智能体可以做什么？ | 工具示例 |
| --- | --- |
| 生成三维结构、搜索分子构象 | RDKit、Open Babel、CREST |
| 计算分子能量 | xTB、PySCF、Psi4 |
| 计算垂直电子激发能 | PySCF、ORCA、Gaussian |
| 定位过渡态、追踪反应路径 | Sella、pysisyphus |
| 比较自由能、预测反应选择性 | GoodVibes |
| 运行分子动力学模拟、分析轨迹 | OpenMM、GROMACS、MDAnalysis、MDTraj |

[完整工具目录](chemistry_toolbox/mcp/TOOL_CATALOG.md) · 实际可用的软件取决于[本机安装和授权](docs/zh/software.md#选择安装范围)。

### 🔬 科研与评估

- **同题对照。** 在自主科研（AR）模式下，智能体自行选择方法；在方法引导（MG）模式下，智能体还会获得原论文的研究方案。两种模式的预算和评分标准相同。
- **追溯证据。** 对照[智能体提交的报告](examples/sample_report/report.md)与 [Hugging Face 上的计算证据](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)，逐项核查结论。
- **逐项评分。** 40 道题共设 **280 个评分项**，每题满分 100 分。裁判逐项核对科学结论与计算证据。[查看 T03 如何评分](docs/zh/tasks.md#t03-如何评分)。
- **扩展评测。** [接入自己的智能体](examples/custom_harness/README_zh.md)，或[从论文构建新的配对任务](data_pipeline/README_zh.md)。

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

[完整成绩](docs/zh/results.md) · [评分方法](docs/zh/grading.md) · [研究报告](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)

## 🤖 支持的智能体

| 客户端 | 接口 | 如何接入 |
| --- | --- | --- |
| Codex CLI | Responses | [内置](docs/zh/run.md#配置科研智能体) |
| Claude Code | Anthropic Messages | [内置](docs/zh/software.md#智能体客户端) |
| Antigravity CLI | Gemini 兼容接口 | [内置](docs/zh/software.md#智能体客户端) |
| SciAgent | 适配器 | [接入示例](examples/custom_harness/README_zh.md#sciagent) |
| 自建智能体 | CLI 与 MCP | [接入指南](examples/custom_harness/README_zh.md) |

<a id="快速开始"></a>

## 🚀 环境准备

[快速开始](docs/zh/quickstart.md) · [运行示例](examples/README.md) · [常见问题](docs/zh/faq.md)

在装有 Git、Bash 和 [uv](https://docs.astral.sh/uv/getting-started/installation/) 的 Linux 主机上运行以下命令，即可检查主评估 40 道题的两个版本（共 80 个任务包），无需 API 密钥或化学计算软件。

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

看到 `80 tasks | both` 和 80 条 `status=preflight_ready`，表示全部任务包均可加载。预检不调用模型，也不执行科学计算。

准备正式运行时，请先[检查主机要求](docs/zh/setup.md#准备主机)，再[安装并验证科学计算软件](docs/zh/software.md)。

## 💽 使用方法

[配置模型](docs/zh/run.md#配置科研智能体)后，在仓库根目录运行以下命令，用 T03 做一次 **360 秒短测**。这一步会消耗模型额度，不自动评分。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

检查运行日志后，可以[按完整预算运行 T03](docs/zh/quickstart.md#4-完成-t03-并评分)。

- [为报告评分](docs/zh/run.md#独立评分)，或[运行全部配对任务](docs/zh/run.md#启动完整评估)。
- [接入自己的智能体](examples/custom_harness/README_zh.md)，或[试用 SciAgent](examples/custom_harness/README_zh.md#sciagent)。
- [从论文构建新任务](data_pipeline/README_zh.md)。

## ⬇️ 下载研究报告与计算证据

[**从 Hugging Face 下载智能体提交的 960 份研究报告及计算证据**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true)（ZIP，2.72 GB，解压后约 22.5 GB）。

[在线阅读 T03 报告](examples/sample_report/report.md) · [压缩包内容与校验文件](docs/zh/results.md)

## 💫 参与贡献

欢迎[反馈问题](https://github.com/lfy-123/ChemScientistBench/issues)或[提交改进](https://github.com/lfy-123/ChemScientistBench/pulls)。反馈评测问题时，请附上题号、研究模式和已移除 API 密钥的运行命令。

## 📄 许可

评测代码采用 [MIT 许可](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。
