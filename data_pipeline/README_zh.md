# ChemScientistBench 数据管线

[English](README.md) · [中文指南](../docs/zh/README.md)

[快速自检](#快速自检) · [本机安装](#本机安装) · [处理论文](#处理论文) · [合成与审核](#合成与审核) · [输出](#输出) · [环境复现](#环境复现)

将论文 PDF 和补充材料（SI）转换为**自主科研**与**方法引导**两版任务。两版共享科学问题、基础输入、参考结论和评分规则；方法引导版额外提供作者的方法与路线。两版都通过盲审后才成对发布。

运行现有的 40 道题请看[评估指南](../docs/zh/run.md)。构建新任务需要完整仓库，Stage05 会读取同级的[化学工具箱](../chemistry_toolbox/)。先从仓库根目录进入数据管线目录：

```bash
cd data_pipeline
```

## 快速自检

只想确认代码和工具清单能加载时，在独立终端用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 运行以下命令。无需论文、模型密钥、GPU 或解析器。准备处理真实论文时可直接跳到[本机安装](#本机安装)。

```bash
uv sync --locked --no-dev --python 3.11
source .venv/bin/activate
bash scripts/run_pipeline.sh --help
python -c 'from src.core.toolbox_scope import research_inventory; c = research_inventory(); print(len(c["actions"]), len(c["backends"]))'
```

看到命令列表和 `81 53` 表示管线入口与公开工具清单可以加载。此检查不执行化学软件。

## 本机安装

在 Linux 上使用 Conda 和 Bash，仓库路径不要包含空格。以下步骤使用一个专用环境，首次安装需要联网。请在未激活上面 `.venv` 的终端执行。

```bash
conda env create --prefix "$PWD/.envs/pipeline" -f environment.yml
conda activate "$PWD/.envs/pipeline"
bash scripts/run_pipeline.sh setup
```

只运行 Stage01 时，将最后一条换为 `bash scripts/run_pipeline.sh setup grobid`，跳过 PyTorch、MinerU 和权重下载。之后需要深度解析时可在同一环境运行完整的 `setup`。

**终端 A**：在 `data_pipeline/` 下启动本地 GROBID，保持前台运行。

```bash
conda activate "$PWD/.envs/pipeline"
bash scripts/run_pipeline.sh grobid
```

**终端 B**：进入 `data_pipeline/`，检查服务。`curl` 应返回 `true`；只装 GROBID 时跳过最后两条。

```bash
conda activate "$PWD/.envs/pipeline"
curl --noproxy 127.0.0.1 -fsS http://127.0.0.1:8070/api/isalive
mineru --version
python -c 'import torch; print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")'
```

Stage04 使用本地 MinerU `pipeline` 后端，默认一个解析进程。可用 `CUDA_VISIBLE_DEVICES=0` 指定显卡。源码保存在 `third_party/`，模型路径写入 `.model_cache/mineru/mineru.json`。移动安装目录后应重新安装并检查权重路径。

## 处理论文

把一篇可读取的 PDF 放入 `datasets/papers/`。以下示例中的文件名请替换为本机路径。

```bash
mkdir -p datasets/papers
cp /path/to/article.pdf datasets/papers/
bash scripts/run_pipeline.sh run --stop-after stage01
head -n 1 runs/current/stage_01_document_preparation/package/papers.jsonl
```

Stage01 不调用语言模型。单个 PDF 默认使用 `paper_` 加文件 SHA-256 前 16 位作为 ID。检查输出的 `paper_id` 和 `package_status`。默认不联网查询 SI；缺附件时 `main_only_si_unresolved` 表示尚未确认，不能推断原论文没有 SI。

<details>
<summary>正文附带 SI 时的目录与 paper.json 示例</summary>

每篇论文单独建目录，同一份正文只放一处。

```text
datasets/papers/
└── paper_0123456789abcdef/
    ├── paper.json
    ├── main.pdf
    └── si.pdf
```

`paper.json` 描述这篇论文和附件，不是运行配置。使用唯一的 16 位小写十六进制 ID，所有附件均列出，路径相对于论文目录，不得越出该目录。

```json
{
  "paper_id": "paper_0123456789abcdef",
  "main_document": {
    "relative_path": "main.pdf",
    "document_role": "main_paper"
  },
  "supplementary_documents": [
    {
      "relative_path": "si.pdf",
      "document_role": "supplementary"
    }
  ]
}
```

</details>

### 筛选至 Stage05

直接编辑 [run_pipeline.sh](scripts/run_pipeline.sh) 顶部的默认值，或用同名环境变量覆盖。真实密钥只在终端中设置。模型名需与自己的服务匹配；使用外部服务会将相应论文内容传给该服务。

```bash
export RCB_NEW_API_BASE_URL="https://your-provider.example/v1"
export RCB_NEW_API_KEY
read -rsp "Screening API key: " RCB_NEW_API_KEY
```

```bash
bash scripts/run_pipeline.sh run --stop-after stage05
```

查看 `runs/current/stage_05_mechanism_feasibility/candidates.jsonl`。只有通过筛选的论文才能合成；空列表不代表运行失败。相同命令可复用匹配的已完成结果，更换语料请设置新的 `RUN_DIR`。

<details>
<summary>运行参数与并发</summary>

| 参数 | 用途 |
|---|---|
| `PAPERS_DIR`、`RUN_DIR`、`STOP_AFTER` | 论文目录、输出目录、结束阶段。相对路径基于 `data_pipeline/`。默认运行到 Stage07。 |
| `SCREEN_WORKERS`、`MICROBATCH_SIZE`、`GROBID_WORKERS` | 筛选并发、每个微批次论文数、本机 GROBID 工作线程 |
| `MINERU_WORKERS`、`MINERU_BATCH_SIZE`、`MINERU_TIMEOUT` | 同时运行的解析进程数、单次解析文档数和超时秒数 |
| `RCB_NEW_API_BASE_URL`、`RCB_NEW_API_KEY` | Stage02/03/05 共用的模型服务。核对脚本中四个模型 ID 和两个回退列表；列表留空即关闭默认回退。 |
| `RCB_BUILDER_*`、`RCB_JUDGE_*` | Stage06/07 的服务、密钥、模型、推理强度与协议。默认同一服务；另设裁判地址时须提供对应密钥。 |
| `AGENT_WORKERS`、`AGENT_TIMEOUT`、`*_TOOL_CALLS` | 合成和审核线程数、每次尝试超时秒数、各阶段工具调用预算 |

</details>

## 合成与审核

Stage06/07 需要 Node.js 24.14.0、可从 `PATH` 调用的 Codex CLI 和支持私有 procfs 的 Linux 命名空间。使用主项目的 [CLI 安装说明](../docs/zh/software.md#智能体客户端) 或只安装仓库锁定的 Codex CLI：

```bash
npm ci --prefix ../scripts/environment/harnesses/codex-0.165.0
export PATH="$PWD/../scripts/environment/harnesses/codex-0.165.0/node_modules/.bin:$PATH"
codex --version
```

如果主项目已装好 CLI，改为 `export PATH="$PWD/../.cache/harness/codex-0.165.0/node_modules/.bin:$PATH"` 即可。隔离进程只看到系统的 `/usr`，请确认 `/usr/bin` 或 `/usr/local/bin` 中有可用的 Node.js 和 Python 3。先核对脚本中的合成与审核模型、协议，再设置地址和密钥。两者默认共用服务；分开配置时另设 `RCB_JUDGE_BASE_URL` 和 `RCB_JUDGE_API_KEY`。

```bash
export RCB_BUILDER_BASE_URL="https://your-provider.example/v1"
export RCB_BUILDER_API_KEY
read -rsp "Builder API key: " RCB_BUILDER_API_KEY
```

```bash
mkdir -p .local
```

**首次合成前**，创建 `.local/stage0607_exclusions.md`，列出已用于合成的论文 ID。以下是新项目的格式示例，只有一个虚构 ID；已有项目须改成真实名单，更新去重总数与连续编号。清单必须非空，缺失、重复或计数不符会停止提交。该清单由使用者维护，不是并发锁。

```markdown
去重后共 **1 个 paper_id**。

| 编号 | paper_id |
| ---: | --- |
| 1 | paper_0000000000000000 |
```

保存清单后，以下三种合成方式任选其一。单篇合成只需把命令中 `--paper` 的值换成通过 Stage05 的候选 ID，候选 ID 不得出现在排除名单中。

```bash
# 从本地论文运行到 STOP_AFTER（默认 Stage07）
bash scripts/run_pipeline.sh
```

```bash
# 对已筛选的一篇论文执行 Stage06/07
bash scripts/run_pipeline.sh run-stage06-07 --source-run runs/current \
  --paper paper_0123456789abcdef --output runs/synthesis-one
```

```bash
# 从合格候选中抽样 10 篇，并行执行两篇；恢复时保持来源、输出和抽样参数一致
bash scripts/run_pipeline.sh batch --source-run runs/current \
  --output-root runs/synthesis-batch --limit 10 --random-seed 42 --max-parallel 2
```

批处理逐篇保存到 `runs/synthesis-batch/papers/<paper_id>/`。重复 `--paper` 可指定多篇。技术性发布失败时，使用 `bash scripts/run_pipeline.sh recover --source-run runs/synthesis-batch --output runs/recovered` 重新验证已保存的批准回执，不调用模型、不覆盖科学拒绝。

<details>
<summary>分批筛选与断点恢复</summary>

大规模语料可从第一次运行起使用 `resume`，它使用独立的运行目录，覆盖 Stage01–05。以下先生成计划，再实际运行：

```bash
bash scripts/run_pipeline.sh resume --run-root runs/batch --total 10 --batch-size 5 --dry-run
bash scripts/run_pipeline.sh resume --run-root runs/batch --total 10 --batch-size 5
```

`--total` 是累计论文数，不能超过可用论文数。中断时重复第二条命令；增大总数会追加批次。每个批次保留已选论文和运行设置，合成时将 `--source-run` 指向单个批次，如 `runs/batch/batches/batch-0001`。不要改写原始输入和运行快照。

</details>

## 输出

以默认的 `run` 为例，以下路径均相对于 `runs/current/`。单篇或批量合成时，在对应的输出目录中查找 `release/`。

| 文件 | 用途 |
|---|---|
| `config.snapshot.json` | 运行设置与模型角色 |
| `stage_01_document_preparation/package/papers.jsonl` | 正文和附件登记状态 |
| `stage_05_mechanism_feasibility/candidates.jsonl` | 可进入合成的候选论文 |
| `release/release_manifest.json` | 发布清单 |
| `release/tasks/autonomous_research/<paper_id>/` | 自主科研版 |
| `release/tasks/paper_reproduction/<paper_id>/` | 方法引导版，对应主项目的 `method_guided` |

只将 `agent_input/` 交给求解模型。保留私有的原始论文、SI、来源库和评审记录供复核。

<details>
<summary>各阶段的作用与筛选结果</summary>

| 阶段 | 作用 |
|---|---|
| 01 | 解析论文正文并检查补充材料是否可用。 |
| 02–03 | 识别原始研究，区分作者实际完成的计算与背景引用。 |
| 04 | 提取正文、补充材料、图表和分子结构。 |
| 05 | 核查计算结果和必要证据，判断[工具箱](../chemistry_toolbox/config/public_toolbox_manifest_v2.json)能否支持相关方法。实际运行前请另行[检查本机软件和授权](../docs/zh/software.md)。 |
| 06 | 根据论文与补充材料构建两种模式的任务、参考结论和评分规则。 |
| 07 | 核查两版共有的科学内容，再分别盲审题面。两版都通过才会成对发布。 |

Stage05 只将 `pass_to_stage06` 的论文交给下一阶段。遇到 `defer_missing_evidence` 时，请补齐缺失的结构或计算证据；遇到 `technical_blocked` 时，请检查解析器、文件访问和服务日志。`scientific_rejection` 表示论文未通过科学筛选。

</details>

<details>
<summary>任务包结构与评分标准</summary>

```text
release/tasks/<autonomous_research 或 paper_reproduction>/<paper_id>/
  agent_input/
    task.md
    submission_schema.json
    submission_guide.md
    data/inputs/system.json
  evaluation/
    research_contract.json
    task_definition.json       # 可选；题面变更及来源记录
    reference_key_points.json
    reference_conclusions.json
    scoring_rules.json
    evidence_map.json
    critical_failures.json
    reproduction_protocol.json  # 方法引导方案的来源记录
  task_info.json
  paper_route.md
  package_manifest.json
```

在 `package_manifest.json` 中查找 `visibility` 为 `agent` 的条目，确认 `agent_input/` 中包含必要的分子结构和实验条件。方法引导版还应包含研究方案。

### 评分规则

- 两种模式共用同一套评分规则。100 分全部分配给最终科学结论，计算路线和中间结果作为证据，不单独计分。
- 接受有证据支持的等价表述和替代方法。定量结论需明确物理量、单位、参照态、比较条件和容差。
- `scoring_rules.json` 中的 `reference_id` 对应 `reference_conclusions.json` 中的 `conclusion_id`。导出的 `scientific_rubric` 列出各项权重，`rules` 保留部分分规则。若已有评分表与结论或权重冲突，导出会停止。

[查看评分示例](../docs/zh/tasks.md#t03-如何评分) · [评估端如何计分](../evaluation/scoring/README_zh.md)

</details>

## 环境复现

| 文件 | 职责 |
|---|---|
| [environment.yml](environment.yml) | Python 3.11、uv、OpenJDK 21、Poppler 和安装工具。仅处理真实论文时需要这套本机环境。 |
| [pyproject.toml](pyproject.toml) | Python 依赖、命令入口和可选的 Ruff 代码检查配置。 |
| [uv.lock](uv.lock) | 锁定核心 Python 包及其间接依赖。普通安装不启用 `dev`。 |

安装脚本固定 [GROBID 0.9.0](https://github.com/grobidOrg/grobid/tree/0.9.0)、[MinerU 源码版本](https://github.com/opendatalab/MinerU/tree/79d6d8d79fb8f3ddba5cc34c07a16f0ec36f56c7)、PyTorch 2.6.0 和 torchvision 0.21.0（CUDA 12.4）。`uv.lock` 不锁定 Conda 构建、解析器的全部间接依赖、模型权重或远程服务。

## 常见问题

- GROBID 未就绪：检查终端 A 的日志和本机 8070 端口；健康检查通过后再开始解析。
- 找不到模型：核对服务上的模型 ID、接口协议和脚本顶部的回退列表。不使用回退时把两个 `*_FALLBACK_MODELS` 设为空字符串。
- Stage06/07 挂载私有 procfs 失败：请在允许用户、挂载和 PID 命名空间且可挂载私有 procfs 的 Linux 主机上运行。

源码采用 [MIT License](LICENSE)。第三方组件、模型权重和论文遵循各自的使用条件。
