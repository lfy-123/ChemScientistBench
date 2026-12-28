<p align="center">
  <img src="assets/wordmark.svg" width="680" alt="ChemScientistBench">
</p>

<h3 align="center">AI 智能体能像计算化学家一样开展研究吗？</h3>

<p align="center">
  <a href="#快速开始"><b>快速开始</b></a> ·
  <a href="docs/zh/tasks.md">任务</a> ·
  <a href="docs/zh/results.md">结果</a> ·
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results">研究报告</a> ·
  <a href="docs/zh/README.md">文档</a> ·
  <a href="README.md">English</a>
</p>

**ChemScientistBench** 从 **18 种期刊**中选出 **40 个计算化学研究问题**。你的智能体需要设计研究方案、运行计算、提交报告。每项科学结论能得多少分，取决于它拿出了什么证据。

同一道题，先让智能体自己选方法，再给它一份来自原论文的研究方案。其他输入、预算和评分标准都保持一致。**有了这份方案，它能做得更好吗？**

<p align="center">
  <a href="assets/figure-1c.png"><img src="assets/figure-1c.png" width="720" alt="同一座山峰，两种研究方式：自行选路，或参考给定的路线图。"></a>
</p>

## T03：主要产物是 R 还是 S？

一次铁催化氢化反应生成一种手性醇。实验测得两种对映体的比例为 **86:14**，但没有给出主要产物的绝对构型。

打开 [T03 题面](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)，看看智能体拿到了哪些线索。**自主科研**时，它要自己选择比较哪些反应路径；**方法引导**时，它还会拿到[这份研究方案](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md)。要拿满分，它需要把反应路径和产物构型对应起来，并解释为什么其中一种产物更容易形成。

[查看 T03 的 100 分如何分配](docs/zh/tasks.md#t03-如何评分) · [按主题浏览全部 40 道题](docs/zh/tasks.md#任务索引)

## 主要发现

- **自主科研能做到哪一步？** 14 个智能体中，表现最好的智能体在 40 道题上平均得到 **64.67 分**（满分 100 分）。
- **算完了，就答对了吗？** 作业成功率与科学得分仅呈弱相关（Spearman **ρ = 0.22**）。在 [T22](docs/zh/results.md#t22) 中，一个智能体成功完成了 318 个作业中的 307 个，却只得了 **29.20 分**。它计算了反应能，却没有比较决定反应快慢的能垒。
- **给出研究方案有多大帮助？** 我们主要从自主科研得分较低的智能体中选出 6 个。获得方法引导后，它们的均分提高了 **9.21 分**。

[查看完整成绩](docs/zh/results.md) · [获取 960 份研究报告及计算证据](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)

论文实验使用的工具更多，评分轮次也更多。比较成绩前，请先核对[论文与公开版的设置差异](docs/zh/grading.md#论文评估与发布版默认设置)。

## 快速开始

**先看一道题。** 在 GitHub 上打开 [T03 题面](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)，对照[评分标准](docs/zh/tasks.md#t03-如何评分)看看哪些结论需要计算证据。无需安装。

**在本地检查全部 80 个任务包。** 准备一台装有 Git、Bash 和 [uv](https://docs.astral.sh/uv/getting-started/installation/) 的 Linux 主机。首次运行会按需下载 Python 和依赖，无需 API 密钥或化学计算软件。

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

看到 `80 tasks | both` 和 **80 条** `status=preflight_ready`，就说明每道题的两个版本都能加载。预检不会调用模型，也不会生成分数。

**让你的智能体做 T03。**

1. [检查 Linux 主机](docs/zh/setup.md#准备主机)，再[安装科学计算软件](docs/zh/software.md#选择安装范围)。
2. [配置模型并运行 T03](docs/zh/run.md#配置科研智能体)，或[接入自己的智能体](examples/custom_harness/README_zh.md)。正式运行会消耗模型额度。
3. 打开运行目录中的 `report/report.md` 阅读报告，再[为这份报告评分](docs/zh/run.md#独立评分)。

## 文档

| 我想…… | 从这里开始 |
| --- | --- |
| 找到论文中的某一道题 | [题号、两种题面与研究方案](tasks/TASK_IDS.md) |
| 对比两种研究模式 | [运行配对评估](docs/zh/run.md#启动完整评估) · [评分方法](docs/zh/grading.md) |
| 扩展评测 | [从论文构建任务](data_pipeline/README.md) · [项目结构](docs/zh/architecture.md) |

[全部指南](docs/zh/README.md) · [智能体接入示例](examples/custom_harness/README_zh.md)

## 许可

评测代码采用 [MIT 许可](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。
