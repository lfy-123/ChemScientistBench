<p align="center">
  <img src="assets/wordmark.svg" width="760" alt="ChemScientistBench">
</p>

<h3 align="center">Can AI agents work as computational chemists?</h3>

<p align="center">
  <a href="tasks/TASK_IDS.md"><img alt="40 questions" src="https://img.shields.io/badge/Questions-40-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/tasks.md"><img alt="8 research themes" src="https://img.shields.io/badge/Themes-8-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/grading.md"><img alt="280 scoring criteria" src="https://img.shields.io/badge/Criteria-280-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/results.md"><img alt="14 agents evaluated" src="https://img.shields.io/badge/Agents-14-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README_zh.md">简体中文</a> &nbsp; | &nbsp;
  <a href="#quick-start">🚀 Quick start</a> ·
  <a href="tasks/TASK_IDS.md">🧪 Tasks</a> ·
  <a href="examples/guides/results.md">📊 Results</a> ·
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results">🤗 Reports</a> ·
  <a href="examples/custom_harness/README.md">🔌 Bring your agent</a>
</p>

**ChemScientistBench** asks AI agents to plan a study, run chemistry software and support their conclusions with computational evidence. We turned 40 research questions from 18 journals into paired experiments. In **autonomous research**, the agent chooses the methods. In **method-guided research**, it receives a plan drawn from the source paper. The question, budget and scoring criteria stay the same.

[![Two routes to the same summit: the agent chooses a path in autonomous research and receives a map in method-guided research.](assets/figure-1c.png)](assets/figure-1c.png)

## Key findings

- **Autonomous research.** Across 40 questions, the 14 agents averaged **13.54 to 64.67 out of 100**. Computational jobs succeeded 82.45% of the time on average, but job success correlated only weakly with scientific scores (Spearman ρ = 0.22).
- **Method guidance.** Six agents, selected mainly from those with lower autonomous scores, improved from **40.21 to 49.42** on average. Most of the **9.21-point gain** came from strengthening answers that had already earned partial credit.

[Full results and figures](examples/guides/results.md) · [960 reports and computational evidence](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) · [Study protocol and release defaults](examples/guides/grading.md#study-protocol-and-release-defaults)

## Quick start

### Check all 80 task packages

On Linux with [uv](https://docs.astral.sh/uv/getting-started/installation/), check both versions of all 40 questions without API keys or scientific software.

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

Expect **80** entries with `status=preflight_ready`. This checks task loading only. For a full evaluation, skip the preflight environment and follow the steps below.

### Evaluate an agent

1. [Prepare the host and install the environment](examples/guides/setup.md#prepare-the-host), then [set up scientific software and weights](examples/guides/software.md).
2. [Configure a model and run one task](examples/guides/run.md) or [connect a custom harness](examples/custom_harness/README.md).
3. [Grade a submission](examples/guides/grading.md) or [resume an interrupted run](examples/guides/run.md#outputs-and-recovery).

## Repository map

| Directory | Where to start |
| :--- | :--- |
| 🧪 [`tasks/`](tasks/) | [Task design and scoring examples](examples/guides/tasks.md) · [T01–T40 and both prompts](tasks/TASK_IDS.md) |
| 🚀 [`scripts/`](scripts/) | [Installation](scripts/setup.sh) · [Evaluation launcher](scripts/run_main40.sh) · [Options](scripts/README.md) |
| ⚙️ [`evaluation/`](evaluation/) | [Agent execution](evaluation/README.md) · [Evidence grading](evaluation/scoring/README.md) |
| 🧰 [`chemistry_toolbox/`](chemistry_toolbox/) | [Scientific tools](chemistry_toolbox/mcp/TOOL_CATALOG.md) · [Software management](chemistry_toolbox/software_management/README.md) |
| 🔌 [`examples/`](examples/) | [Guides](examples/guides/) · [Custom harness and SciAgent example](examples/custom_harness/README.md) |
| 📚 [`data_pipeline/`](data_pipeline/) | [Build new task pairs from papers](data_pipeline/README.md) |

[How the components work together →](examples/guides/architecture.md)

## License

The benchmark code is available under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses.
