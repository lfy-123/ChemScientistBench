# Build tasks from papers

[简体中文](README_zh.md) · [Repository map](../docs/architecture.md) · [Evaluate existing tasks](../docs/quickstart.md)

**Skip this pipeline to evaluate an agent on the published tasks.** This directory builds new pairs from local research articles and supporting information (SI). Both versions share the question, inputs and scoring rules. Only the guided version includes the research plan.

Start from a complete checkout. Run the following commands from the repository root:

```bash
cd data_pipeline
```

## Check the pipeline

This optional check needs [uv](https://docs.astral.sh/uv/getting-started/installation/), but no paper, model key, GPU or parser. Expect a command list and `81 53` for public actions and tool families. No chemical calculations run.

```bash
uv sync --locked --no-dev --python 3.11
source .venv/bin/activate
bash scripts/run_pipeline.sh --help
python -c 'from src.core.toolbox_scope import research_inventory; c = research_inventory(); print(len(c["actions"]), len(c["backends"]))'
```

## Process a local article

Open a fresh Linux Bash terminal in `data_pipeline/` with Conda available. Use a path without spaces. The first installation downloads dependencies. For Stage 01 alone, replace the setup line with `bash scripts/run_pipeline.sh setup grobid`.

```bash
conda env create --prefix "$PWD/.envs/pipeline" -f environment.yml
conda activate "$PWD/.envs/pipeline"
bash scripts/run_pipeline.sh setup
bash scripts/run_pipeline.sh grobid
```

Leave GROBID running. In a second terminal in the same directory, activate the environment, check the service and replace the PDF path:

```bash
conda activate "$PWD/.envs/pipeline"
curl --noproxy 127.0.0.1 -fsS http://127.0.0.1:8070/api/isalive
mkdir -p datasets/papers
cp /path/to/article.pdf datasets/papers/
bash scripts/run_pipeline.sh run --stop-after stage01
head -n 1 runs/current/stage_01_document_preparation/package/papers.jsonl
```

Inspect `paper_id` and `package_status`. Stage 01 does not call a language model. A status of `main_only_si_unresolved` means SI availability is unknown. See the [example with a local SI file](README_zh.md#处理论文).

## Screen papers

Run full setup before screening. Check model IDs in [run_pipeline.sh](scripts/run_pipeline.sh). The screening provider receives article content. Use a fresh `RUN_DIR` for a different collection.

```bash
export RCB_NEW_API_BASE_URL="https://your-provider.example/v1"
export RCB_NEW_API_KEY
read -rsp "Screening API key: " RCB_NEW_API_KEY
```

```bash
bash scripts/run_pipeline.sh run --stop-after stage05
```

Stages 02–05 check original research, identify the authors’ calculations, extract source material and assess feasibility. Look in `runs/current/stage_05_mechanism_feasibility/candidates.jsonl`. An empty list can mean that no paper qualified.

## Build and review one pair

Stages 06–07 need [Node.js and the Codex CLI](../docs/software.md#external-agent-clis), private procfs support in Linux namespaces, and accessible Node and Python executables in the isolated environment. If the CLI is not already on your path:

```bash
npm ci --prefix ../scripts/environment/harnesses/codex-0.165.0
export PATH="$PWD/../scripts/environment/harnesses/codex-0.165.0/node_modules/.bin:$PATH"
codex --version
```

Confirm builder and reviewer model settings. They share a provider by default. For a separate reviewer, set `RCB_JUDGE_BASE_URL` and `RCB_JUDGE_API_KEY`.

```bash
export RCB_BUILDER_BASE_URL="https://your-provider.example/v1"
export RCB_BUILDER_API_KEY
read -rsp "Builder API key: " RCB_BUILDER_API_KEY
```

```bash
mkdir -p .local
```

Create `.local/stage0607_exclusions.md` before building. The parser requires a nonempty list, consecutive numbering and a matching unique count. For a new project the template below uses a dummy ID. For an existing project list the actual papers already used.

```markdown
去重后共 **1 个 paper_id**。

| 编号 | paper_id |
| ---: | --- |
| 1 | paper_0000000000000000 |
```

Replace only the `--paper` value in the command below with a Stage 05 candidate ID. Do not add that candidate to the exclusion list; IDs on that list are rejected.

```bash
bash scripts/run_pipeline.sh run-stage06-07 --source-run runs/current \
  --paper paper_0123456789abcdef --output runs/synthesis-one
```

Stage 06 builds both versions. Stage 07 reviews their shared content and checks each prompt independently. Both must pass for the pair to be released. See [batch commands and recovery](README_zh.md#合成与审核).

## Outputs

Under the output directory, inspect `release/release_manifest.json` and the two packages in `release/tasks/autonomous_research/` and `release/tasks/paper_reproduction/`. The latter corresponds to `method_guided` in the benchmark.

Expose only `agent_input/` to the solver. Keep source papers, SI, audit records and reference evidence separate. Before using a new pair, verify the calculations and review the chemistry as described in [task construction](../docs/tasks.md#from-papers-to-tasks).
