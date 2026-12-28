<p align="center">
  <a href="docs/README.md"><img src="assets/wordmark.svg" width="540" alt="ChemScientistBench"></a>
</p>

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

Code and evaluation tasks for **Can AI agents work as computational chemists?**

The main study used [40 evaluation tasks (T01–T40)](tasks/TASK_IDS.md). We also release [47 additional tasks](tasks/unchosen_tasks/README.md) that were not used in the main study.

## 📰 News

- **[Dec. 28, 2026]** We released [960 research reports and supporting computational evidence](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) submitted by the agents we evaluated.
- **[Dec. 26, 2026]** We released [40 paired research tasks](docs/tasks.md), the [evaluation harness](docs/run.md) and [support for custom agents](examples/custom_harness/README.md).

## 👋 Overview

**ChemScientistBench** evaluates AI agents on 40 computational chemistry questions drawn from 18 journals. Given a question and experimental data, an agent designs a study, runs chemistry software and submits a report with evidence for each conclusion.


<p align="center">
  <a href="docs/tasks.md"><img src="assets/figure-1c.png" width="740" alt="Two routes to the same question: choose a research strategy or start from a supplied plan."></a>
</p>

**Try [T03](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md).** An iron-catalyzed reaction yields two enantiomers in an 86:14 ratio. Is the major product *R* or *S*? Compare the [research plan](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) with the [scoring criteria](docs/tasks.md#how-t03-is-scored).

## ✨ Features

- **End-to-end research.** Design a study, run [chemistry tools](chemistry_toolbox/mcp/TOOL_CATALOG.md) and submit a [research report](examples/sample_report/README.md).
- **Paired tasks.** The agent chooses methods in autonomous research (AR). Method guidance (MG) adds a plan from the paper, with the same budget and rubric.
- **Evidence-based grading.** [Judges](docs/grading.md) check each claim against its computational evidence. The criteria total 100 points.

<a id="paper-results"></a>

## 🏆 Leaderboard

Agents are ranked by mean **AR score** across 40 questions, out of 100. Six agents, selected mainly for lower AR scores, also ran with guidance. Gain is MG − AR in points. A dash means the agent did not participate in MG.

<p align="center">
<a href="docs/results.md#scores-by-research-mode">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/leaderboard-compact.png">
    <img src="assets/leaderboard.png" width="884" alt="Autonomous scores for 14 agents. Claude Opus-5.5 leads with 64.67. All six agents tested with guidance improved. Open the score table.">
  </picture>
</a>
</p>

[Full results](docs/results.md) · [Study protocol vs. public defaults](docs/grading.md#study-protocol-and-release-defaults) · [Agent reports](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)

> [!NOTE]
> These are paper results. The public release uses fewer tools and one grade by default. The study used three grades from each of three judges. [Check the protocol before comparing scores](docs/grading.md#study-protocol-and-release-defaults).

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

On Linux with Git, Bash and [uv](https://docs.astral.sh/uv/getting-started/installation/), run the following to check all 80 task packages. No API key or chemistry software is required.

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

Look for `80 tasks | both` and 80 lines with `status=preflight_ready`. This checks task loading without calling a model or running calculations.

To run an agent, [check the host requirements](docs/setup.md#prepare-the-host), then [install and verify the scientific software](docs/software.md).

## 💽 Usage

Default limits per run are 48 logical CPUs, 200 GiB, 96 effective hours and 2,000 model responses. Start with a [360-second test](docs/quickstart.md) to check your setup.

[Configure your model](docs/run.md#configure-the-research-agent), then test T03 in autonomous mode from the repository root. This uses model credits and skips automatic grading.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

Check the run logs. If the short budget runs out, [start a full T03 run](docs/quickstart.md). Once the report is complete, you can:

- [Grade the report](docs/run.md#grade-a-saved-submission) or [run both modes](docs/run.md#run-both-modes).
- [Connect your own agent](examples/custom_harness/README.md) or [try SciAgent](examples/custom_harness/README.md#sciagent).
- [Build new tasks from papers](data_pipeline/README.md).

## ⬇️ Downloads

[Read T03 online](examples/sample_report/README.md) · [What’s in the archive](docs/results.md) · About 22.5 GB extracted.

[Download from Hugging Face](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true) (ZIP, 2.72 GB). The archive contains 960 research reports and the computational evidence submitted by the evaluated agents.

## 💫 Contributing

We welcome [bug reports](https://github.com/lfy-123/ChemScientistBench/issues) and [pull requests](https://github.com/lfy-123/ChemScientistBench/pulls). For evaluation issues, include the task ID, research mode and command with any API keys removed.

## 📄 License

The benchmark code is available under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses.
