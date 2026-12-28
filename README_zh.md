<p align="center">
  <img src="assets/wordmark.svg" width="760" alt="ChemScientistBench">
</p>

<h3 align="center">AI 智能体能像计算化学家一样开展研究吗？</h3>

<p align="center">
  <a href="tasks/TASK_IDS.md"><img alt="40 道研究题" src="https://img.shields.io/badge/Questions-40-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/tasks_zh.md"><img alt="8 类研究主题" src="https://img.shields.io/badge/Themes-8-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/grading_zh.md"><img alt="280 个评分项" src="https://img.shields.io/badge/Criteria-280-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/results_zh.md"><img alt="14 个智能体" src="https://img.shields.io/badge/Agents-14-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp; | &nbsp;
  <a href="#快速开始">🚀 快速开始</a> ·
  <a href="tasks/TASK_IDS.md">🧪 浏览任务</a> ·
  <a href="examples/guides/results_zh.md">📊 论文结果</a> ·
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results">🤗 研究报告</a> ·
  <a href="examples/custom_harness/README_zh.md">🔌 接入智能体</a>
</p>

**ChemScientistBench** 评估智能体能否独立设计计算化学研究、运行专业软件，并用计算证据支撑科学结论。我们从 18 种期刊中选取 40 个研究问题，每题设计两种模式：**自主科研**由智能体选择研究路线，**方法引导**则提供原论文的研究方案。两种模式的题目、预算和评分标准相同。

[![同一座山峰，两种登山方式：自主科研由智能体选择路线，方法引导则提供一张路线图。](assets/figure-1c.png)](assets/figure-1c.png)

## 主要发现

- **自主科研。** 14 个智能体各完成 40 道题，平均科学得分从 **13.54 到 64.67 分**不等（满分 100 分）。计算作业的平均成功率为 82.45%，但它与科学得分仅呈弱正相关（Spearman ρ = 0.22）。
- **方法引导。** 我们主要从自主科研得分较低的智能体中选出 6 个，提供研究方案后，其均分从 **40.21 提升至 49.42**。平均提升 **9.21 分**，主要因为智能体更充分地回答了原先只拿到部分分数的问题。

[完整成绩与图表](examples/guides/results_zh.md) · [960 份研究报告及计算证据](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) · [论文评估与发布版默认设置](examples/guides/grading_zh.md#论文评估与发布版默认设置)

## 快速开始

### 检查全部 80 个任务包

在装有 [uv](https://docs.astral.sh/uv/getting-started/installation/) 的 Linux 主机上，运行以下命令即可检查 40 道题的两种版本。无需 API 密钥或科学计算软件。

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

看到 **80 条** `status=preflight_ready` 即表示任务包均可加载。若准备直接运行正式评估，可跳过轻量预检环境，按下面的步骤安装。

### 评估智能体

1. [准备主机并安装环境](examples/guides/setup_zh.md#准备主机)，再[配置科学软件与模型权重](examples/guides/software_zh.md)。
2. [配置模型并运行一道题](examples/guides/run_zh.md)，或[接入自定义智能体](examples/custom_harness/README_zh.md)。
3. [为报告评分](examples/guides/grading_zh.md)，或[恢复中断的任务](examples/guides/run_zh.md#结果位置与恢复)。

## 项目结构

| 目录 | 主要内容 |
| :--- | :--- |
| 🧪 [`tasks/`](tasks/) | [任务设计与评分示例](examples/guides/tasks_zh.md) · [T01–T40 题号与两种题面](tasks/TASK_IDS.md) |
| 🚀 [`scripts/`](scripts/) | [安装脚本](scripts/setup.sh) · [评估入口](scripts/run_main40.sh) · [启动参数](scripts/README.md) |
| ⚙️ [`evaluation/`](evaluation/) | [评估框架](evaluation/README.md) · [证据评分](evaluation/scoring/README.md) |
| 🧰 [`chemistry_toolbox/`](chemistry_toolbox/) | [工具目录](chemistry_toolbox/mcp/TOOL_CATALOG.md) · [软件管理](chemistry_toolbox/software_management/README.md) |
| 🔌 [`examples/`](examples/) | [操作指南](examples/guides/) · [自定义 Harness 与 SciAgent 示例](examples/custom_harness/README_zh.md) |
| 📚 [`data_pipeline/`](data_pipeline/) | [从论文构建成对的评估任务](data_pipeline/README.md) |

[查看各模块的调用关系 →](examples/guides/architecture_zh.md)

## 许可

评测代码采用 [MIT 许可](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。
