# 快速开始

[首页](../../README_zh.md) · [全部指南](README.md) · [English](../quickstart.md) · [常见问题](faq.md)

**不用安装也能体验评测。** 读一遍 [T03 题面](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md)，对照[真实提交报告](../../examples/sample_report/report.md)和[评分标准](tasks.md#t03-如何评分)，判断哪些结论有足够的证据。

| 我想做什么 | 模型调用 | 单次运行预算上限 |
| --- | --- | --- |
| 检查任务加载 | 无 | 不执行科研计算 |
| 让智能体短测 T03 | 科研模型计费 | 4 核、8 GiB、360 秒有效时间、22 次响应 |
| 按默认预算完成一题 | 科研与评分分别计费 | 48 个逻辑核、200 GiB、96 小时有效时间、2,000 次响应 |

## 1. 检查任务包

在装有 Git、Bash 和 [uv](https://docs.astral.sh/uv/getting-started/installation/) 的 Linux 主机上运行以下命令。首次运行会按需下载 Python 和依赖。已克隆仓库时，在仓库根目录执行最后一行即可。

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

看到 `80 tasks | both` 和 80 条 `status=preflight_ready`，表示 40 道题的两个版本都能加载。最后几行会打印检查结果路径。预检不验证科学计算软件和模型服务。

## 2. 准备运行环境

短测和正式运行都需要完成 Linux 主机与软件安装。安装至少预留 **120 GB** 可用磁盘空间，另留运行空间。先[检查 CPU 和沙箱要求](setup.md#准备主机)，再[安装并验证软件](software.md#选择安装范围)。

使用内置客户端时，[配置模型、服务地址和密钥](run.md#配置科研智能体)，后续命令在同一 Bash 终端运行。使用自建智能体则转到[第三方接入示例](../../examples/custom_harness/README_zh.md)。

## 3. 短测一道题

在仓库根目录执行。此命令会消耗模型额度，22 次响应中预留 8 次撰写报告，不自动评分。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

在批次摘要中找到运行目录。如果状态为 `budget_exhausted` 且退出码为 1，请检查 `workspace=` 指向的目录和日志。这可能只是预算耗尽。`--resume` 不会追加预算。短测用于检查工作流程，结果不能与排行榜比较。遇到沙箱或 API 错误时请看[故障排查](setup.md#常见问题)。

## 4. 完成 T03 并评分

准备好后按默认预算**新开一次**自主科研任务。下面的命令只运行 T03。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

任务完成后，在运行目录查看 `report/report.md` 和 `report/results.json`。随后[配置裁判](run.md#配置裁判并运行配对评估)，[给这次运行评分](run.md#独立评分)，打开 `scores/summary.json` 查看分数。未评分不等于零分。

准备[运行全部 40 对任务](run.md#启动完整评估)前，请核对[论文实验与公开版的差异](grading.md#论文评估与发布版默认设置)。
