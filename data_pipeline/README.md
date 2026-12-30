# Build tasks from papers

[简体中文](README_zh.md)

Build paired ChemScientistBench tasks from local research articles and supporting information.
Both versions share the question, starting data and scoring rules. Only the method-guided version
includes a computational route.

This directory is standalone. Copy it as a unit and run the commands below from inside it.
The pipeline includes its own [task validator](src/stages/stage07_task_judge/task_package.py)
and [public capability catalog](src/core/toolbox_scope.json). Stage 05 evaluates feasibility
against the catalog without installing or running the chemistry software.

## Check the pipeline

This optional check needs [uv](https://docs.astral.sh/uv/getting-started/installation/), but no paper, model key, GPU or parser. Expect a command list and `81 53` for public actions and tool families. No chemical calculations run.

```bash
uv sync --locked --no-dev --python 3.11
source .venv/bin/activate
bash scripts/run_pipeline.sh --help
python -c 'from src.core.toolbox_scope import research_inventory; c = research_inventory(); print(len(c["actions"]), len(c["backends"]))'
```

The locked environment includes RDKit for stereochemical identity checks. Run `csb-pipeline --help` for the Python CLI. The launch script also sets the default model and parser options.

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
export CSB_SCREENING_API_BASE_URL="https://your-provider.example/v1"
export CSB_SCREENING_API_KEY
read -rsp "Screening API key: " CSB_SCREENING_API_KEY
```

```bash
bash scripts/run_pipeline.sh run --stop-after stage05
```

Stages 02–05 check original research, identify the authors’ calculations, extract source material and assess feasibility. Look in `runs/current/stage_05_toolbox_feasibility/candidates.jsonl`. An empty list can mean that no paper qualified.

## Build and review one pair

Stages 06–07 use Node.js 24.14.0 and the Codex CLI. The isolated workspace mounts the Node executable from your `PATH` (including nvm installations) and uses system Python under `/usr`. Check Linux namespace and private procfs support on the machine that will run the pipeline **before screening**:

```bash
node --version
PATH=/usr/local/bin:/usr/bin:/bin python3 --version
unshare --user --map-root-user --mount --pid --fork --mount-proc true
```

The last command should exit silently with status 0. A permission error means this host cannot run the default isolated builder and reviewer. Use a Linux environment that allows a private procfs mount. If the CLI is not already on your path:

```bash
npm install --prefix "$PWD/.envs/codex" --no-save @openai/codex@0.165.0
export PATH="$PWD/.envs/codex/node_modules/.bin:$PATH"
codex --version
```

Confirm builder and reviewer model settings. They share a provider by default. For a separate reviewer, set `CSB_JUDGE_BASE_URL` and `CSB_JUDGE_API_KEY`.

```bash
export CSB_BUILDER_BASE_URL="https://your-provider.example/v1"
export CSB_BUILDER_API_KEY
read -rsp "Builder API key: " CSB_BUILDER_API_KEY
```

For a Responses endpoint that rejects the receipt schema (e.g. `allOf`), use the settings below.
The model receives the schema in its instructions and the pipeline validates the JSON locally.
Screening still requires Chat Completions with JSON output.

```bash
export CSB_BUILDER_CODEX_WIRE_API=responses CSB_JUDGE_CODEX_WIRE_API=responses
export CSB_BUILDER_RESPONSE_FORMAT_POLICY=none CSB_JUDGE_RESPONSE_FORMAT_POLICY=none
```

Replace the `--paper` value below with a Stage 05 candidate ID.

```bash
bash scripts/run_pipeline.sh run-stage06-07 --source-run runs/current \
  --paper paper_0123456789abcdef --output runs/synthesis-one
```

Stage 06 builds both versions. Stage 07 reviews their shared content and checks each prompt independently. Both must pass for the pair to be released. See [batch commands and recovery](README_zh.md#合成与审核).

## Outputs

Stage 06 creates provisional candidates. Check `stage06.provisional_constructed` for their count;
the registry's `passed` field stays false until review. Use the release manifest for approved pairs.

Under the output directory, inspect `release/release_manifest.json` and the two packages in `release/tasks/autonomous_research/` and `release/tasks/method_guided/`.
Rerunning Stage 07 moves the previous release to `release.previous-<id>/`. The current manifest lists only pairs approved in this run and can be empty.

Both modes require `report/results.json` and `report/report.md` with references to actual calculation artifacts. Only the guided task includes `agent_input/computational_route.md`. The pipeline checks both packages locally and publishes
the four audited grading files unchanged in each package.

To evaluate the pair, copy the contents of `release/tasks/` into the evaluator’s `tasks/` directory,
preserving `<mode>/<paper_id>/` and the manifests. No format conversion is required.
Keep `release/papers/` and `release/validation/` separate for auditing.

Expose only `agent_input/` to the solver. Keep source papers, SI, audit records and reference evidence separate.
