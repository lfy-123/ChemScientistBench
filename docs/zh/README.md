# ChemScientistBench 使用指南

[首页](../../README_zh.md) · [English](../README.md) · [快速开始](quickstart.md) · [常见问题](faq.md)

**第一次来？** 先读 [T03 题面](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)，再看[每一项科学结论如何得分](tasks.md#t03-如何评分)。在浏览器里就可以完成这两步。

[查看真实报告](../../examples/sample_report/README.md) · [附加任务索引](../../tasks/unchosen_tasks/README.md)

## 🔬 了解研究

| 目标 | 指南 |
| --- | --- |
| 找一道感兴趣的题 | [八类研究主题](tasks.md#任务索引) · [全部题面与研究方案](../../tasks/TASK_IDS.md) |
| 对比智能体 | [排行榜](results.md#两种模式的成绩) · [为什么换一道题排名就变了](results.md#逐题比较) |
| 查看计算证据 | [T08 的三种解法](tasks.md#t08--一个假设三种证据) · [下载研究报告](results.md#论文结果与研究报告) |
| 复现论文评分流程 | [论文与公开版的设置差异](grading.md#论文评估与发布版默认设置) · [三位裁判独立评分](grading.md#对同一份报告评分九次) |

## 🚀 评估智能体

可以先[检查全部 80 个任务包](../../README_zh.md#快速开始)，无需模型密钥。准备直接运行评估时，从第一步开始：

1. [检查主机](setup.md#准备主机)，[选择安装范围](software.md)，调用模型前先[验证安装](software.md#验证安装)。
2. 用内置客户端[跑一道题](run.md#配置科研智能体)，或[接入自己的命令行程序](../../examples/custom_harness/README_zh.md)。
3. [为已有报告评分](run.md#独立评分)，对照[评分原理](grading.md#从研究到评分)理解结果。
4. [运行全部 40 对任务](run.md#启动完整评估)，或[恢复中断的任务](run.md#结果位置与恢复)。

## 🛠️ 扩展评测

[项目结构](architecture.md) · [启动参数](../../scripts/README_zh.md) · [工具目录](../../chemistry_toolbox/mcp/TOOL_CATALOG.md) · [从论文构建任务](../../data_pipeline/README_zh.md)
