# 评估任务：主实验 40 篇，未入选 47 篇

共 87 个不同的论文 ID，主实验与未入选集合没有重叠。每篇按 ID 配对提供两种模式。每个任务包含给智能体的 `agent_input/`、供裁判使用的 `evaluation/`、任务信息和校验清单。

| 模式 | 主实验（40 篇） | 未入选（47 篇） | 框架内部类型 |
|---|---|---|---|
| 自主科研 | [autonomous_research](autonomous_research/) | [unchosen_tasks/autonomous_research](unchosen_tasks/autonomous_research/) | `autonomous_research` |
| 方法引导 | [method_guided](method_guided/) | [unchosen_tasks/method_guided](unchosen_tasks/method_guided/) | `paper_reproduction` |

从仓库根目录运行 `bash scripts/run_main40.sh --dry-run` 可离线检查两种模式。提交参数见 [脚本说明](../scripts/README.md)。统一入口不依赖历史目录。

主实验按提交批次分为小分子 20 篇和其他方向 20 篇。未入选的 47 篇不参与主实验批次。要单独检查未入选任务，请使用独立的任务根目录，例如：

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  python3 -m evaluation.cli --agent mock --paper-id paper_0cd74ae20ab933f3 \
  --task-type autonomous_research --no-score --dry-run
```

请勿将完整任务包挂载给被评估的智能体。评估框架只向智能体提供 `agent_input/` 下的公开内容，`evaluation/` 中的参考证据和评分规则仅供裁判使用。

**来源记录。** `evaluation/` 中的 `archive_file`、`archive_files` 等字段标识论文、补充材料或验证计算的来源，不是本地文件路径。同名文件用 `›` 前的标签区分。评分使用包内的参考结论、评分规则和智能体实际提交的证据，无须下载这些原始档案。`package_manifest.json` 校验当前包的全部内容，来源记录变化也会更新包哈希。
