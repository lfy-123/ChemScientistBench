# 科研结果评分

[English](README.md) · [为已有报告评分](../../docs/zh/run.md#独立评分) · [评分方法](../../docs/zh/grading.md)

每次调用执行一轮盲评。裁判先读任务、评分要求和最终报告，关键主张不清楚、相互矛盾或缺少支持时，再核对结构化结果和相应的原始计算文件。裁判不运行新计算，不给工作量或过程单独计分。

## 任务与计分

裁判使用任务包 `evaluation/` 下的以下文件：

- `scoring_rules.json`：最终结论、评分条件、权重、部分分和数值容差。
- `reference_conclusions.json`：规则对应的参考结论。
- `reference_key_points.json`：支持参考结论的关键事实，不单独计分。
- `evidence_map.json`：参考证据及其来源，供核查。

每题满分 100 分。每项得分为该项权重乘以裁判按规则判定的得分比例。40 道题在两种模式下共用 280 个 `semantic` 评分项，由裁判按证据判断。只有 `numeric` 项会自动按原单位核对数值容差。判词无效或接口故障时，该报告未评分。

## 独立评分与恢复

使用 `python -m evaluation.scoring.cli --workspace RUN_DIR` 评分。默认使用科研时冻结的任务包；`--rules` 可指定任务包目录。裁判由 `JUDGE_MODEL_NAME` 指定。

每次评分新增一轮，成功后保存为 `scores/<裁判>/round_01.json` 等文件。`scores/summary.json` 只汇总与本次发布使用相同任务包哈希的成功轮次，先计算各裁判的均分，再对裁判等权平均。中断时使用相同裁判和任务包，追加 `--resume` 恢复最近一轮或复用其判词。匿名证据在评分成功后清理。

使用 `--output-dir SCORE_DIR` 可将会话另存到工作区外，只有追加 `--publish` 才会写回任务。`--archive` 要求输出目录位于归档之外，不能与 `--publish` 同用，也不适用于 Hugging Face 上的报告压缩包。
