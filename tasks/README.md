# 评估任务

[Browse by theme](../docs/tasks.md) · [按主题选题](../docs/zh/tasks.md) · [快速开始](../README_zh.md#快速开始)

主实验包含 40 道研究题，每题提供自主科研和方法引导两个版本。另有 47 道候选题，独立存放，不计入主实验成绩。

[论文题号与仓库标识对照表（T01–T40）](TASK_IDS.md)列出了每道题的 `paper_id`、自主科研题面、方法引导题面和参考研究方案。

| 模式 | 主实验（40 篇） | 未入选（47 篇） | 框架内部类型 |
|---|---|---|---|
| 自主科研 | [autonomous_research](autonomous_research/) | [unchosen_tasks/autonomous_research](unchosen_tasks/autonomous_research/) | `autonomous_research` |
| 方法引导 | [method_guided](method_guided/) | [unchosen_tasks/method_guided](unchosen_tasks/method_guided/) | `paper_reproduction` |

## 检查任务包

在仓库根目录执行 `bash scripts/run_main40.sh --dry-run`，检查主实验的 80 个任务包。运行参数见[启动脚本说明](../scripts/README.md)。

单独检查候选题时指定对应的任务根目录：

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  python3 -m evaluation.cli --agent mock --paper-id paper_0cd74ae20ab933f3 \
  --task-type autonomous_research --no-score --dry-run
```

## 公开输入与评分材料

请勿将完整任务包挂载给被评估的智能体。评估框架只向智能体提供 `agent_input/` 下的公开内容，`evaluation/` 中的参考证据和评分规则仅供裁判使用。

**来源记录。** `evaluation/` 中的 `archive_file`、`archive_files` 等字段标识论文、补充材料或验证计算的来源，不是本地文件路径。同名文件用 `›` 前的标签区分。评分使用包内的参考结论、评分规则和智能体实际提交的证据，无须下载这些原始档案。`package_manifest.json` 校验当前包的全部内容，来源记录变化也会更新包哈希。
