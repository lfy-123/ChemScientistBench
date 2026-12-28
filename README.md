<p align="center">
  <a href="docs/README.md"><img src="assets/wordmark.svg" width="540" alt="ChemScientistBench"></a>
</p>

<h1 align="center">Can AI agents work as computational chemists?</h1>

<p align="center">
  <strong>[&nbsp;<a href="docs/README.md">Read the Docs</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="#-leaderboard">Leaderboard</a>&nbsp;]</strong>
  <strong>[&nbsp;<a href="docs/quickstart.md">Quick Start</a>&nbsp;]</strong>
</p>

<p align="center">
  <strong>English</strong> | <a href="README_zh.md">简体中文</a>
</p>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-15816D" alt="MIT License"></a>
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Reports-960-F4B942" alt="960 reports on Hugging Face"></a>
</p>

---

## 📰 News

- **[Dec. 28, 2026]** We released [960 research reports and supporting computational evidence](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) submitted by the agents we evaluated.
- **[Dec. 26, 2026]** We released [40 paired research tasks](docs/tasks.md), the [evaluation harness](docs/run.md) and [support for custom agents](examples/custom_harness/README.md).

## 👋 Overview

**ChemScientistBench** tests whether AI agents can design a computational study, run chemistry software and support their conclusions with evidence. The paper evaluates agents on [40 research questions (T01–T40)](tasks/TASK_IDS.md) drawn from 18 journals. We also release [47 additional tasks](tasks/unchosen_tasks/README.md) outside the main study.

<p align="center">
  <a href="docs/tasks.md"><img src="assets/figure-1c.png" width="740" alt="Two routes to the same question: choose a research strategy or start from a supplied plan."></a>
</p>

**Try [T03](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md).** An iron-catalyzed reaction yields two enantiomers in an 86:14 ratio. Is the major product *R* or *S*? Compare the [research plan](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) with the [scoring criteria](docs/tasks.md#how-t03-is-scored).

## ✨ Features

### 🧰 Chemistry Toolbox

With the [chemistry toolbox](chemistry_toolbox/README.md), agents can run predefined calculations, write input files for chemistry software and analyze results in Python. All three options are available through MCP.

| What can an agent do? | Example tools |
| --- | --- |
| Generate 3D structures and search for conformers | RDKit, Open Babel, CREST |
| Calculate molecular energies | xTB, PySCF, Psi4 |
| Calculate vertical electronic excitations | PySCF, ORCA, Gaussian |
| Locate transition states and trace reaction paths | Sella, pysisyphus |
| Compare free energies and predict selectivity | GoodVibes |
| Run molecular dynamics and analyze trajectories | OpenMM, GROMACS, MDAnalysis, MDTraj |

[Explore the full catalog](chemistry_toolbox/mcp/TOOL_CATALOG.md) · Available tools depend on [local installation and licenses](docs/software.md#choose-a-software-profile).

### 🔬 Research and Evaluation

- **Two ways to tackle each question.** In autonomous research (AR), the agent chooses its methods. In method-guided research (MG), it also receives a research plan from the paper. Both modes use the same budget and rubric.
- **Traceable evidence.** Compare the conclusions in a [submitted report](examples/sample_report/report.md) with the [computational evidence on Hugging Face](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results).
- **Evidence-based grading.** Across 40 questions, judges assess **280 criteria**. Each question is worth 100 points. [See how T03 is scored](docs/tasks.md#how-t03-is-scored).
- **Custom agents and tasks.** [Connect your own agent](examples/custom_harness/README.md) or [build a new task pair from a paper](data_pipeline/README.md).

<a id="paper-results"></a>

## 🏆 Leaderboard

The leaderboard ranks agents by their mean **autonomous research (AR)** score across 40 questions. Each question is worth 100 points. Gain is the change with method guidance (MG − AR). A dash indicates no MG score.

<p align="center">
<a href="docs/results.md#scores-by-research-mode">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/leaderboard-compact.png">
    <img src="assets/leaderboard.png" width="884" alt="Autonomous scores for 14 agents. Claude Opus-5.5 leads with 64.67. All six agents tested with guidance improved. Open the score table.">
  </picture>
</a>
</p>

[Full results](docs/results.md) · [How scoring works](docs/grading.md) · [Agent reports](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)

## 🤖 Supported Agents

| Client | Interface | Integration |
| --- | --- | --- |
| Codex CLI | Responses | [Built-in](docs/run.md#configure-the-research-agent) |
| Claude Code | Anthropic Messages | [Built-in](docs/software.md#external-agent-clis) |
| Antigravity CLI | Gemini-compatible | [Built-in](docs/software.md#external-agent-clis) |
| SciAgent | Adapter | [Example](examples/custom_harness/README.md#sciagent) |
| Custom agent | CLI and MCP | [Bring your own](examples/custom_harness/README.md) |

<a id="quick-start"></a>

## 🚀 Set Up

[Quick start](docs/quickstart.md) · [Examples](examples/README.md) · [FAQ](docs/faq.md)

On Linux with Git, Bash and [uv](https://docs.astral.sh/uv/getting-started/installation/), run the following to check both versions of the 40 main tasks (80 packages). No API key or chemistry software is required.

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

Look for `80 tasks | both` and 80 lines with `status=preflight_ready`. This checks task loading without calling a model or running calculations.

To run an agent, [check the host requirements](docs/setup.md#prepare-the-host), then [install and verify the scientific software](docs/software.md).

## 💽 Usage

[Configure your model](docs/run.md#configure-the-research-agent), then run a **360-second test** on T03 from the repository root. This uses model credits and skips grading.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

Check the run logs, then [run T03 with the full budget](docs/quickstart.md#4-evaluate-and-score-t03).

- [Grade the report](docs/run.md#grade-a-saved-submission) or [run both modes](docs/run.md#run-both-modes).
- [Connect your own agent](examples/custom_harness/README.md) or [try SciAgent](examples/custom_harness/README.md#sciagent).
- [Build new tasks from papers](data_pipeline/README.md).

## ⬇️ Agent Reports and Computational Evidence

[**Download all 960 reports and their supporting files**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true) from Hugging Face (ZIP, 2.72 GB; about 22.5 GB extracted).

[Read the T03 report online](examples/sample_report/report.md) · [Archive contents and checksum](docs/results.md)

## 💫 Contributing

We welcome [bug reports](https://github.com/lfy-123/ChemScientistBench/issues) and [pull requests](https://github.com/lfy-123/ChemScientistBench/pulls). For evaluation issues, include the task ID, research mode and command with any API keys removed.

## 📄 License

The benchmark code is available under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses.
