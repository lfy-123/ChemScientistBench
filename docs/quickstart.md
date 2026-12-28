# Quick start

[Home](../README.md) · [All guides](README.md) · [简体中文](zh/quickstart.md) · [FAQ](faq.md)

**No installation:** [Read T03](../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md), [inspect a submitted report](../examples/sample_report/report.md) and [check what earns credit](tasks.md#how-t03-is-scored).

| Goal | Model calls | Per-run limits |
| --- | --- | --- |
| Check task packages | None | No research jobs |
| Test one agent on T03 | Paid research calls | 4 CPUs, 8 GiB, 360 effective seconds, 22 responses |
| Evaluate one task at default settings | Paid research; grading billed separately | 48 logical CPUs, 200 GiB, 96 effective hours, 2,000 responses |

## 1. Check the task packages

Use Linux with Git, Bash and [uv](https://docs.astral.sh/uv/getting-started/installation/). The first run may download Python and packages. If you already cloned the repository, run only the last line from its root.

```bash
git clone --depth 1 https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

Expect `80 tasks | both` and 80 lines containing `status=preflight_ready`. These are 40 questions in two modes. The last lines give the check summary paths. This verifies task loading only.

## 2. Prepare a live run

Both the short test and the full run require a working Linux installation. Plan for at least **120 GB of free space for installation** plus room for runs. Check [CPU and sandbox requirements](setup.md#prepare-the-host), then [install and verify the software](software.md#choose-a-software-profile).

For a built-in client, [set the model, API base URL and key](run.md#configure-the-research-agent) and stay in the same Bash session. For your own CLI, follow the [external agent example](../examples/custom_harness/README.md) instead.

## 3. Test one task

Run this from the repository root. It uses model credits, reserves 8 of 22 responses for reporting and skips grading.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

Inspect the batch summary and the run directory. If `status=budget_exhausted` accompanies exit code 1, check the logs at `workspace=`. This can simply mean the short budget ran out. `--resume` does not extend it. It tests the workflow; it is not a leaderboard result. If the sandbox or API fails, see [troubleshooting](setup.md#troubleshooting).

## 4. Evaluate and score T03

When ready, start a **new** T03 run with the default budget. This does not launch the other 79 packages.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

After completion, read `report/report.md` and `report/results.json` in the run directory. [Configure the judge](run.md#configure-a-judge-and-run-the-paired-benchmark) and [grade that workspace](run.md#grade-a-saved-submission). Open `scores/summary.json` for the score. An ungraded run has no score, not a zero.

Before [running all 40 pairs](run.md#run-both-modes), review [how public defaults differ from the study](grading.md#study-protocol-and-release-defaults).
