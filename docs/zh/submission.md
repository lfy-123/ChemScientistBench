# 如何申请加入排行榜

[English](../submission.md) · [提交页面](https://lfy-123.github.io/ChemScientistBench/zh/submit.html) · [运行评测](run.md)

提交一个模型的评测成绩，申请加入官网排行榜。先在官网校验 `results.json`，创建 GitHub Issue 时一并提供附件或 Hugging Face 链接。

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
| `submission.zip` | 完整包。用于 Hugging Face；若未生成 `upload/`，也可直接作为 GitHub 附件。含同一份 JSON、报告正文、结构化结果、精选分子构型、工具时间线、逐轮评分和可用的分项理由，不含原始计算目录。 |
| `results.xlsx` | 供本地查看。安装了 `openpyxl` 时才会生成，无需提交。 |

网站从结构化报告读取研究决策和定量结果。工具会在体积限制内从报告引用的 XYZ 文件选取最多 100 帧构型；安装 Pillow 后还可从引用的 PNG 或 JPEG 提取最多 3 张缩略图。时间线保留可用的计算设置、作业关联和状态，不打包完整请求或程序输出。提交前请检查包内内容是否适合公开。

试用时可去掉 `--strict` 并使用另一个输出目录。只导出分数用 `--scores-only`，若需复用当前格式的可信草稿中同一批运行的证据可用 `--reuse-evidence previous/submission.zip`。这两种方式均只生成草稿。

## 4. 申请在官网排行榜展示成绩

1. 打开[提交页](https://lfy-123.github.io/ChemScientistBench/zh/submit.html)，选择刚导出的 `results.json`。浏览器会在本地校验评分。核对模型、框架、模式、推理强度和分数，填写榜单显示名。
2. 选择「GitHub 附件」或「Hugging Face 链接」。如选链接，先填写公开文件地址。点击「前往 GitHub 确认」，登录后核对预填的成绩与 **Results SHA-256**。若内容为空，登录后从官网重新打开表单。
3. 核对预填的公开链接，或按官网列出的文件名上传同一次导出的所有附件，不要改名、解压或编辑。包内已包含同一份 `results.json`。申请和附件均会公开，确认报告可以分享并等所有附件上传完成后，再点击「创建」。
4. 保留 Issue 地址以跟踪申请。审核通过后，成绩将显示在[官网排行榜](https://lfy-123.github.io/ChemScientistBench/zh/leaderboard.html)。

### 大小限制和审核验证

完整包通过 **Hugging Face 链接最多 512 MB**，通过 **GitHub 附件最多 96 MB**（1 MB = 1,000,000 字节）。GitHub 对 [单个 ZIP 附件](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema#upload)的上限为 25 MB。官网在本地读取 `results.json`（最多 16 MiB），自动选择对应的 GitHub 表单。

| 完整 ZIP 大小 | 同一个 Issue 需要附上的文件 |
|---|---|
| 不超过 25 MB | `submission.zip` 或 Hugging Face 公开链接。 |
| 大于 25 MB，且不超过 96 MB | 填写 Hugging Face 链接，或上传 `upload/` 下从 `submission-01.zip` 开始的全部 2 至 4 个分卷。 |
| 大于 96 MB，且不超过 512 MB | 使用 Hugging Face 公开文件链接。 |
| 超过 512 MB | 停止导出。检查原始报告是否内嵌大文件，不要提交不完整的结果。 |

**Hugging Face 链接（整包不超过 512 MB 均可选）：** 上传输出目录内完整的 `submission.zip`，不要上传分卷。填写公开文件页或下载地址，例如 `https://huggingface.co/datasets/OWNER/REPO/resolve/main/submission.zip`。可用提交版本号替换 `main` 来固定文件版本。网页只检查地址格式，请退出登录后确认无需授权或令牌即可下载。

**审核者：** 下载链接中的完整 ZIP，或将该申请的全部附件下载到同一个空目录，保留原始文件名。在仓库根目录执行下方命令，将路径换成单个完整 ZIP 或第一个分卷的路径，填写 Issue 中的 **Results SHA-256**。工具会在临时目录自动合并分卷、核验文件并复算全部 360 次评分。缺卷、混卷或损坏都会阻止导入。

```bash
# 单附件或从 Hugging Face 下载的完整包
bash scripts/submission.sh verify path/to/submission.zip --results-sha256 "<Results SHA-256>"

# 分卷：只需指定首卷
bash scripts/submission.sh verify path/to/submission-01.zip --results-sha256 "<Results SHA-256>"
```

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
