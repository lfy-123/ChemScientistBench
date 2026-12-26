# ChemScientistBench 数据管线

[快速自检](#快速自检) · [本机安装](#本机安装) · [处理论文](#处理论文) · [合成与审核](#合成与审核) · [输出](#输出) · [环境复现](#环境复现)

将论文 PDF 和补充材料（SI）转换为**自主科研**与**方法引导**两版任务。两版共享科学问题、基础输入、参考结论和评分规则；方法引导版额外提供作者的方法与路线。两版都通过盲审后才成对发布。

**仅运行已有的 40 篇任务？** 请直接使用[主项目](../README.md)。构建新任务时请保留完整仓库，Stage05 会读取同级的 [chemistry_toolbox](../chemistry_toolbox/)。以下命令从仓库根目录进入管线后执行：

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
read -rsp "Screening API key: " RCB_NEW_API_KEY
export RCB_NEW_API_KEY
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

Stage06/07 需要 Node.js（主项目使用 24.14.0）、可从 `PATH` 调用的 Codex CLI 和支持私有 procfs 的 Linux 命名空间。使用主项目的 [CLI 安装说明](../README.md#external-agent-clis) 或只安装仓库锁定的 Codex CLI：

```bash
npm ci --prefix ../scripts/environment/harnesses/codex-0.165.0
export PATH="$PWD/../scripts/environment/harnesses/codex-0.165.0/node_modules/.bin:$PATH"
codex --version
```

如果主项目已装好 CLI，改为 `export PATH="$PWD/../.cache/harness/codex-0.165.0/node_modules/.bin:$PATH"` 即可。隔离进程只看到系统的 `/usr`，请确认 `/usr/bin` 或 `/usr/local/bin` 中有可用的 Node.js 和 Python 3。先核对脚本中的合成与审核模型、协议，再设置地址和密钥。两者默认共用服务；分开配置时另设 `RCB_JUDGE_BASE_URL` 和 `RCB_JUDGE_API_KEY`。

```bash
export RCB_BUILDER_BASE_URL="https://your-provider.example/v1"
read -rsp "Builder API key: " RCB_BUILDER_API_KEY
export RCB_BUILDER_API_KEY
mkdir -p .local
```

**首次合成前**，创建 `.local/stage0607_exclusions.md`，列出已用于合成的论文 ID。以下是新项目的格式示例，只有一个虚构 ID；已有项目须改成真实名单，更新去重总数与连续编号。清单必须非空，缺失、重复或计数不符会停止提交。该清单由使用者维护，不是并发锁。

```markdown
去重后共 **1 个 paper_id**。

| 编号 | paper_id |
| ---: | --- |
| 1 | paper_0000000000000000 |
```

保存清单后，以下三种合成方式任选其一。单篇示例的 ID 要换成实际通过 Stage05 的 ID：

```bash
# 从本地论文运行到 STOP_AFTER（默认 Stage07）
bash scripts/run_pipeline.sh

# 对已筛选的一篇论文执行 Stage06/07
bash scripts/run_pipeline.sh run-stage06-07 --source-run runs/current \
  --paper paper_0123456789abcdef --output runs/synthesis-one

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
<summary>Stage01–07 流程、工具范围与证据边界</summary>

### Stage05 的工具范围

Stage05 直接读取主项目的[公开工具清单](../chemistry_toolbox/config/public_toolbox_manifest_v2.json)、[Action 定义](../chemistry_toolbox/src/actions/)、[后端约束](../chemistry_toolbox/src/backend_specs.py)和[原生软件说明](../chemistry_toolbox/config/native_software_guides.yaml)。无需另行维护工具快照。

- 公开范围为 **81 个 Action、53 个软件与工具家族**。其中 46 个家族提供 142 条 Action 绑定，其余 7 个通过原生软件或分析接口使用。某个家族没有预定义 Action，不代表它不可用。
- 复核模型按论文中的计算逐项判断方法、体系和必要输入是否匹配。程序核对 `backend_ids` 是否都是公开家族 ID。未公开软件、独立 Python 依赖不能单独作为通过依据。
- 结果记录 `toolbox_catalog_hash`。清单与实现不一致时停止加载；正常重启后，工具范围变化会影响 Stage05 缓存和模型池检查点。显式保留的历史结果仍是原版本的判断。
- 此处检查声明的科学能力。运行任务前仍需按[主项目安装说明](../README.md#installation)确认本机软件、数据与授权是否就绪。

### 各阶段职责

| 阶段 | 当前行为 |
|---|---|
| 01 | 正文可用时继续；记录 SI 不可获得、解析失败或未确认状态。来源身份冲突仍阻断。 |
| 02 | 区分原始研究、作者计算与背景引用/常规处理；没有小分子/均相/有机反应领域筛选调用。原始计算研究或实验与计算结合的研究均可继续。 |
| 03 | 根据轻量原文筛选作者是否实际做了计算化学，记录计算内容和来源；不设计问题、不检查工具箱，证据不清楚时进入深解析。 |
| 04 | 保留正文/SI、图表/结构及来源哈希；缺少非必要 SI 不直接阻断。资料都属于私有证据。 |
| 05 | 纯论文筛选：核对原始研究、作者计算及结果、必要证据和工具箱初步适配；不设计题目、输入、路线或评分，不设求解资源/难度限制。 |
| 06 | 从原始论文和 SI 独立阅读并构建问题、输入、私有参考及评分，Stage06 自己生成 `research_contract`；不接收 Stage03/05 的设计。程序确定性派生复现版。 |
| 07 | 审核并修复共同核心，修复同步到两版；两份最终公开文件分别盲审。任一不成立则整对拒绝，不回传 Stage05/06。两版全部校验成功后一起发布，写入失败回滚整对。 |

Stage05 处置包括 `pass_to_stage06`、`defer_missing_evidence`、`scientific_rejection`、`technical_blocked`。缺少关键分子身份或计算结果必须补资料，不得合成为“仅报告无法研究”即可完成的题目。

Stage05 的 `paper_screening` 和 `paper_screening_review` 记录论文筛选依据；通过记录中的候选仅包含论文标识及资料校验信息。Stage06 输入采用白名单：历史 Stage05 的科学问题、参考答案、公开输入和工具路线同样不会进入合成工作区。Stage06 必须自行阅读完整原文/SI，不能把筛选模型的摘要当作作者证据。

分子名称出现在论文中不等于身份正确。Stage05 只判断必要体系身份是否可确定；精确公开输入、来源冲突修正、任务边界、可评价结论及公开信息隔离由 Stage06/07 完成。`evaluation/research_contract.json` 由 Stage06 生成并绑定原文；后续公开措辞修正仍可记录于私有 `evaluation/task_definition.json`，由 Stage07 独立审查。真正矛盾的关键原始记录不能靠改写题面消除。

恢复时可用显式、逐文件哈希校验的 `screening_history.json` / `*.history.json` 保留已完成历史筛选。历史记录保留原政策版本，不视作新规则重新审查；新论文与未完成论文使用纯筛选规则。每批摘要的 `decision_contract_versions` 区分不同版本。没有显式迁移凭据的旧缓存仍按政策版本失效。

合成与来源审计工作区保留私有原始 PDF/SI，并为每页建立证据定位记录。`document_query.py --document DOC --render-page N --output scratch/page.png` 可按需渲染任意原文页；Stage07 需额外指定 `--root inputs/source`。隔离环境只读挂载 PyMuPDF 包，不暴露主机目录或凭据，也不为每次审计复制依赖库。模型须实际查看结构、普通结果图及扫描页；访问/渲染失败记为 `technical_blocked`，不能当成论文没有相应证据。原图和 PDF 均不能进入求解器公开输入。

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
    reproduction_protocol.json  # 仅论文复现版
  task_info.json
  paper_route.md
  package_manifest.json
```

求解器只能获得 `agent_input/`，提交 `report/results.json`、`report/report.md` 和 `research/`。统一 schema 要求结构化的研究、证据、结论和制品路径；空研究不能声明完成或已解决问题。Stage07 的盲审上下文只获得公开任务、输入、提交 schema 和指南；它没有论文、来源索引或评价文件。公开资料变化后，Stage07 对新文件哈希重新执行隔离盲审。

盲审收到明确的必需分子身份 ID 列表。额外解释的对象保留为诊断信息，不再被误判为遗漏；真正缺失或重复的必需 ID 会触发有具体反馈的有限协议重试。歧义分为阻断身份、模型选择和待研究未知量；真实身份缺口进入 Stage07 来源审计修复，不能自动通过。每次重试保留独立轨迹，最终发布仍须通过相同公开文件哈希的盲审与完整来源审计。

发布目录的私有 `papers/<paper_id>/paper_info.json` 引用冻结来源库并记录文件哈希，不再重复复制原始 PDF。原 PDF 已清理时会明确记录其不可用；已核验的解析证据仍须存在，后续重审应保留该私有来源库。

Judge 同时获得程序生成的 `solver_input_manifest.json`，列明公开文件和哈希。临时候选中与题面相邻的 `task_info.json` 仍是私有元数据，其标题/DOI 不属于公开泄露；文件若实际进入公开 `data/` 则照常检查。来源审计须按发布投影判断访问边界。

### 评分与发布

以论文对应的最终结论拆分评分要点；不再给中间计算过程单独计分；相反结论不得该项分数。

评分版本：`paper-final-conclusions/v1-20261101`。

- 全部 100 分分配给最终科学结论，每条结论对应一条评分规则；部分分数只针对已正确解决的科学内容。
- 假设、工具/软件、计算路线、中间描述符和执行工作量不单独计分。
- 允许独立计算方法和等价表述。相反或未解决的结论不得对应分数；诚实异议本身不视为伪造。
- 真实执行、化学身份、证据链接和比较条件作为不计分的有效性要求。只有复述参考结论不构成有效求解。
- 评分比较采用定性语义、相对排序或科学条件，不采用固定数值误差/容差；科学输入、结构计量和支持证据中的数值仍可存在。
- `reference_key_points.json` 保留不计分的 `source_support` 注记（`scored=false`），供最终结论引用；`conditional_references` 保存不计分的作者数值及中间分析。
- Stage07 必须为每条最终结论提供 `conclusion:<id>` 来源核查，覆盖其全部证据，确认与论文结论一致且采用定性评分。真假和科学覆盖仍需模型对照原文核查，代码只保证结构、绑定和政策约束。
- 两种公开模式共享同一评分。自主科研不强制作者路线，作者指导模式仍需执行和评估公开基线，不另设过程分。

### 与主项目评分接口的对应关系

Stage07 只在导出副本中生成 `scientific_rubric`，然后计算任务包哈希。以 `rules[].reference_id` 关联 `reference_conclusions.json` 的 `conclusion_id`，逐项保留结论陈述、证据 ID、规则 ID 和原始分值（`max_points` → `max_score`）。只有最终结论进入评分表，均为完整成功所需的结论。条件性参考和中间量不加入评分表。

若规则没有结构化的 `partial_credit`，原文 `partial_credit_criteria` 会作为 `judged` 的给分依据，避免主项目将这类规则解释为只能给零分或满分。若已有的 `scientific_rubric` 与审核结论或权重冲突，停止导出该任务，不覆盖原始评分表。

</details>

## 环境复现

| 文件 | 职责 |
|---|---|
| [environment.yml](environment.yml) | Python 3.11、uv、OpenJDK 21、Poppler 和安装工具。仅处理真实论文时需要这套本机环境。 |
| [pyproject.toml](pyproject.toml) | Python 依赖、命令入口和可选的 Ruff 代码检查配置。 |
| [uv.lock](uv.lock) | 锁定核心 Python 包及其间接依赖。普通安装不启用 `dev`。 |

安装脚本固定 [GROBID 0.9.0](https://github.com/grobidOrg/grobid/tree/0.9.0)、[MinerU 源码版本](https://github.com/opendatalab/MinerU/tree/79d6d8d79fb8f3ddba5cc34c07a16f0ec36f56c7)、PyTorch 2.6.0 和 torchvision 0.21.0（CUDA 12.4）。`uv.lock` 不锁定 Conda 构建、解析器的全部间接依赖、模型权重或远程服务。复现实验时还应保存论文与 SI 哈希、运行快照、解析器权重版本和实际返回的模型 ID。

**常见问题**

- GROBID 未就绪：检查终端 A 的日志和本机 8070 端口；健康检查通过后再开始解析。
- 找不到模型：核对服务上的模型 ID、接口协议和脚本顶部的回退列表。不使用回退时把两个 `*_FALLBACK_MODELS` 设为空字符串。
- Stage06/07 挂载私有 procfs 失败：请在允许用户、挂载和 PID 命名空间且可挂载私有 procfs 的 Linux 主机上运行。

源码采用 [MIT License](LICENSE)。第三方组件、模型权重和论文遵循各自的使用条件。
