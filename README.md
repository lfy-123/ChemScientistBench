<p align="center">
  <img src="assets/wordmark.svg" width="680" alt="ChemScientistBench">
</p>

<h3 align="center">Can AI agents work as computational chemists?</h3>

<p align="center">
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="docs/tasks.md">Tasks</a> ·
  <a href="docs/results.md">Results</a> ·
  <a href="https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results">Reports</a> ·
  <a href="docs/README.md">Docs</a> ·
  <a href="README_zh.md">简体中文</a>
</p>

**ChemScientistBench** challenges your agent to answer **40 computational chemistry questions drawn from 18 journals**. The agent designs a study, runs calculations and submits a report. Each scientific claim earns credit for the evidence behind it.

**How much does a research plan help?** Give the same agent the same question twice, once with a plan from the original paper and once without. Both runs use the same budget and scoring criteria.

<p align="center">
  <a href="assets/figure-1c.png"><img src="assets/figure-1c.png" width="720" alt="Two routes to the same goal: the agent chooses a path or follows a research plan."></a>
</p>

## T03: Which enantiomer forms preferentially?

An iron-catalyzed reaction yields two mirror-image forms of an alcohol in an **86:14** ratio. **Is the major product R or S?**

Start with [the question your agent sees](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md). In **autonomous research**, the agent decides which reaction pathways to compare. In **method-guided research**, it also gets [this plan](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md). To earn full credit, it must connect the pathways to the products and explain why one is favored.

[See the 100-point rubric](docs/tasks.md#how-t03-is-scored) · [Explore all 40 questions](docs/tasks.md#task-atlas)

## Key findings

- **How far can agents get on their own?** The best of 14 agents averaged **64.67/100** across all 40 questions.
- **Do successful calculations mean good science?** Job success correlated only weakly with scientific scores (Spearman **ρ = 0.22**). On [T22](docs/results.md#t22), one agent completed 307 of 318 jobs but scored **29.20/100**. It computed reaction energies but never compared the barriers that determine which pathway is faster.
- **What changes with a plan?** Six agents, selected mainly for lower autonomous scores, gained **9.21 points** on average with method guidance.

[Compare all agents](docs/results.md) · [Download 960 reports and their evidence](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results)

The study used a larger toolkit and more grading rounds than the public defaults. [Check the differences before comparing scores](docs/grading.md#study-protocol-and-release-defaults).

## Quick start

**No installation:** [Open T03](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) and [read its scoring criteria](docs/tasks.md#how-t03-is-scored) right here on GitHub.

**Check all 80 task packages** on Linux with Git, Bash and [uv](https://docs.astral.sh/uv/getting-started/installation/). The first run downloads Python and dependencies as needed. No API key or chemistry software is required.

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

Look for `80 tasks | both` and **80** lines with `status=preflight_ready`. This checks that both versions of every question load. It makes no model calls and produces no scores.

**Run your agent on T03:**

1. [Check the Linux host](docs/setup.md#prepare-the-host) and [install the scientific software](docs/software.md#choose-a-software-profile).
2. [Configure a model and run T03](docs/run.md#configure-the-research-agent) or [connect your own agent](examples/custom_harness/README.md). A live run uses model credits.
3. Open `report/report.md` in the run directory, then [grade the submission](docs/run.md#grade-a-saved-submission).

## Documentation

| I want to… | Start here |
| --- | --- |
| Find a question from the paper | [Task IDs, prompts and plans](tasks/TASK_IDS.md) |
| Compare the two research modes | [Run both modes](docs/run.md#run-both-modes) · [Scoring protocol](docs/grading.md) |
| Extend the benchmark | [Build tasks from papers](data_pipeline/README.md) · [Repository map](docs/architecture.md) |

[All guides](docs/README.md) · [Agent examples](examples/README.md)

## License

The benchmark code is available under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses.
