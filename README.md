<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<p align="center"><b>Can AI agents work as computational chemists?</b></p>

<p align="center"><b>English</b> · <a href="README_zh.md">简体中文</a></p>

[Quick start](#quick-start) · [Install](#installation) · [Run](#run-evaluations) · [Results](#paper-results) · [Scoring](#scoring-and-replication) · [Architecture](#repository-map) · [Cache](#cache-layout)

ChemScientistBench asks an agent to **design a study, run real calculations and defend its conclusions**. Each of 40 questions from the literature comes in two versions. Both have the same starting data, compute budget and 100-point rubric. Only the guidance changes.

[![Figure 1c: Two climbers face the same summit. In autonomous research the agent chooses the route; in method-guided research it receives a map.](assets/figure-1c.png)](assets/figure-1c.png)

**Try reading a task.** Which enantiomer will an iron catalyst favor when hydrogenating an acylsilane? What controls turnover? Compare the two versions of task T03:

| Mode | What the agent decides | Read the actual prompt |
|---|---|---|
| Autonomous research (AR) | Choose hypotheses, pathways, methods and checks. | [T03 · open question](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) |
| Method guided (MG) | Test the supplied route, choose implementation details and interpret the evidence. | [T03 · prompt](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md) · [route](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) |

The agent receives neither the source paper nor the answers. In the [study](#paper-results), six agents tested in both modes gained **9.21 points** on average with guidance. Just **1.59 points** came from criteria on which the same agent had previously scored zero.

<details>
<summary><b>Inside the benchmark</b> · 12,514 papers → 87 reviewed candidates → 40 paired questions</summary>

[![Study design: paper screening, independent review, public inputs and the two versions of T03](assets/task-design.png)](assets/task-design.png)

The study covered eight themes across 18 journals: stereochemistry, catalytic activation, competing pathways, radical/photochemical/redox processes, electronic structure, structure–property relations, excited states and responsive spectroscopy. Each question has 3–13 criteria, 280 in total. The [other 47 pairs](tasks/unchosen_tasks/) are outside the main benchmark.

*Manuscript Fig. 2. The nine research stages include known-result verification and human review. The optional [construction pipeline](data_pipeline/README.md) implements stages 01–07; it does not automate the last two.*

</details>

## Quick start

Clone the repository in Bash and record the commit for reproducibility. If you’re already in the repository root, run only the last command.

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
git rev-parse HEAD
```

Pick the shortest path for your goal:

| I want to… | Start here | Needs a model API? |
|---|---|---|
| Inspect both prompts and check all 80 task packages | [Offline preflight](#offline-preflight) | No |
| Run a real agent | [Install](#installation) → [configure access](#run-evaluations) → [try one task](#run-one-task) | Yes |
| Compare agents or reproduce the scoring design | [Results](#paper-results) → [independent grading](#scoring-and-replication) | Only for new runs or grades |
| Build new tasks from PDFs | [Data pipeline](data_pipeline/README.md) | From Stage02 |

### Offline preflight

On Linux with [uv](https://docs.astral.sh/uv/getting-started/installation/), use this optional, lightweight environment. The first two commands need package access. The last uses a mock agent; it makes no model calls and runs no scientific jobs. **Skip this environment if you plan to install the full stack.**

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

Expect `80 tasks | both` and 80 entries with `status=preflight_ready`. This checks task loading, not software availability, API access or provider quota. The last lines give the batch report and JSON paths.

## Installation

### 1. Prepare the host

- Use Linux x86-64 (reference: Ubuntu 22.04), Bash, Python 3.10+ and a short path without spaces. The exact kinetics lock needs an **x86-64-v4** CPU. Allow **120 GB free** for installation plus space for runs. Native builds use up to 24 cores.
- The default **per-run** allocation is 48 logical CPUs, 200 GiB RAM and no GPU. The host must allow user, mount and network namespaces and [gVisor](https://gvisor.dev/docs/user_guide/install/). A container that blocks these operations cannot run the reference sandbox.
- Install [Mamba](https://mamba.readthedocs.io/en/latest/installation/mamba-installation.html) or [Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html) (tested with 2.1.0 or 25.7.0 respectively) and [Node.js **24.14.0** with npm](https://nodejs.org/dist/v24.14.0/). The installer checks the exact Node version.
- Allow package downloads from conda-forge, PyPI, npm, GitHub, GitLab, GNU, Ubuntu archives, Open MPI, Google Cloud Storage and Hugging Face. Model endpoints are separate.

<details>
<summary>Ubuntu 22.04: install host utilities</summary>

Use the [system package list](scripts/environment/system-requirements.txt) with an administrator, or run:

```bash
sudo apt-get update
sudo apt-get install -y $(sed '/^# Optional GUI tools/,$d; /^#/d' scripts/environment/system-requirements.txt)
```

The optional GUI packages are excluded. Node.js and the Conda manager are separate installations.

</details>

Check the host. On Ubuntu, look for `x86-64-v4 (supported, searched)`. The namespace probe creates a temporary network interface inside its own namespace. It should exit successfully with no output.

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

### 2. Choose a software profile

**Public components** — no credentials or private inputs required. Start with an empty `.cache/packages/`. The installer will also use any inputs you have already staged.

```bash
bash scripts/setup.sh
```

**Complete inventory** — first obtain ORCA 6.1.1, Gaussian 16 C.01, VASP 6.3.2 and potentials, and the Multiwfn 2026.7.15 Linux noGUI ZIP. Follow the [vendor links, build instructions and copy commands](scripts/environment/NATIVE.md#full-setup-prepare-six-inputs). Keep all six inputs private:

```text
.cache/packages/
├── orca/
├── orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run
├── gaussian/install/g16/
├── vasp/
├── potpaw54.zip
└── Multiwfn_2026.7.15_bin_Linux_noGUI.zip
```

Use the whole ORCA installation **and** the original installer. Gaussian needs `g16` and `formchk`; VASP needs `bin/{vasp_std,vasp_ncl}` and `testsuite/POTCARS/POTCAR.Si`. The installer does not accept licenses or fetch restricted files for you.

```bash
bash scripts/setup.sh --full
```

You can start with `--full` or add the inputs after a public installation. Matching environments are reused. The [installer](scripts/setup.sh) replays three environment locks, installs gVisor and three agent CLIs, builds native software, downloads MiniLM, builds search indexes and tests the installation. See [component sources](#software-and-weights) and [manual setup](#reproducing-the-three-environments).

### 3. Verify before spending API credits

```bash
bash scripts/run_main40.sh --dry-run
```

Check **both** the installer and the task preflight:

| Check | Expected result |
|---|---|
| `scripts/setup.sh` | `Setup passed`, both MCP discovery modes and seven sample calculations. Inspect `.cache/runtime/verification.json`. |
| Public installation | Reference host: **44/48** backend probes. Gaussian, Multiwfn, ORCA and VASP absent. Tools that invoke these programs still require them. |
| `--full` | **48/48** backend probes and **8/8** registered resources. |
| Task preflight | **80** ready entries. No model or judge calls. |

Automated grading also requires [Linux Landlock](evaluation/scoring/sandbox.py). Check it in a disposable Python process; expect `Landlock OK`. A blocked syscall requires a compatible host or a research-only run (`--no-score`).

```bash
.cache/envs/general-modern-openmpi5/bin/python -c \
  'from evaluation.scoring.sandbox import restrict; restrict([], []); print("Landlock OK")'
```

These probes do not cover every method. Record the actual software availability when comparing runs; the catalog alone does not guarantee a backend is installed.

## Run evaluations

### 4. Configure the research agent

Use [one launcher](scripts/run_main40.sh) for both modes. Edit its header or export the same variables. Replace the sample IDs and URLs; keep keys in the shell. The commands below use the Codex adapter with a **Responses-compatible** provider. Supply the base URL, not a URL ending in `/responses`. [Other client protocols](#external-agent-clis) differ.

```bash
export RCB_AGENT=codex
export RCB_MODEL='<research-model-id>'
export RCB_API_BASE='https://your-provider.example/v1'
read -rsp 'Research API key: ' RCB_API_KEY
export RCB_API_KEY
```

### Run one task

This is a **paid smoke run**, not a benchmark score. It uses 4 CPUs, 8 GiB, 360 seconds of effective time and at most 22 model responses, 8 reserved for reporting. It skips grading. Wall time may be longer.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_041f30473f946119 --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

The batch summary prints the run location. Inspect `report/report.md`, `report/results.json` and `outputs/execution_jobs/` in that run. A short run may not solve the scientific problem. If it ends with `budget_exhausted`, increase `--timeout-seconds` or `--max-turns` and rerun this task before testing the judge. `--resume` does not extend the budget. For a full run, omit the smoke-test overrides.

### 5. Configure a judge and run the paired benchmark

Automatic grading uses a separate **Responses** configuration, even if the same provider serves both roles. Skip these three variables if you use `--no-score`.

```bash
export JUDGE_MODEL_NAME='<judge-model-id>'
export JUDGE_API_BASE='https://your-judge.example/v1'
read -rsp 'Judge API key: ' JUDGE_API_KEY
export JUDGE_API_KEY
```

**Check the judge first.** Replace `RUN` with the directory of the `completed` smoke run. This starts one paid grading session without rerunning research or publishing a score back to the run:

```bash
RUN='workspaces/main40/<id>/cli_runs/<batch>/<run>'
CHECK="workspaces/panels/$(basename "$RUN")/smoke"
.cache/envs/general-modern-openmpi5/bin/python -m evaluation.scoring.cli \
  --workspace "$RUN" --output-dir "$CHECK" --resume
```

Check for `status` equal to `scored` in `$CHECK/verdict.json`. Repeating this command reuses a completed verdict. Use a new directory to test another judge. In a regular batch, automatic grading starts only for `completed` research runs.

**Run the benchmark.** Start both modes (80 research runs plus grading):

```bash
bash scripts/run_main40.sh
```

| Goal | Arguments to append to `bash scripts/run_main40.sh` |
|---|---|
| Only AR / only MG | `--mode autonomous_research` / `--mode method_guided` |
| One paper, both modes | `--paper-id paper_6d19b537a0030e5a` |
| One AR run without grading | `--mode autonomous_research --paper-id paper_6d19b537a0030e5a --no-score` |
| Three independent **research** runs per entry | `--repeats 3` |
| Inspect options without launching | `--help` |

The default is local, foreground and sequential: AR first, then MG. CLI flags override script settings. An invocation creates a new batch unless you use `--resume`. See the [parameter guide](scripts/README.md).

### Outputs and recovery

```text
workspaces/main40/<UTC>_<id>/
├── config.json                       # task selection, budgets and judge
├── .scoring/<run>/<score-id>/        # automatic grading records and verdict.json
└── cli_runs/<batch>/
    ├── results.json                  # batch status and scores
    ├── eval_report.md                # human-readable summary
    ├── .rcb_recovery/                # private snapshots and restart state
    └── <run>/
        ├── report/{report.md,results.json}
        ├── outputs/execution_jobs/   # inputs, logs and calculation outputs
        └── _score.json               # published after successful grading
```

Resume **one run** using its actual directory, not the batch. For unfinished research, restore the original `RCB_AGENT`, `RCB_MODEL`, `RCB_API_BASE` and `RCB_API_KEY`. Set `JUDGE_API_KEY` if the saved judge is enabled.

Pass `--resume` alone:

```bash
bash scripts/run_main40.sh --resume 'workspaces/main40/<id>/cli_runs/<batch>/<run>'
```

If only grading failed, the completed research is reused. Missing scores are **unscored**, not zero.

**Keep recovery data in place.** Preserve the entire batch and `workspaces/.judge-materials/`. The grading directories contain [absolute symlinks](evaluation/scoring/blind.py) named `evidence` and `initial` pointing to evidence and sessions there. The standalone examples also write to `workspaces/panels/`. Recovery files and CLI snapshots can contain credentials. Share only reviewed outputs.

<details>
<summary>Compute paired AR and MG means from one default batch</summary>

`summary.mean_score` mixes all scored runs in a batch. For a single agent with one published grade per task and mode, replace the path below. The check rejects missing grades, repeated runs and unmatched IDs. For separately graded panels, use the [panel scores](#scoring-and-replication) instead of the published single grades.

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

## Paper results

**Reference: manuscript v44, Figs. 5–6.** Scores are means over 40 questions, out of 100. All 14 agents ran AR; six, selected primarily from lower AR scores, also ran MG. A dash means not evaluated. Compare the same six agents when estimating the effect of guidance.

| Agent | AR | MG | MG − AR |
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
| **Paired mean · 6 agents** | **40.21** | **49.42** | **+9.21** |

- **Running jobs vs. answering questions.** Mean job completion was 82.51%, yet scientific scores ranged from 13.54 to 69.08. The rank correlation between job completion and score was only 0.23.
- **Similar averages, different strengths.** DeepSeek-v4.1-flash and Qwen4-max differed by just 0.12 points overall but by 17.39 points on average in absolute terms per question.
- **Stability depends on scale.** Across three Nex-N2.6 runs, the means were 45.72, 44.96 and 43.13. On 19 of 40 questions the range was at least 20 points.

<details>
<summary>Explore all 40 questions, resource use and the effect of guidance</summary>

[![Fig. 5: scores by agent and question, resource use and independent Nex runs](assets/autonomous-research.png)](assets/autonomous-research.png)

[![Fig. 6: paired scores and the breakdown of gains and losses with guidance](assets/method-guidance.png)](assets/method-guidance.png)

</details>

## Scoring and replication

The [judge](evaluation/scoring/lightweight.py) reads the report first. For unclear or conflicting claims it checks the underlying results and calculation files. It does not rerun calculations. Each criterion contributes its maximum points times the awarded fraction, subject to the task's partial-credit and numerical rules. Job counts do not earn points.

| Setting | Manuscript v44 | This checkout |
|---|---|---|
| Tool catalog | 94 actions / 80 families | [81 actions / 53 families](chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| Reporting | 1 h reserved; overruns only for finishing the report and submission | [Reminder at 2 h remaining](chemistry_toolbox/src/research_time.py), capped at half of short budgets. [Time and response limits still apply](evaluation/execution/network.py). |
| Grading | Three judges × three independent grades | One lightweight judge pass by default |
| Main-run effort | Medium for GPT-6-astra, GPT-6.1-sol and Claude Opus-5.5 | `medium` where supported; judge `high` |

The study averaged three grades per judge, then averaged the three judge means equally. Each agent/mode mean weights the 40 questions equally. In **JudgeEval**, a different experiment, six judges each graded 40 reports once (eight questions × five agents). The three-judge mean agreed with experts on 74/80 within-question pairs; rank correlation was 0.901, versus 0.925 for Qwen4-max alone.

The figures and table are reported study results. This checkout includes the task packages and scoring code, **not the original study's complete submissions and individual grades**. You can run new evaluations and recompute scores for saved runs. The public catalog, model service and run variability preclude an exact replay of the published numbers.

<details>
<summary><b>Grade the same report nine times and compute its panel score</b></summary>

For a new study, use `--no-score` during research to avoid an extra default grade. Keep the saved snapshot and ledger. Set `JUDGE_API_BASE` and `JUDGE_API_KEY` for a Responses endpoint serving all three IDs. Replace the sample path and, if necessary, the IDs in **both** snippets with the exact provider names. Run from the repository root in one shell. This issues up to nine **paid grading sessions** per report.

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

Each new directory starts an independent grade. Rerunning the loop reuses completed grades and resumes interrupted sessions. Use a fresh `PANEL` path if the judges or configuration change. Without `--publish`, the original score is preserved. Keep the panel outputs private and outside `RUN`.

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

Do not average missing or failed grades. For a full benchmark, select one report per paper and mode before grading. See the [grading CLI](evaluation/scoring/README.md).

</details>

## Repository map

**Read the code in execution order:** [launcher](scripts/run_main40.py) → [evaluation engine](evaluation/cli.py) → [workspace](evaluation/execution/workspace.py) → [toolbox](chemistry_toolbox/mcp/server.py) → [judge](evaluation/scoring/service.py) → [results](evaluation/provenance/results.py).

| Path | Role |
|---|---|
| [`tasks/`](tasks/README.md) | 87 paper IDs × two modes = 174 packages. `autonomous_research/` and `method_guided/` supply the main 40 pairs. The latter is called `paper_reproduction` in logs. |
| [`scripts/`](scripts/README.md) | `setup.sh` installs; `run_main40.sh` sets defaults; `run_main40.py` validates pairs and dispatches runs. [Environment locks](scripts/environment/) and internal installers live here. |
| [`evaluation/`](evaluation/README.md) | Loads tasks, runs client adapters and isolated workspaces, records provenance, scores evidence and serves the optional web UI. |
| [`chemistry_toolbox/`](chemistry_toolbox/README.md) | [MCP tools](chemistry_toolbox/mcp/TOOL_CATALOG.md), action implementations, native software, job supervision, searchable manuals and data. |
| [`data_pipeline/`](data_pipeline/README.md) | Optional local paper processing and paired task construction. It has a separate environment and model cache. |
| [`pyproject.toml`](pyproject.toml) · [`uv.lock`](uv.lock) | Framework packaging and Python resolution. The reference scientific environments use separate Conda and pip locks. |
| [`assets/`](assets/) | Project wordmark and the original manuscript figures used on this page. |
| `workspaces/` · `outputs/` | Runs and evidence live under `workspaces/`. The root `outputs/` is created on demand for judge coordination. Neither ships with the source. |

Fields such as `archive_file` in the evaluation records identify source documents or verification artifacts, not local paths. Grading does not require the original archives.

One task flows from `agent_input/` to an isolated research workspace. The agent schedules jobs through the toolbox, then submits its report and evidence. Only the evaluator reads the reference material under the task's `evaluation/`. **Never mount the entire task package into a solver's workspace.** The `researchchembench` package name and `RCB_` variable prefix are retained for compatibility.

<details>
<summary>Check a task outside the main 40</summary>

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock \
  --paper-id paper_0cd74ae20ab933f3 --task-type autonomous_research --no-score --dry-run
```

</details>

## Evaluation protocol

| Per-run default | Value |
|---|---|
| Effective time | 96 h, union of model inference and scientific computation; overlaps count once |
| Compute | 48 logical CPUs, 204,800 MiB RAM, 0 GPUs |
| Model responses | 2,000 total, including 100 reserved for reporting |
| Context / automatic compaction | 500,000 / 400,000 tokens where supported |
| Long-running job | Review after 24 h of execution. If continued, the next interval starts when the agent returns to waiting. |
| Wait heartbeat | 48 h without an earlier update |

The 24 h review wakes the agent without killing the job. Queue time does not count toward this check. The separate job and research budgets still apply. A grading session can make multiple requests. See [launcher defaults](scripts/run_main40.sh).

## Building new tasks from papers

Skip this for the published tasks. The [pipeline guide](data_pipeline/README.md) covers preparing PDFs and supporting information, running GROBID and MinerU on the local host, configuring model services and screening through synthesis and audit. Stage05 reads this checkout's public toolbox definitions; it does not certify local installations. Start with `cd data_pipeline` and follow the pipeline's own setup.

## Software and weights

| Component | How it is obtained | Used for |
|---|---|---|
| [Public builds and scientific data](scripts/environment/NATIVE.md#automatic-components) | `setup.sh` builds or installs AutoMeKin, BAGEL, Critic2, OpenMolcas, Open MPI 4.1.8, patched KinBot and PyFrag. GPAW setups and NWChem basis data come from the environments. | Native calculations and data |
| [Operator inputs](scripts/environment/NATIVE.md#full-setup-prepare-six-inputs) | Obtain authorized copies, stage them in `.cache/packages/` and use `--full`. | ORCA, Gaussian, VASP and potentials, Multiwfn |
| [MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) | [Installer](chemistry_toolbox/scripts/cache_minilm_model.py) fetches the quantized AVX2 ONNX model and tokenizer, checks SHA-256, then indexes actions and manuals. | CPU semantic retrieval |
| OpenFF NAGL | `openff-nagl-models` 2025.9.0 is in the [molecular lock](scripts/environment/molecular-simulation-openff/linux-64.explicit.txt). | Molecular charge assignment |
| Research and judge models | Supply model IDs, API endpoints and credentials. The installer does not download LLM weights. | Inference and grading |
| MinerU | [Pipeline setup](data_pipeline/README.md) downloads parser weights only when building tasks. | Optional document parsing |

**Counting tools.** The 53 families include native programs and analysis tools. The 48 backend probes and [8 registered resources](chemistry_toolbox/config/toolbox_resources.json) count different things. No CSD database is bundled; use authorized local CIFs where applicable. PubChem requires network access. The sandbox does not give the agent general web search.

To restore just MiniLM and rebuild its indexes after installing the general environment:

```bash
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/cache_minilm_model.py
```

## Reproducing the three environments

Run the commands below **from the repository root** in Bash. Use Linux x86-64, Git and Mamba (tested with 2.1.0) or Conda (25.7.0). You need access to conda-forge, PyPI and GitHub, or equivalent cached packages. The exact kinetics lock includes x86-64-v4 builds. Use a compatible CPU for the reference installation. See the [host library list](scripts/environment/system-requirements.txt) for optional native/GUI tools.

| Installed prefix under `.cache/envs/` | Python | Contents | Pip requirements |
|---|---:|---|---|
| `general-modern-openmpi5` | 3.11 | Editable benchmark, MCP, RDKit, quantum chemistry, NumPy 2 and OpenMPI 5 | [requirements.txt](scripts/environment/general-modern-openmpi5/requirements.txt) |
| `molecular-simulation-openff` | 3.12 | OpenFF, ACPYPE, AmberTools 24.8, OpenMM, GROMACS, PLUMED and MDAnalysis | [requirements.txt](scripts/environment/molecular-simulation-openff/requirements.txt) |
| `kinetics-legacy` | 3.11 | MPICH 4, xTB, CREST, CENSO, Pysisyphus, Sella and KinBot | [requirements.txt](scripts/environment/reaction-kinetics/requirements.txt) |

### One-command installation

The full installer already runs this step. For **environments only**, run this command or use the manual alternative below.

```bash
bash chemistry_toolbox/scripts/build_environments.sh --from-lock all
```

The installer creates all three environments, applies the runtime patches, checks dependencies and compares each installed Conda build and Python package version with the [reference inventories](scripts/environment/DEPENDENCIES.md). Success ends with `Built 3 environment(s)`. Existing prefixes are reused only if both inventories match. To deliberately replace one, for example, run `bash chemistry_toolbox/scripts/build_environments.sh --from-lock --recreate reaction-kinetics`; this deletes and rebuilds **only** `.cache/envs/kinetics-legacy`.

<details>
<summary><strong>Manual installation with three requirements.txt files</strong></summary>


Use the same Linux locks without the batch installer. Run the following blocks in order in the **same shell**. Replace `mamba` with `conda` if needed. Each prefix has its own Python, so activation is unnecessary. Conda installs Python, compiled libraries and scientific programs first. Each `requirements.txt` lists the remaining Python packages, including their pinned indirect dependencies. Use `--no-deps` to keep pip from replacing the Conda packages. The framework's `-e .` needs the checkout as the working directory.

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

Check the three manually installed prefixes. Each verification should print two `records match` lines.

```bash
"$general/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/general-modern-openmpi5"
"$md/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/molecular-simulation-openff"
"$kin/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/reaction-kinetics"
"$general/bin/python" -m pip check
"$kin/bin/python" -m pip check
"$md/bin/python" -c 'from openbabel import openbabel as ob; ob.OBMol()'
PATH="$md/bin:$PATH" "$md/bin/acpype" -h >/dev/null
```

For the molecular environment, `"$md/bin/python" -m pip check` reports that ACPYPE 2023.10.27 requires `openbabel-wheel`. Conda supplies Open Babel instead. The installer accepts only that message after testing the binding and CLI above. Do not install a second binding.

For an independent compatibility experiment only, use `bash chemistry_toolbox/scripts/build_environments.sh all` with fresh prefixes. This uses each `environment.yml` and `requirements.in`; versions may differ. Standard `setup.sh` requires exact lock matches and rejects different builds. See [environment details](scripts/environment/README.md).

</details>

After either **locked** installation path, `bash scripts/setup.sh` verifies and reuses
the three prefixes, then installs the remaining components. Add `--full` if
you have staged the complete inputs. No separate local config file is needed.

## External agent CLIs

The installer uses [npm locks](scripts/environment/harnesses/) for the first two clients and verifies the Antigravity archive by SHA-256. No client binaries are distributed. Grading uses Codex CLI 0.165.0. `--effort` controls Codex, Claude Code and Antigravity.

| `RCB_AGENT` | Harness | Version | Research endpoint |
|---|---|---|---|
| `codex` | Codex CLI | 0.165.0 | Responses API |
| `claude` | Claude Code | 2.1.312 | Anthropic Messages |
| `antigravity` | Antigravity CLI (`agy`) | 1.5.0 | Gemini-compatible endpoint |

All Gemini models in the paper ran through Antigravity CLI 1.5.0 (`RCB_AGENT=antigravity`).

Use a base URL, not a method such as `/messages` or `:generateContent`. The launcher keeps the Codex base path and strips a trailing `/v1` for Claude Code and Antigravity.

<details>
<summary>Install or verify just the clients</summary>

```bash
bash scripts/_support/install_harnesses.sh
.cache/harness/codex-0.165.0/node_modules/.bin/codex --version
.cache/harness/claude-2.1.312/node_modules/.bin/claude --version
.cache/harness/antigravity-1.5.0/bin/agy --version
```

</details>

## Cache layout

The root `.cache/` is a **local installation**, not a directory to delete wholesale. It is ignored by Git. A new clone needs the source and any licensed inputs, not someone else's cache. A fresh full installation used about **94 GiB** on the reference host, including the six staged inputs and downloads, before research runs. Allow extra space for builds and results.

| Under `.cache/` | Contents and lifecycle |
|---|---|
| `envs/` | Three installed Conda prefixes. Keep in place; rebuild from the locks if the project moves. |
| `harness/` | Three installed clients. Restore with `bash scripts/_support/install_harnesses.sh`. |
| `software/` | [Managed software tree](chemistry_toolbox/software_management/README.md): `installations/`, `shared/` (gVisor, MPI, scientific data), `state/`, `receipts/` and internal archives. Preserve it. |
| `packages/` | The six private installation inputs. Back them up separately. **Do not** put them in `software/packages/`. |
| `models/` | `all-MiniLM-L6-v2/{model.onnx,tokenizer.json}`. Restore with the [model command](#software-and-weights). |
| `runtime/` | Semantic indexes, CLI state, `build-*.log` and `verification.json`. Preserve verification records with the run. |
| `downloads/` | Conda, pip, npm and source downloads. Reusable for rebuilds. Clean only unused packages with the relevant package manager when idle. |
| `tmp/` | Recreated for installs, jobs and checks. May contain MPI sessions, locks and `.rcb_recovery/` data. Clean only after processes exit and recovery is no longer needed. |
| `*.sock` | Process communication sockets, not installation inputs. Never remove a live socket. |

The optional pipeline separately uses `data_pipeline/.envs/`, `third_party/` and `.model_cache/` **under that directory**. The lightweight preflight above creates only an optional `.cache/preflight/` environment and run state. [Custom environment and software roots](scripts/environment/README.md) must be consistent at install and run time.

## Troubleshooting

| Symptom | Check |
|---|---|
| Build failed or slow | Inspect `.cache/runtime/build-<name>.log`. OpenMolcas downloads Libxc from GitLab. Correct the prerequisite and retry setup. For prefix mismatches use the [targeted rebuild](#reproducing-the-three-environments). |
| Sandbox fails | Check `unshare`, `ip`, `taskset` and host support for gVisor. An offline preflight does not start the sandbox. |
| Missing chemistry program | Inspect `verification.json` and [required bundles](scripts/environment/NATIVE.md); query `list_software` with `available_only=true`. |
| API errors | Verify base URL, model ID, client protocol and quota independently for research and grading. Preserve the run for recovery. |

<details>
<summary>Repeat installation checks without reinstalling</summary>

The last command checks the **full** resource set, including archive and per-variant hashes. Skip it on public-only installations.

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
"$PY" chemistry_toolbox/scripts/verify_toolbox.py --smoke --no-write
"$PY" chemistry_toolbox/scripts/configure_toolbox_resources.py --verify-only --no-write
```

</details>

## License

The benchmark code is distributed under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses. When reporting results, record the revision, task IDs, mode, model and client versions, effort, budgets, catalog hash, available backends and judge settings.
