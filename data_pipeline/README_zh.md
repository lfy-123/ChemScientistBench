# ChemScientistBench 数据管线

[English](README.md)

[快速自检](#快速自检) · [本机安装](#本机安装) · [处理论文](#处理论文) · [合成与审核](#合成与审核) · [输出](#输出) · [环境复现](#环境复现)

将论文 PDF 和补充材料（SI）转换为**自主科研**与**方法引导**两版任务。两版共享科学问题、基础输入、参考结论和评分规则；方法引导版额外提供作者的方法与路线。两版都通过盲审后才成对发布。

数据管线可以单独使用。复制整个 `data_pipeline/` 目录并进入该目录，以下命令均从这里执行。
管线自带[任务包校验器](src/stages/stage07_task_judge/task_package.py)和[公开工具能力清单](src/core/toolbox_scope.json)，无需安装主项目、正式评估器或化学计算软件。

## 快速自检

只想确认代码和工具清单能加载时，在独立终端用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 运行以下命令。无需论文、模型密钥、GPU 或解析器。准备处理真实论文时可直接跳到[本机安装](#本机安装)。

```bash
uv sync --locked --no-dev --python 3.11
source .venv/bin/activate
bash scripts/run_pipeline.sh --help
python -c 'from src.core.toolbox_scope import research_inventory; c = research_inventory(); print(len(c["actions"]), len(c["backends"]))'
```

看到命令列表和 `81 53` 表示管线入口与公开工具清单可以加载。此检查不执行化学软件。

锁定的环境包含用于立体化学身份核验的 RDKit。可用 `csb-pipeline --help` 查看 Python 命令。启动脚本还会设置模型和解析器的默认参数。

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
export CSB_SCREENING_API_BASE_URL="https://your-provider.example/v1"
export CSB_SCREENING_API_KEY
read -rsp "Screening API key: " CSB_SCREENING_API_KEY
```

```bash
bash scripts/run_pipeline.sh run --stop-after stage05
```

查看 `runs/current/stage_05_toolbox_feasibility/candidates.jsonl`。只有通过筛选的论文才能合成；空列表不代表运行失败。相同命令可复用匹配的已完成结果，更换语料请设置新的 `RUN_DIR`。

<details>
<summary>运行参数与并发</summary>

| 参数 | 用途 |
|---|---|
| `PAPERS_DIR`、`RUN_DIR`、`STOP_AFTER` | 论文目录、输出目录、结束阶段。相对路径基于 `data_pipeline/`。默认运行到 Stage07。 |
| `SCREEN_WORKERS`、`MICROBATCH_SIZE`、`GROBID_WORKERS` | 筛选并发、每个微批次论文数、本机 GROBID 工作线程 |
| `MINERU_WORKERS`、`MINERU_BATCH_SIZE`、`MINERU_TIMEOUT` | 同时运行的解析进程数、单次解析文档数和超时秒数 |
| `CSB_SCREENING_API_BASE_URL`、`CSB_SCREENING_API_KEY` | Stage02/03/05 共用的模型服务。核对脚本中四个模型 ID 和两个回退列表；列表留空即关闭默认回退。 |
| `CSB_BUILDER_*`、`CSB_JUDGE_*` | Stage06/07 的服务、密钥、模型、推理强度与协议。默认同一服务；另设裁判地址时须提供对应密钥。 |
| `AGENT_WORKERS`、`AGENT_TIMEOUT`、`*_TOOL_CALLS` | 合成和审核线程数、每次尝试超时秒数、各阶段工具调用预算 |

</details>

## 合成与审核

Stage06/07 使用 Node.js 24.14.0 和 Codex CLI。隔离环境从 `PATH` 挂载 Node.js 可执行文件（支持 nvm），使用 `/usr` 下的系统 Python。建议在筛选论文前，先在实际运行的机器上检查环境：

```bash
node --version
PATH=/usr/local/bin:/usr/bin:/bin python3 --version
unshare --user --map-root-user --mount --pid --fork --mount-proc true
```

最后一条命令正常时无输出，退出码为 0。若提示权限不足，默认的隔离合成与审核无法启动，需要使用允许挂载私有 procfs 的 Linux 环境。可在管线目录内安装指定版本的 Codex CLI：

```bash
npm install --prefix "$PWD/.envs/codex" --no-save @openai/codex@0.165.0
export PATH="$PWD/.envs/codex/node_modules/.bin:$PATH"
codex --version
```

先核对脚本中的合成与审核模型、协议，再设置地址和密钥。两者默认共用服务；分开配置时另设 `CSB_JUDGE_BASE_URL` 和 `CSB_JUDGE_API_KEY`。

```bash
export CSB_BUILDER_BASE_URL="https://your-provider.example/v1"
export CSB_BUILDER_API_KEY
read -rsp "Builder API key: " CSB_BUILDER_API_KEY
```

如果 Responses 接口不支持回执中的 `allOf` 等约束，可使用以下设置。管线将回执格式写入模型指令，仍在本地校验完整 JSON。筛选阶段另需支持 JSON 输出的 Chat Completions 接口。

```bash
export CSB_BUILDER_CODEX_WIRE_API=responses CSB_JUDGE_CODEX_WIRE_API=responses
export CSB_BUILDER_RESPONSE_FORMAT_POLICY=none CSB_JUDGE_RESPONSE_FORMAT_POLICY=none
```

以下三种合成方式任选其一。单篇合成时，将 `--paper` 的值换成通过 Stage05 的候选 ID。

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
重跑 Stage07 时，旧发布目录保留为同级的 `release.previous-<id>/`。当前清单仅列出本轮通过审核的任务对，也可能为空。

| 文件 | 用途 |
|---|---|
| `config.snapshot.json` | 运行设置与模型角色 |
| `stage_01_document_preparation/package/papers.jsonl` | 正文和附件登记状态 |
| `stage_05_toolbox_feasibility/candidates.jsonl` | 可进入合成的候选论文 |
| `release/release_manifest.json` | 发布清单 |
| `release/tasks/autonomous_research/<paper_id>/` | 自主科研版 |
| `release/tasks/method_guided/<paper_id>/` | 方法引导版 |

只将 `agent_input/` 交给求解模型。保留私有的原始论文、SI、来源库和评审记录供复核。

<details>
<summary>各阶段的作用与筛选结果</summary>

| 阶段 | 作用 |
|---|---|
| 01 | 解析论文正文并检查补充材料是否可用。 |
| 02–03 | 识别原始研究，区分作者实际完成的计算与背景引用。 |
| 04 | 提取正文、补充材料、图表和分子结构。 |
| 05 | 依据[公开能力清单](src/core/toolbox_scope.json)检查所需方法的可行性，覆盖 81 个 Action、53 个软件与工具家族。此阶段不执行化学计算。 |
| 06 | 根据论文与补充材料构建两种模式的任务、参考结论和评分规则。 |
| 07 | 核查两版共有的科学内容，再分别盲审题面。两版都通过才会成对发布。 |

Stage05 只将 `pass_to_stage06` 的论文交给下一阶段。遇到 `defer_missing_evidence` 时，请补齐缺失的结构或计算证据；遇到 `technical_blocked` 时，请检查解析器、文件访问和服务日志。`scientific_rejection` 表示论文未通过科学筛选。

</details>

<details>
<summary>任务包结构与评分标准</summary>

```text
release/tasks/<autonomous_research 或 method_guided>/<paper_id>/
  agent_input/
    task.md
    computational_route.md   # 仅方法引导版
    submission_schema.json
    submission_guide.md
    data/inputs/system.json
  evaluation/
    reference_key_points.json
    reference_conclusions.json
    scoring_rules.json
    evidence_map.json
  task_info.json
  package_manifest.json
```

在 `package_manifest.json` 中查找 `visibility` 为 `agent` 的条目，确认 `agent_input/` 中包含必要的分子结构和实验条件。方法引导版在 `computational_route.md` 中提供研究方案。两版均只要求提交 `report/results.json` 和 `report/report.md`，报告需指向实际计算证据。来源、方案依据和审计记录单独保存在 `release/papers/<paper_id>/`。发布前由管线独立校验任务包和清单哈希。

### 评分规则

- 两种模式共用同一套评分规则。100 分全部分配给最终科学结论，计算路线和中间结果作为证据，不单独计分。
- 接受有证据支持的等价表述和替代方法。定量结论需明确物理量、单位、参照态、比较条件和容差。
- `scoring_rules.json` 中的 `reference_id` 对应 `reference_conclusions.json` 中的 `conclusion_id`。构建时在 `scientific_rubric` 中写明各项权重，在 `rules` 中列出必要条件和部分分规则。两版任务使用同一份已审核的评分表，发布时原样复制。

### 交给正式评估器

将 `release/tasks/` 下的两个模式目录合并到评估器的 `tasks/` 目录中，保持 `<模式>/<论文 ID>/` 的层级和包内文件原样。无需转换格式或重新生成清单。`release/papers/` 和 `release/validation/` 供审计留存，不交给被评估的智能体。

</details>

## 环境复现

| 文件 | 职责 |
|---|---|
| [environment.yml](environment.yml) | Python 3.11、uv、OpenJDK 21、Poppler 和安装工具。仅处理真实论文时需要这套本机环境。 |
| [pyproject.toml](pyproject.toml) | Python 依赖、命令入口和可选的 Ruff 代码检查配置。 |
| [uv.lock](uv.lock) | 锁定核心 Python 包及其间接依赖。普通安装不启用 `dev`。 |

安装脚本固定 [GROBID 0.9.0](https://github.com/grobidOrg/grobid/tree/0.9.0)、[MinerU 源码版本](https://github.com/opendatalab/MinerU/tree/79d6d8d79fb8f3ddba5cc34c07a16f0ec36f56c7)、PyTorch 2.6.0 和 torchvision 0.21.0（CUDA 12.4）。`uv.lock` 不锁定 Conda 构建、解析器的全部间接依赖、模型权重或远程服务。

## 常见问题

- Stage06 显示 `passed=0`：此阶段只生成候选任务，数量见 `stage06.provisional_constructed`。通过审核的任务以 `release/release_manifest.json` 为准。
- GROBID 未就绪：检查终端 A 的日志和本机 8070 端口；健康检查通过后再开始解析。
- 找不到模型：核对服务上的模型 ID、接口协议和脚本顶部的回退列表。不使用回退时把两个 `*_FALLBACK_MODELS` 设为空字符串。
- Stage06/07 挂载私有 procfs 失败：请在允许用户、挂载和 PID 命名空间且可挂载私有 procfs 的 Linux 主机上运行。

源码采用 [MIT License](LICENSE)。第三方组件、模型权重和论文遵循各自的使用条件。
