# 评估任务

[English](README.md) · [按主题选题](../docs/zh/tasks.md) · [快速开始](../docs/zh/quickstart.md)

| 任务集 | 题目数 | 任务包数 | 用途 |
| --- | ---: | ---: | --- |
| [主评估任务](TASK_IDS.md) | 40 | 80 | 论文主实验与排行榜 |
| [附加任务](unchosen_tasks/README.md) | 47 | 94 | 未用于主实验 |
| 合计 | 87 | 174 | 每题两个版本 |

[自主科研（AR）](autonomous_research/)由智能体自行选择方法，[方法引导（MG）](method_guided/)额外提供研究方案。两个版本共用 `paper_id`。启动脚本用 `method_guided` 表示方法引导，日志中对应 `paper_reproduction`。

## 检查任务包

在 [T01–T40 对照表](TASK_IDS.md)中查找题面、研究方案和 `paper_id`。[检查主评估 40 道题的两个版本](../docs/zh/quickstart.md)或[运行 T03](../docs/zh/run.md#配置科研智能体)。

## 附加任务

主实验启动器不接受这 47 道题的 ID。安装框架后，使用通用 CLI 单独检查附加任务：

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock --paper-id paper_0cd74ae20ab933f3 \
  --task-type autonomous_research --no-score --dry-run
```

## 公开输入与评分材料

只向智能体提供 `agent_input/`。`evaluation/` 下的[参考证据和评分规则](../evaluation/scoring/README_zh.md)仅供裁判使用。`archive_file` 等字段标识来源，无须另行下载。任务包中的文件均受清单校验，修改题面也会改变任务包哈希。
