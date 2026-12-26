# 项目结构

[ChemScientistBench](../../README_zh.md) · [English](architecture.md)

[环境准备](setup_zh.md) · [软件与权重](software_zh.md) · [运行评估](run_zh.md) · [评分与复算](grading_zh.md) · **项目结构**

**按执行顺序阅读源码：** [启动入口](../../scripts/run_main40.py) → [评估引擎](../../evaluation/cli.py) → [工作区](../../evaluation/execution/workspace.py) → [工具箱](../../chemistry_toolbox/mcp/server.py) → [裁判](../../evaluation/scoring/service.py) → [结果汇总](../../evaluation/provenance/results.py)。

| 路径 | 职责 |
|---|---|
| [`tasks/`](../../tasks/README.md) | 87 个论文 ID × 两种模式，共 174 个任务包。`autonomous_research/` 与 `method_guided/` 提供主实验 40 对任务。日志中后者称为 `paper_reproduction`。 |
| [`scripts/`](../../scripts/README.md) | `setup.sh` 负责安装，`run_main40.sh` 设置默认值，`run_main40.py` 检查配对并启动评估。还包含[环境锁文件](../../scripts/environment/)与内部安装脚本。 |
| [`examples/guides/`](./) | 环境、软件、评估命令和评分指南。 |
| [`examples/custom_harness/`](../custom_harness/README_zh.md) | 第三方 Harness 接入协议、SciAgent 适配器与接口检查。 |
| [`evaluation/`](../../evaluation/README.md) | 加载任务、调度智能体客户端与隔离工作区、记录轨迹、核查证据、评分，并提供可选 Web 界面。 |
| [`chemistry_toolbox/`](../../chemistry_toolbox/README.md) | [MCP 工具](../../chemistry_toolbox/mcp/TOOL_CATALOG.md)、Action 实现、原生软件管理、作业监管、可检索手册和科学数据。 |
| [`data_pipeline/`](../../data_pipeline/README.md) | 可选的本地论文处理与配对任务构建流程，环境和模型缓存独立。 |
| [`pyproject.toml`](../../pyproject.toml) · [`uv.lock`](../../uv.lock) | 框架打包和 Python 依赖解析。正式科研环境另有 Conda 与 pip 锁文件。 |
| [`assets/`](../../assets/) | 项目标识和首页使用的论文原图。 |
| `workspaces/` · `outputs/` | 运行记录和计算证据保存在 `workspaces/`。根目录的 `outputs/` 在评分时按需创建，用于协调裁判并发。两者均不随源码发布。 |

评估材料中的 `archive_file` 等字段是原始文献和验证计算的来源标识，不是本地路径。评分无须额外下载这些档案。

每个任务从 `agent_input/` 进入独立科研工作区。智能体通过工具箱提交计算，最后交付报告与证据。只有评估端能读取任务包 `evaluation/` 下的参考材料。**不要把整个任务包挂载到求解智能体的工作区。** Python 包名为 `researchchembench`，启动变量使用 `RCB_` 前缀。

<details>
<summary>检查主实验 40 题以外的任务</summary>

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock \
  --paper-id paper_0cd74ae20ab933f3 --task-type autonomous_research --no-score --dry-run
```

</details>

## 从论文构建新任务

运行已有题目时直接跳过。[数据管线指南](../../data_pipeline/README.md)介绍如何准备论文与补充材料，在本机运行 GROBID、MinerU，配置模型服务，完成筛选、合成和审核。Stage05 读取当前仓库的公开工具清单，不代表这些软件已经在本机安装。请先 `cd data_pipeline`，再按管线自己的说明安装。
