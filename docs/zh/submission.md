# 如何申请加入排行榜

[English](../submission.md) · [提交页面](https://lfy-123.github.io/ChemScientistBench/zh/submit.html) · [运行评测](run.md)

发起申请只需导出的 `results.json`、榜单显示名称和 GitHub 账号。配套的 `submission.zip` 先保留在本地，审核时再交给维护者。评分齐全时，打包无需配置 API、另下工具包或注册文件托管账号。

## 1. 选择一组实验

使用[运行评测时的环境](setup.md)，在仓库根目录的同一个 Bash 终端内依次执行。若旧版仓库缺少[整理脚本](../../scripts/submission.sh)，先更新仓库。解释器选择不正确时，将 `CSB_SUBMISSION_PYTHON` 设为评测环境的 Python 可执行文件路径。

将示例路径替换为**存放各题运行文件夹的上一级目录**。自主科研用 `MODE=ar`，方法引导用 `MODE=mg`。切换模式时重新执行整段命令，让输出路径也随之更新。

```bash
RUNS="workspaces/claude_deepseek-v4.1-flash"
MODE=ar
OUT="submissions/$MODE"
bash scripts/submission.sh check --workspace "$RUNS" --mode "$MODE"
```

输出依次显示题号、三位裁判的评分次数、原始参考分、重新计算的分数、裁判间标准差、运行状态和运行 ID。确认 T01 至 T40 各出现一次，每题都显示 `3/3 3/3 3/3`，末尾显示 `Ready for evidence checks`。如果全部符合，直接跳到第 3 步。

## 2. 仅在缺少评分时补评

```bash
bash scripts/submission.sh score --workspace "$RUNS" --mode "$MODE" --dry-run
```

这条命令只列出符合条件的运行还缺哪位裁判的哪一轮，不会调用模型。科研任务未结束或缺少报告时请先解决运行问题。检查被排除的历史评分及原因。即使提示 `0 missing rounds`，仍需核对是否集齐 40 题。

只需为缺少评分的裁判配置 API 基地址和密钥，可使用以下环境变量，或填写脚本私有副本中的对应字段并用该副本执行补评。请勿将密钥提交到 Git、Issue 或证据包。

| 裁判 | 正式评测模型 | 基地址变量 | 密钥变量 |
|---|---|---|---|
| GPT | `gpt-6.1-sol` | `CSB_JUDGE_GPT_API_URL` | `CSB_JUDGE_GPT_API_KEY` |
| DeepSeek | `deepseek-v4.1-flash` | `CSB_JUDGE_DEEPSEEK_API_URL` | `CSB_JUDGE_DEEPSEEK_API_KEY` |
| Qwen | `qwen4-max` | `CSB_JUDGE_QWEN_API_URL` | `CSB_JUDGE_QWEN_API_KEY` |

下面只有不带 `--dry-run` 的 `score` 会调用裁判并产生费用。示例最多并行 3 轮，改用 `--workers 1` 即可串行执行。

```bash
bash scripts/submission.sh score --workspace "$RUNS" --mode "$MODE" --workers 3
bash scripts/submission.sh check --workspace "$RUNS" --mode "$MODE"
```

每位裁判按顺序取前三次有效评分。工具核对冻结的任务快照和原始报告，排除无效或重复的记录。补评结果单独存放在 `.cache/submission-grading/`，再次运行会复用已成功的轮次，不覆盖原始评分。更换裁判模型后只能导出草稿。

## 3. 打包并核验

请选择运行目录之外的**新目录**作为输出位置。以下命令只在本地运行，不调用裁判，也不上传文件。

```bash
bash scripts/submission.sh package --workspace "$RUNS" --mode "$MODE" --strict --output "$OUT"
bash scripts/submission.sh verify "$OUT/submission.zip"
```

确认核验输出含 `ready_for_review`、40 道题和 360 次评分。输出目录内的文件用途如下：

| 文件 | 用途 |
|---|---|
| `results.json` | 在网页选择这个文件。每道题运行目录和 `report/` 下的同名文件均不能用于提交。 |
| `submission.zip` | 留存备审。含相同的 JSON、报告、工具调用轨迹、计算文件、裁判原始评分和文件校验清单。 |
| `results.xlsx` | 供本地查看。安装了 `openpyxl` 时才会生成，无需提交。 |

试用时可去掉 `--strict` 并使用另一个输出目录。只导出分数用 `--scores-only`，若需复用可信完整草稿中同一批运行的证据可用 `--reuse-evidence previous/submission.zip`。这两种方式均只生成草稿。

## 4. 发起申请

1. 打开[官网提交页](https://lfy-123.github.io/ChemScientistBench/zh/submit.html)，将导出的 `results.json` 拖入文件区。若在远程服务器评测，只需把这个小文件传到浏览器所在的电脑。
2. 核对模型、运行框架、模式、推理强度、均分与平均标准差，填写榜单显示名称。机构、项目地址和证据链接均可留空，无需注册 Hugging Face。
3. 点击「前往 GitHub 确认」，登录后查看公开草稿。逐题成绩表和原始 JSON 的 SHA-256 校验值会自动填入。网页只带入摘要与所填信息，不会上传原始 JSON 或 ZIP。
4. 点击「创建」，保留 Issue 地址和原始导出文件。只打开草稿而没有创建 Issue，维护者不会收到申请。
5. 审核时，在 Issue 中与维护者商定交付方式，再提供配套的完整 ZIP。如果已有公开下载链接，也可在申请时直接填写。分享前先检查文件中的私人信息，不要分享密钥、缓存或整个工作目录。

审核时，将下方占位符替换成 Issue 中的 **Results SHA-256**。工具会比对成绩文件、核验包内文件并根据原始评分复算：

```bash
bash scripts/submission.sh verify "$OUT/submission.zip" --results-sha256 "<Results SHA-256>"
```

维护者还会检查证据来源、运行条件和资源预算。只有审核通过才会上榜。

## 常见问题

| 提示 | 解决方法 |
|---|---|
| `No AR or MG workspaces found` | 检查模式和路径。请选择 `AR-…` 或 `MG-…` 文件夹的上一级目录。 |
| `duplicate task` | 对同一次重复实验中的每个运行分别传入一个 `--run RUN_ID`。检查、补评、打包时使用同一组选择，不混合重复实验或逐题挑最高分。 |
| `mixed models, modes, effort or budgets` | 使用同一模型、运行框架、模式、推理强度和资源预算。 |
| `not_finished` 或 `active_jobs` | [恢复运行](run.md#结果位置与恢复)或等待任务结束。正常完成和预算耗尽的运行都需要有效报告。 |
| 任务版本过旧或证据缺失 | 使用当前版本的任务包和配套原始证据，不得将旧成绩套用到新任务。 |
| `Choose a new directory` | 改用新的输出路径，如 `OUT=submissions/ar-2`，再执行第 3 步。 |

**计分方式。** 每题先对每位裁判的三次评分取平均，再对三位裁判的均分计算平均分和样本标准差。榜单均分和平均标准差分别为 40 个逐题均分和 40 个逐题标准差的算术平均。缺分不作零分处理。
