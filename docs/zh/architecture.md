# 项目结构

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../architecture.md)

[环境准备](setup.md) · [软件与权重](software.md) · [运行评估](run.md) · [评分方法](grading.md) · **项目结构**

**按执行顺序阅读源码：** [启动入口](../../scripts/run_main40.py) → [评估引擎](../../evaluation/cli.py) → [工作区](../../evaluation/execution/workspace.py) → [工具箱](../../chemistry_toolbox/mcp/server.py) → [裁判](../../evaluation/scoring/service.py) → [结果汇总](../../evaluation/provenance/results.py)。

| 路径 | 职责 |
|---|---|
| [`tasks/`](../../tasks/README_zh.md) | [40 个主评估任务](../../tasks/TASK_IDS.md)和[47 个附加任务](../../tasks/unchosen_tasks/README.md)，每题提供自主科研和方法引导两个版本。 |
| [`scripts/`](../../scripts/README_zh.md) | `setup.sh` 安装[软件环境](../../scripts/environment/)，`run_main40.sh` 启动评估。 |
| [`docs/`](./) | 环境、软件、评估命令和评分指南。 |
| [`examples/`](../../examples/README.md) | [报告示例](../../examples/sample_report/report.md)、[第三方智能体接入与 SciAgent 适配器](../../examples/custom_harness/README_zh.md)。 |
| [`evaluation/`](../../evaluation/README.md) | 加载任务、调度智能体客户端与隔离工作区、记录轨迹、核查证据、评分，并提供可选 Web 界面。 |
| [`chemistry_toolbox/`](../../chemistry_toolbox/README.md) | [MCP 工具](../../chemistry_toolbox/mcp/TOOL_CATALOG.md)、Action 实现、原生软件管理、作业监管、可检索手册和科学数据。 |
| [`data_pipeline/`](../../data_pipeline/README_zh.md) | 可选的本地论文处理与配对任务构建流程，环境和模型缓存独立。 |
| [`pyproject.toml`](../../pyproject.toml) · [`uv.lock`](../../uv.lock) | 框架打包和 Python 依赖解析。正式科研环境另有 Conda 与 pip 锁文件。 |
| [`assets/`](../../assets/) | 项目标识和首页使用的论文原图。 |
| `workspaces/` | 每次评估单独保存科研成果、计算证据、日志和评分。预检与批次摘要位于 `.cache/runtime/`。 |

接入自建智能体时，只向其工作区提供 `agent_input/`。评估端使用 `evaluation/` 下的参考材料对报告与计算证据评分。详见[任务输入](../../tasks/README_zh.md#公开输入与评分材料)和[结果目录](run.md#结果位置与恢复)。
