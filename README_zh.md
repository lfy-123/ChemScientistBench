<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<p align="center"><b>AI 智能体能像计算化学家一样开展研究吗？</b></p>

<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>

[快速开始](#快速开始) · [安装](#安装) · [运行评估](#运行评估) · [论文结果](#论文结果) · [评分与复算](#评分与复算) · [仓库结构](#仓库结构) · [缓存](#缓存管理)

ChemScientistBench 让智能体从一个科学问题出发，**设计研究方案、实际运行计算，并用证据支持结论**。40 道题目均来自科研文献。每题有两个版本，起始数据、计算预算和百分制评分标准相同，区别在于是否提供研究方案。

[![图 1c：两位登山者面对同一座山峰。自主科研模式下，智能体自行选择路线；方法引导模式下，智能体获得路线图。](assets/figure-1c.png)](assets/figure-1c.png)

**先看一道题。** 用铁催化剂对酰基硅烷进行不对称氢化，哪种构型的产物更占优势？什么决定催化周转速率？可以直接对照 T03 的两个版本：

| 模式 | 智能体需要做什么 | 查看真实题面 |
|---|---|---|
| 自主科研（AR） | 自行提出假设，选择路线、计算方法和验证方式。 | [T03 · 开放问题](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) |
| 方法引导（MG） | 检验给定路线，确定计算细节并解释证据。 | [题面](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md) · [研究方案](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) |

两种模式都不向智能体提供原论文或参考答案。[论文实验](#论文结果)中，参加两种模式的 6 个智能体在获得方法引导后平均提高 **9.21 分**。其中仅 **1.59 分**来自同一智能体在自主科研时完全没有得分的评分项。

<details>
<summary><b>评测设计</b> · 从 12,514 篇论文到 87 个候选问题，再到 40 道配对题</summary>

[![论文筛选、人工复核、公开输入和 T03 两种题面的对照](assets/task-design.png)](assets/task-design.png)

研究覆盖 18 种期刊、8 类主题：立体化学、催化活化、路径竞争、自由基与光化学及氧化还原、电子结构、结构与性质关系、激发态和响应光谱。每题有 3–13 个评分项，共 280 项。[其余 47 对任务](tasks/unchosen_tasks/)不计入主实验。

*论文图 2。九阶段流程包括已知结果的计算验证和人工审查。可选的[数据管线](data_pipeline/README.md)实现 Stage01–07，最后两步需要另行完成。*

</details>

## 快速开始

在 Bash 中克隆仓库并记录提交版本，方便复现。如果已经位于仓库根目录，只需运行最后一条命令。

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
git rev-parse HEAD
```

按目标选择入口：

| 使用目的 | 起点 | 需要模型 API 吗？ |
|---|---|---|
| 查看两种题面，检查全部 80 个任务包 | [离线预检](#离线预检) | 不需要 |
| 运行真实智能体 | [安装](#安装) → [配置接口](#运行评估) → [先跑一题](#先跑一题) | 需要 |
| 比较智能体或复现评分方案 | [论文结果](#论文结果) → [独立评分](#评分与复算) | 只有新运行或新评分需要 |
| 从论文 PDF 构建新任务 | [数据管线](data_pipeline/README.md) | 从 Stage02 起需要 |

### 离线预检

只检查任务包时，在 Linux 上使用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 创建轻量环境。前两条命令需要下载依赖，最后一条使用模拟智能体，不调用模型、不执行科学计算。**准备正式评估时可跳过这个环境，直接安装。**

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

应看到 `80 tasks | both` 和 80 条 `status=preflight_ready`，末尾会打印报告和 JSON 路径。预检能确认任务可以加载，不能证明计算软件可用或模型 API 有额度。

## 安装

### 1. 准备主机

- 使用 Linux x86-64（参考系统 Ubuntu 22.04）、Bash、Python 3.10+，选择较短且不含空格的路径。动力学环境的精确锁文件要求 CPU 支持 **x86-64-v4**。安装请预留 **120 GB** 可用空间，评估结果另计。编译最多使用 24 核。
- 每个评估任务默认分配 48 个逻辑 CPU 核、200 GiB 内存，不使用 GPU。宿主机需要允许用户、挂载和网络命名空间，支持 [gVisor](https://gvisor.dev/docs/user_guide/install/)。限制这些操作的容器无法运行参考沙箱。
- 安装 [Mamba](https://mamba.readthedocs.io/en/latest/installation/mamba-installation.html) 或 [Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html)（分别使用 2.1.0 或 25.7.0 测试），以及 [Node.js **24.14.0** 和 npm](https://nodejs.org/dist/v24.14.0/)。脚本严格检查 Node 版本。
- 安装时需访问 conda-forge、PyPI、npm、GitHub、GitLab、GNU、Ubuntu 软件源、Open MPI、Google Cloud Storage 和 Hugging Face。模型 API 另行配置。

<details>
<summary>Ubuntu 22.04：安装系统依赖</summary>

可请管理员按[系统依赖清单](scripts/environment/system-requirements.txt)安装，也可以运行：

```bash
sudo apt-get update
sudo apt-get install -y $(sed '/^# Optional GUI tools/,$d; /^#/d' scripts/environment/system-requirements.txt)
```

以上命令跳过可选的图形界面依赖。Node.js 和 Conda 环境管理器需另装。

</details>

检查主机。在 Ubuntu 上应看到 `x86-64-v4 (supported, searched)`。下面的测试只在独立命名空间内创建临时网络接口，正常时会成功退出且没有输出。

```bash
node --version
npm --version
mamba --version || conda --version
/lib64/ld-linux-x86-64.so.2 --help | grep x86-64-v4
unshare --user --map-root-user --mount --net --fork sh -ec '
  ip link set lo up
  ip link add rcb0 type dummy
  ip addr add 192.0.2.1/24 dev rcb0
  ip link set rcb0 up'
df -h .
```

### 2. 选择安装范围

**仅公开组件**：无需密钥和私有材料。首次安装时保持 `.cache/packages/` 为空；如果已放入材料，脚本也会安装这些材料。

```bash
bash scripts/setup.sh
```

**完整软件清单**：先获取 ORCA 6.1.1、Gaussian 16 C.01、VASP 6.3.2 及赝势、Multiwfn 2026.7.15 Linux noGUI ZIP。按[获取渠道、编译方法和复制命令](scripts/environment/NATIVE.md#full-setup-prepare-six-inputs)准备以下六项材料，仅保存在本机：

```text
.cache/packages/
├── orca/
├── orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run
├── gaussian/install/g16/
├── vasp/
├── potpaw54.zip
└── Multiwfn_2026.7.15_bin_Linux_noGUI.zip
```

ORCA 需同时保留整个安装目录和原始安装包。Gaussian 需包含 `g16` 和 `formchk`，VASP 需包含 `bin/{vasp_std,vasp_ncl}` 和 `testsuite/POTCARS/POTCAR.Si`。脚本不会代为接受许可或获取受限文件。

```bash
bash scripts/setup.sh --full
```

可以直接执行 `--full`，也可以先安装公开组件再补充材料。通过校验的环境会复用。[安装脚本](scripts/setup.sh)依次创建三个锁定环境、安装 gVisor 和三个智能体客户端、构建化学软件、下载 MiniLM 并生成检索索引，最后验证安装。详见[软件与权重](#软件与权重)和[手动复现](#复现三个环境)。

### 3. 调用付费模型前先验证

```bash
bash scripts/run_main40.sh --dry-run
```

**安装检查和任务预检都要看**：

| 检查 | 预期结果 |
|---|---|
| `scripts/setup.sh` | 输出 `Setup passed`，验证两种 MCP 工具发现模式和 7 项示例计算。明细在 `.cache/runtime/verification.json`。 |
| 公开安装 | 参考主机为 **44/48** 个后端可用，缺少 Gaussian、Multiwfn、ORCA 和 VASP。间接调用这些程序的工具也仍需要它们。 |
| `--full` | **48/48** 个后端、**8/8** 项注册资源通过检查。 |
| 任务预检 | **80** 条就绪记录，不调用科研模型和裁判。 |

自动评分还要求 [Linux Landlock](evaluation/scoring/sandbox.py)。用独立的 Python 进程检查，预期输出 `Landlock OK`。系统调用被禁用时请更换兼容主机，或用 `--no-score` 只开展科研。

```bash
.cache/envs/general-modern-openmpi5/bin/python -c \
  'from evaluation.scoring.sandbox import restrict; restrict([], []); print("Landlock OK")'
```

安装检查没有覆盖所有科学方法。比较实验时请记录实际可用的软件，工具出现在目录中不代表相应后端已经安装。

## 运行评估

### 4. 配置科研智能体

两种模式使用[同一个启动脚本](scripts/run_main40.sh)。可以编辑脚本顶部的参数，也可以导出同名环境变量。请替换示例模型 ID 和地址，真实密钥仅在终端输入。以下以 Codex 和支持 **Responses** 的服务为例。填写基础地址，不要在末尾加 `/responses`。[其他客户端](#智能体客户端)使用的协议不同。

```bash
export RCB_AGENT=codex
export RCB_MODEL='<research-model-id>'
export RCB_API_BASE='https://your-provider.example/v1'
read -rsp 'Research API key: ' RCB_API_KEY
export RCB_API_KEY
```

### 先跑一题

这是一次**付费的短时连通性测试**，不能用作正式分数。使用 4 核、8 GiB 内存，有效研究时间 360 秒，最多响应 22 次，其中 8 次预留给报告，不评分。实际等待时间可能更长。

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_041f30473f946119 --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

根据批次摘要定位这次运行，检查 `report/report.md`、`report/results.json` 和 `outputs/execution_jobs/`。短时运行未必能完成科学问题。若状态为 `budget_exhausted`，请提高 `--timeout-seconds` 或 `--max-turns` 后重新运行这一题，再用新完成的结果测试裁判。`--resume` 不会增加预算。正式评估时去掉短测的预算和资源限制。

### 5. 配置裁判并运行配对评估

自动评分使用独立的 **Responses** 接口配置。即便两个角色使用同一服务，也请分别配置。指定 `--no-score` 时可省略这三个变量。

```bash
export JUDGE_MODEL_NAME='<judge-model-id>'
export JUDGE_API_BASE='https://your-judge.example/v1'
read -rsp 'Judge API key: ' JUDGE_API_KEY
export JUDGE_API_KEY
```

**先验证裁判。** 将 `RUN` 替换为上一步状态为 `completed` 的单题运行目录。以下命令发起一次付费评分，不重跑科研，也不写回原成绩：

```bash
RUN='workspaces/main40/<id>/cli_runs/<batch>/<run>'
CHECK="workspaces/panels/$(basename "$RUN")/smoke"
.cache/envs/general-modern-openmpi5/bin/python -m evaluation.scoring.cli \
  --workspace "$RUN" --output-dir "$CHECK" --resume
```

确认 `$CHECK/verdict.json` 中的 `status` 为 `scored`。重复执行会复用已完成的评分；换裁判时请换新目录。正式批次仅在单题科研状态为 `completed` 时自动评分。

**启动完整评估。** 以下命令将运行两种模式，共 80 次科研运行及相应评分：

```bash
bash scripts/run_main40.sh
```

| 目标 | 追加在 `bash scripts/run_main40.sh` 后面的参数 |
|---|---|
| 只跑自主科研 / 只跑方法引导 | `--mode autonomous_research` / `--mode method_guided` |
| 一篇论文，两种模式 | `--paper-id paper_6d19b537a0030e5a` |
| 只跑一篇自主科研，不评分 | `--mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score` |
| 每个任务独立**研究**三次 | `--repeats 3` |
| 只查看参数 | `--help` |

默认在本机前台串行执行，先自主科研，再方法引导。命令行参数优先于脚本设置。除 `--resume` 外，每次调用都会创建新批次。详见[参数说明](scripts/README.md)。

### 结果位置与恢复

```text
workspaces/main40/<UTC>_<id>/
├── config.json                       # 任务、预算与裁判配置
├── .scoring/<run>/<score-id>/        # 自动评分记录与 verdict.json
└── cli_runs/<batch>/
    ├── results.json                  # 批次状态与分数
    ├── eval_report.md                # 批次摘要
    ├── .rcb_recovery/                # 私有快照与恢复状态
    └── <run>/
        ├── report/{report.md,results.json}
        ├── outputs/execution_jobs/   # 计算输入、日志和输出
        └── _score.json               # 成功发布的评分
```

恢复时指定**单次运行目录**，不要填批次目录。科研未结束时先恢复原来的 `RCB_AGENT`、`RCB_MODEL`、`RCB_API_BASE` 和 `RCB_API_KEY`。原配置启用了裁判时还要设置 `JUDGE_API_KEY`。

单独传入 `--resume`：

```bash
bash scripts/run_main40.sh --resume 'workspaces/main40/<id>/cli_runs/<batch>/<run>'
```

如果只是评分失败，恢复时会复用已完成的科研成果。未出分的任务按缺失处理，不计零分。

**保留恢复材料。** 除整个批次外，还需原地保留 `workspaces/.judge-materials/`。评分目录中的 `evidence` 和 `initial` 通过[绝对符号链接](evaluation/scoring/blind.py)指向其中的证据和会话。下文独立评分另存于 `workspaces/panels/`。恢复文件和客户端快照可能含有凭据，对外仅分享检查过的成果文件。

<details>
<summary>从一个默认批次分别计算 AR、MG 的均分及配对增益</summary>

`summary.mean_score` 会混合整个批次所有已评分的运行。以下示例适用于同一智能体、每题每种模式各发布一次成绩的完整批次。请替换实际路径。遇到缺分、重复或 ID 不配对会停止。独立评分的结果应另取[裁判组均值](#评分与复算)，不要使用原先发布的单轮成绩。

```bash
python3 - 'workspaces/main40/<id>/cli_runs/<batch>/results.json' <<'PY'
import json, statistics, sys
from pathlib import Path
batch = json.loads(Path(sys.argv[1]).read_text())
ar, mg = {}, {}
modes = {"autonomous_research": ar, "paper_reproduction": mg}
for row in batch["runs"]:
    task, score = row["task"], row["score"]
    target, paper = modes[task["task_type"]], task["paper_id"]
    if paper in target or score["total"] is None or score["maximum"] != 100:
        raise SystemExit(f"Duplicate or invalid score: {paper}")
    target[paper] = score["total"]
expected = {p.name for p in Path("tasks/autonomous_research").glob("paper_*") if p.is_dir()}
if batch["unstarted_runs"] or len(expected) != 40 or ar.keys() != expected or mg.keys() != expected:
    raise SystemExit("Expected 40 complete pairs")
print("AR", statistics.mean(ar.values()), "MG", statistics.mean(mg.values()))
print("Mean paired gain", statistics.mean(mg[p] - ar[p] for p in ar))
PY
```

</details>

## 论文结果

**来源：论文初稿 v44，图 5–6。** 分数为 40 道题的百分制均分。14 个智能体均完成自主科研，另选 6 个参加方法引导实验，选取时优先考虑自主科研得分相对较低的智能体。破折号表示未评估。比较引导效果时应使用同一组 6 个智能体。

| 智能体 | 自主科研 AR | 方法引导 MG | MG − AR |
|---|---:|---:|---:|
| Claude Opus-5.5 | **69.08** | — | — |
| GPT-6-astra | 62.29 | — | — |
| GPT-6.1-sol | 60.96 | — | — |
| DeepSeek-v4.1-flash | 51.82 | **63.16** | +11.34 |
| Qwen4-max | 51.70 | — | — |
| Qwen3.8-flash | 50.03 | 53.18 | +3.15 |
| Nex-N2.6 | 45.72 | 56.83 | +11.11 |
| MiniMax-M3 | 43.23 | — | — |
| MiniMax-M3.1-Flash | 40.89 | 50.46 | +9.57 |
| GLM-5.3 | 37.90 | — | — |
| Kimi-K3.1-pro | 34.44 | — | — |
| Gemini-3.8-flash | 30.97 | 39.02 | +8.05 |
| GLM-5.3-flash | 21.81 | 33.86 | **+12.05** |
| DeepSeek-v4-pro | 13.54 | — | — |
| **配对均值 · 6 个智能体** | **40.21** | **49.42** | **+9.21** |

- **作业完成率与科学得分。** 计算作业平均正常完成率为 82.51%，各智能体的平均科学得分却在 13.54–69.08 分之间。作业完成率与科学得分的秩相关系数仅为 0.23。
- **均分相近，擅长的问题不同。** DeepSeek-v4.1-flash 和 Qwen4-max 总均分只差 0.12 分，逐题绝对分差的平均值却达到 17.39 分。
- **总体稳定，单题仍有波动。** Nex-N2.6 三次独立运行的均分为 45.72、44.96 和 43.13。40 道题中有 19 道的最高分与最低分相差至少 20 分。

<details>
<summary>展开查看 40 道题的表现、资源用量及引导效果</summary>

[![图 5：逐题得分、资源投入与 Nex 重复实验](assets/autonomous-research.png)](assets/autonomous-research.png)

[![图 6：两种模式的配对比较与得失分拆解](assets/method-guidance.png)](assets/method-guidance.png)

</details>

## 评分与复算

[裁判](evaluation/scoring/lightweight.py)先读报告。遇到不清楚、相互矛盾或证据不足的结论，再检查结构化结果和相应的原始计算文件，不重新做计算。每项得分为该项满分乘以给分比例，受该题部分分和数值规则约束。作业数量不单独给分。

| 设置 | 论文初稿 v44 | 当前仓库 |
|---|---|---|
| 工具清单 | 94 个 Action、80 个家族 | [81 个 Action、53 个家族](chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| 整理报告 | 预留 1 小时；超额仅可用于收尾和提交 | [剩余 2 小时时提醒](chemistry_toolbox/src/research_time.py)，短任务最多按预算的一半。[原时间与响应上限仍然有效](evaluation/execution/network.py)。 |
| 评分 | 3 位裁判，各自独立评分 3 次 | 默认 1 位裁判轻量评分 1 次 |
| 主实验推理强度 | GPT-6-astra、GPT-6.1-sol 和 Claude Opus-5.5 使用 Medium | 适用的科研客户端默认 `medium`，裁判默认 `high` |

论文先计算每位裁判的三轮均分，再对三位裁判的均分取算术平均。每个智能体在每种模式下的成绩为 40 道题的等权均分。**JudgeEval** 是另一个实验：6 位裁判各对 40 份成果（8 题 × 5 个智能体）评分一次。三裁判均值与专家在 80 对同题成果中有 74 对排序一致，秩相关系数为 0.901，Qwen4-max 单独评分为 0.925。

上面的图表记录论文实验结果。当前仓库包含任务包和评分代码，**未附原实验的全部提交物和逐轮判词**。可以开展新评估、复算保存下来的成果。工具清单、模型服务及重复运行波动都会影响分数，不能把新跑的结果视为原实验的精确回放。

<details>
<summary><b>给同一份成果独立评分九次并计算裁判组均值</b></summary>

新实验建议科研阶段先加 `--no-score`，避免额外产生一次默认评分。保留任务快照与作业记录。设置 `JUDGE_API_BASE` 和 `JUDGE_API_KEY`，示例假定同一 Responses 接口支持三个模型。替换实际运行目录；若服务商使用其他模型 ID，要同时修改下面两段中的名称。在同一个终端、仓库根目录依次运行。每份报告最多发起 9 个**付费评分会话**。

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
RUN='workspaces/main40/<id>/cli_runs/<batch>/<run>'
PANEL="workspaces/panels/$(basename "$RUN")"
for judge in Qwen4-max DeepSeek-v4.1-flash GPT-6.1-sol; do
  for round in 1 2 3; do
    JUDGE_MODEL_NAME="$judge" "$PY" -m evaluation.scoring.cli \
      --workspace "$RUN" --output-dir "$PANEL/$judge/$round" --resume || break 2
  done
done
```

每个新目录对应一次独立评分。再次执行循环会复用已完成的判词、恢复中断的会话。更改裁判或配置时请使用新的 `PANEL` 路径。不加 `--publish` 会保留原分数。评分结果应保密，存放在 `RUN` 目录之外。

```bash
"$PY" - "$PANEL" "$RUN" <<'PY'
import json, statistics, sys
from pathlib import Path
panel, run = map(Path, sys.argv[1:])
meta = json.loads((run / "_meta.json").read_text())
means = []
for judge in ("Qwen4-max", "DeepSeek-v4.1-flash", "GPT-6.1-sol"):
    scores = []
    for r in ("1", "2", "3"):
        v = json.loads((panel / judge / r / "verdict.json").read_text())
        if (v["status"], v["run_id"], v["judge_model"]) != ("scored", meta["run_id"], judge):
            raise SystemExit(f"Check {judge} round {r}")
        scores.append(v["score"])
    means.append(statistics.mean(scores))
    print(judge, scores, means[-1])
print("Panel score:", statistics.mean(means))
PY
```

不要把缺失或失败的评分纳入均值。复现实验时，在评分前为每题、每种模式选定一份报告。详见[独立评分入口](evaluation/scoring/README.md)。

</details>

## 仓库结构

**按执行顺序阅读源码：** [启动入口](scripts/run_main40.py) → [评估引擎](evaluation/cli.py) → [工作区](evaluation/execution/workspace.py) → [工具箱](chemistry_toolbox/mcp/server.py) → [裁判](evaluation/scoring/service.py) → [结果汇总](evaluation/provenance/results.py)。

| 路径 | 职责 |
|---|---|
| [`tasks/`](tasks/README.md) | 87 个论文 ID × 两种模式，共 174 个任务包。`autonomous_research/` 与 `method_guided/` 提供主实验 40 对任务。日志中后者称为 `paper_reproduction`。 |
| [`scripts/`](scripts/README.md) | `setup.sh` 负责安装，`run_main40.sh` 设置默认值，`run_main40.py` 检查配对并启动评估。还包含[环境锁文件](scripts/environment/)与内部安装脚本。 |
| [`evaluation/`](evaluation/README.md) | 加载任务、调度智能体客户端与隔离工作区、记录轨迹、核查证据、评分，并提供可选 Web 界面。 |
| [`chemistry_toolbox/`](chemistry_toolbox/README.md) | [MCP 工具](chemistry_toolbox/mcp/TOOL_CATALOG.md)、Action 实现、原生软件管理、作业监管、可检索手册和科学数据。 |
| [`data_pipeline/`](data_pipeline/README.md) | 可选的本地论文处理与配对任务构建流程，环境和模型缓存独立。 |
| [`pyproject.toml`](pyproject.toml) · [`uv.lock`](uv.lock) | 框架打包和 Python 依赖解析。正式科研环境另有 Conda 与 pip 锁文件。 |
| [`assets/`](assets/) | 项目标识和首页使用的论文原图。 |
| `workspaces/` · `outputs/` | 运行记录和计算证据保存在 `workspaces/`。根目录的 `outputs/` 在评分时按需创建，用于协调裁判并发。两者均不随源码发布。 |

评估材料中的 `archive_file` 等字段是原始文献和验证计算的来源标识，不是本地路径。评分无须额外下载这些档案。

每个任务从 `agent_input/` 进入独立科研工作区。智能体通过工具箱提交计算，最后交付报告与证据。只有评估端能读取任务包 `evaluation/` 下的参考材料。**不要把整个任务包挂载到求解智能体的工作区。** 代码沿用 `researchchembench` 包名和 `RCB_` 变量前缀以兼容已有用法。

<details>
<summary>检查主实验 40 题以外的任务</summary>

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock \
  --paper-id paper_0cd74ae20ab933f3 --task-type autonomous_research --no-score --dry-run
```

</details>

## 评估协议

| 每次运行的默认设置 | 数值 |
|---|---|
| 有效研究时间 | 96 小时，取模型推理与科学计算时间段的并集，重叠部分只计一次 |
| 计算资源 | 48 个逻辑 CPU 核，204,800 MiB 内存，不使用 GPU |
| 模型响应 | 共 2,000 次，含预留给报告的 100 次 |
| 上下文 / 自动压缩 | 客户端支持时为 500,000 / 400,000 tokens |
| 长作业检查 | 单项作业实际计算满 24 小时唤醒智能体。若继续计算，从智能体重新进入等待时再计时。 |
| 等待心跳 | 没有更早更新时为 48 小时 |

24 小时检查不会终止作业，队列等待不计入这段时间。单项作业预算和研究总预算仍有效。一次评分会话可能包含多次请求。详见[启动脚本默认值](scripts/run_main40.sh)。

## 从论文构建新任务

运行已有题目时直接跳过。[数据管线指南](data_pipeline/README.md)介绍如何准备论文与补充材料，在本机运行 GROBID、MinerU，配置模型服务，完成筛选、合成和审核。Stage05 读取当前仓库的公开工具清单，不代表这些软件已经在本机安装。请先 `cd data_pipeline`，再按管线自己的说明安装。

## 软件与权重

| 组件 | 获取方式 | 用途 |
|---|---|---|
| [公开软件与科学数据](scripts/environment/NATIVE.md#automatic-components) | `setup.sh` 构建或安装 AutoMeKin、BAGEL、Critic2、OpenMolcas、Open MPI 4.1.8、打过补丁的 KinBot 和 PyFrag。GPAW 数据及 NWChem 基组随环境安装。 | 本机计算与数据 |
| [人工准备的材料](scripts/environment/NATIVE.md#full-setup-prepare-six-inputs) | 获取授权副本，放在 `.cache/packages/`，使用 `--full` 安装。 | ORCA、Gaussian、VASP 及赝势、Multiwfn |
| [MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) | [脚本](chemistry_toolbox/scripts/cache_minilm_model.py)下载 AVX2 量化 ONNX 权重和分词器，校验 SHA-256，然后为 Action 与软件手册建立索引。 | CPU 语义检索 |
| OpenFF NAGL | `openff-nagl-models` 2025.9.0 随[分子模拟环境](scripts/environment/molecular-simulation-openff/linux-64.explicit.txt)安装。 | 分配分子部分电荷 |
| 科研与裁判模型 | 填写模型 ID、API 地址和凭据。安装器不下载大语言模型权重。 | 推理与评分 |
| MinerU | 仅在构建任务时通过[数据管线安装](data_pipeline/README.md)下载解析权重。 | 可选的文档解析 |

**工具数量的区别。** 53 个家族包含原生软件和分析工具，48 个后端探测项与 [8 项注册资源](chemistry_toolbox/config/toolbox_resources.json)是另外两种统计口径。仓库不包含 CSD 数据库；需要时提供有权使用的本地 CIF。PubChem 需要联网，沙箱不提供通用网页搜索。

装好通用环境后，若只需恢复 MiniLM 和重建索引：

```bash
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/cache_minilm_model.py
```

## 复现三个环境

从仓库根目录执行以下 Bash 命令。使用 Linux x86-64、Git、Mamba 2.1.0 或 Conda 25.7.0，并确保能访问 conda-forge、PyPI 和 GitHub。动力学环境的精确锁文件包含 x86-64-v4 构建。参考安装需要支持该指令集的主机。原生及图形工具的要求见[系统依赖](scripts/environment/system-requirements.txt)。

| `.cache/envs/` 下的环境 | Python | 主要组件 | pip 依赖 |
|---|---:|---|---|
| `general-modern-openmpi5` | 3.11 | 评估框架、MCP、RDKit、量子化学、NumPy 2、OpenMPI 5 | [requirements.txt](scripts/environment/general-modern-openmpi5/requirements.txt) |
| `molecular-simulation-openff` | 3.12 | OpenFF、ACPYPE、AmberTools 24.8、OpenMM、GROMACS、PLUMED、MDAnalysis | [requirements.txt](scripts/environment/molecular-simulation-openff/requirements.txt) |
| `kinetics-legacy` | 3.11 | MPICH 4、xTB、CREST、CENSO、Pysisyphus、Sella、KinBot | [requirements.txt](scripts/environment/reaction-kinetics/requirements.txt) |

### 一键安装

`setup.sh` 已包含这一步。**仅安装三个环境**时运行：

```bash
bash chemistry_toolbox/scripts/build_environments.sh --from-lock all
```

脚本创建三个环境、应用补丁、检查依赖，并按[参考清单](scripts/environment/DEPENDENCIES.md)逐一核对 Conda 构建和 Python 包。看到 `Built 3 environment(s)` 表示成功。已有环境仅在两份清单均匹配时才复用。如明确要替换某个环境，`bash chemistry_toolbox/scripts/build_environments.sh --from-lock --recreate reaction-kinetics` 会删除并重建 `.cache/envs/kinetics-legacy`。

<details>
<summary><b>使用三份 requirements.txt 手动安装</b></summary>

在同一个 Bash 终端依次执行，使用 Conda 时将 `mamba` 换为 `conda`。先通过显式锁文件安装 Python、编译库和科学程序，再用 `--no-deps` 安装其余固定版本，避免 pip 替换 Conda 包。框架的 `-e .` 要求在仓库根目录执行。

```bash
mkdir -p .cache/{downloads,tmp}
export PYTHONNOUSERSITE=1 TMPDIR="$PWD/.cache/tmp"
export CONDA_PKGS_DIRS="$PWD/.cache/downloads/conda" PIP_CACHE_DIR="$PWD/.cache/downloads/pip"
spec="$PWD/scripts/environment"
scripts="$PWD/chemistry_toolbox/scripts"
general="$PWD/.cache/envs/general-modern-openmpi5"
md="$PWD/.cache/envs/molecular-simulation-openff"
kin="$PWD/.cache/envs/kinetics-legacy"

# 1. Framework and general chemistry
mamba create -y -p "$general" --file "$spec/general-modern-openmpi5/linux-64.explicit.txt"
"$general/bin/python" -m pip install --no-deps -r "$spec/general-modern-openmpi5/requirements.txt"

# 2. Molecular simulation
mamba create -y -p "$md" --file "$spec/molecular-simulation-openff/linux-64.explicit.txt"
"$md/bin/python" -m pip install --no-deps -r "$spec/molecular-simulation-openff/requirements.txt"

# 3. Kinetics (the source directory and installed prefix have different names)
mamba create -y -p "$kin" --file "$spec/reaction-kinetics/linux-64.explicit.txt"
"$kin/bin/python" -m pip install --no-deps -r "$spec/reaction-kinetics/requirements.txt"
"$kin/bin/python" "$scripts/patch_pysisyphus.py"
bash "$scripts/install_patched_kinbot.sh" "$kin"
install -m 0755 "$PWD/chemistry_toolbox/environment/shims/censo" "$kin/bin/censo"
```

核对环境。每次运行校验脚本都应输出两行 `records match`。

```bash
"$general/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/general-modern-openmpi5"
"$md/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/molecular-simulation-openff"
"$kin/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/reaction-kinetics"
"$general/bin/python" -m pip check
"$kin/bin/python" -m pip check
"$md/bin/python" -c 'from openbabel import openbabel as ob; ob.OBMol()'
PATH="$md/bin:$PATH" "$md/bin/acpype" -h >/dev/null
```

分子模拟环境单独运行 `"$md/bin/python" -m pip check` 会报告 ACPYPE 2023.10.27 缺少 `openbabel-wheel`。此处已由 Conda 提供 Open Babel；只有在上述绑定和 CLI 检查都成功后才接受这一条提示。不要重复安装另一套绑定。

仅在独立的兼容性实验中，可在空环境目录运行 `bash chemistry_toolbox/scripts/build_environments.sh all`，按各自的 `environment.yml` 和 `requirements.in` 重新求解。构建和版本可能变化，`setup.sh` 强制比对锁文件，无法接着安装不一致的构建。详见[环境说明](scripts/environment/README.md)。

</details>

按锁文件完成三个环境的安装后，请运行 `bash scripts/setup.sh` 校验并补齐其余组件。若已备好全部材料则加 `--full`。无需额外的本地配置文件。

## 智能体客户端

前两个客户端使用 [npm 锁文件](scripts/environment/harnesses/)安装，Antigravity 使用 SHA-256 校验下载包。仓库不分发客户端二进制文件。裁判使用 Codex CLI 0.165.0。`--effort` 控制 Codex、Claude Code 和 Antigravity。

| `RCB_AGENT` | 客户端 | 版本 | 科研端协议 |
|---|---|---|---|
| `codex` | Codex CLI | 0.165.0 | Responses API |
| `claude` | Claude Code | 2.1.312 | Anthropic Messages |
| `antigravity` | Antigravity CLI (`agy`) | 1.5.0 | Gemini 兼容接口 |

论文中的所有 Gemini 模型均使用 Antigravity CLI 1.5.0（`RCB_AGENT=antigravity`）运行。

请填写服务基础地址，末尾不要加 `/messages` 或 `:generateContent` 等具体操作。启动器保留 Codex 的基础路径，对 Claude Code 和 Antigravity 则自动去掉末尾的 `/v1`。

<details>
<summary>单独安装或检查客户端</summary>

```bash
bash scripts/_support/install_harnesses.sh
.cache/harness/codex-0.165.0/node_modules/.bin/codex --version
.cache/harness/claude-2.1.312/node_modules/.bin/claude --version
.cache/harness/antigravity-1.5.0/bin/agy --version
```

</details>

## 缓存管理

根目录的 `.cache/` 包含**正式安装环境**，不要整体删除。Git 会忽略这个目录。新用户只需源码和自行取得的授权材料，无需复制其他机器的缓存。参考主机全新安装完整版后约占 **94 GiB**，已计入六项安装材料和下载缓存，未计入科研结果。编译和评估需额外空间。

| `.cache/` 下的路径 | 内容与处理方式 |
|---|---|
| `envs/` | 三个已安装的 Conda 环境。请保留原路径；仓库迁移时按锁文件重建。 |
| `harness/` | 三个已安装的客户端，可用 `bash scripts/_support/install_harnesses.sh` 恢复。 |
| `software/` | [受管理的软件目录](chemistry_toolbox/software_management/README.md)，包括 `installations/`、`shared/`（gVisor、MPI、科学数据）、`state/`、`receipts/` 和内部归档。请保留。 |
| `packages/` | 六项私有安装材料，应另行备份。**不要**放入 `software/packages/`。 |
| `models/` | `all-MiniLM-L6-v2/{model.onnx,tokenizer.json}`，可用[权重命令](#软件与权重)恢复。 |
| `runtime/` | 语义索引、客户端状态、`build-*.log` 和 `verification.json`。建议随实验保存验证记录。 |
| `downloads/` | Conda、pip、npm 及源码下载缓存，可供重建复用。空闲时通过相应包管理器清理不再使用的包。 |
| `tmp/` | 安装、作业及检查的临时目录，脚本会自动创建。可能含 MPI 会话、锁和 `.rcb_recovery/` 恢复材料。仅在相关进程退出且无需恢复后清理。 |
| `*.sock` | 进程通信套接字，不是安装材料。不要删除活动套接字。 |

可选数据管线在 `data_pipeline/` 下单独使用 `.envs/`、`third_party/` 和 `.model_cache/`。前述轻量预检另建可选环境 `.cache/preflight/` 和运行记录。[自定义环境和软件路径](scripts/environment/README.md)在安装与运行时要保持一致。

## 常见问题

| 现象 | 检查方法 |
|---|---|
| 编译失败或耗时很长 | 查看 `.cache/runtime/build-<name>.log`。OpenMolcas 还需从 GitLab 下载 Libxc。修复后重试安装；环境不匹配时参考[定向重建](#复现三个环境)。 |
| 沙箱无法启动 | 检查 `unshare`、`ip`、`taskset` 和主机对 gVisor 的支持。离线预检不会启动沙箱。 |
| 找不到计算软件 | 检查 `verification.json` 和[所需材料](scripts/environment/NATIVE.md)，调用 `list_software` 时指定 `available_only=true`。 |
| API 报错 | 分别核对科研端和裁判端的基础地址、模型 ID、客户端协议与额度，保留运行目录以便恢复。 |

<details>
<summary>不重新安装，单独复查软件和资源</summary>

最后一条会验证**完整安装**所需资源，包括归档及各赝势变体的哈希值。仅安装公开组件时跳过它。

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
"$PY" chemistry_toolbox/scripts/verify_toolbox.py --smoke --no-write
"$PY" chemistry_toolbox/scripts/configure_toolbox_resources.py --verify-only --no-write
```

</details>

## 许可

评测代码采用 [MIT License](LICENSE)。第三方软件、数据、模型和厂商安装包遵循各自许可。报告结果时请记录代码版本、任务 ID、模式、模型与客户端版本、推理强度、预算、工具清单哈希、可用后端及裁判设置。
