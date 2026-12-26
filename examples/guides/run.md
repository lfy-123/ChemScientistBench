# Run evaluations

[ChemScientistBench](../../README.md) · [简体中文](run_zh.md)

[Environment](setup.md) · [Software and weights](software.md) · **Run evaluations** · [Grading and replication](grading.md) · [Repository map](architecture.md)

For your own agent, see [Custom harnesses](../custom_harness/README.md). Research session recovery on this page applies to built-in clients.

## Configure the research agent

Use [one launcher](../../scripts/run_main40.sh) for both modes. Edit its header or export the same variables. Replace the sample IDs and URLs; keep keys in the shell. The commands below use the Codex adapter with a **Responses-compatible** provider. Supply the base URL, not a URL ending in `/responses`. [Other client protocols](software.md#external-agent-clis) differ.

```bash
export RCB_AGENT=codex
export RCB_MODEL='<research-model-id>'
export RCB_API_BASE='https://your-provider.example/v1'
read -rsp 'Research API key: ' RCB_API_KEY
export RCB_API_KEY
```

## Run one task

Run [T03 · iron-catalyzed asymmetric hydrogenation](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) with the default research budget and no automatic grading:

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

The batch summary lists the run directory. Open `report/report.md` for the report, `report/results.json` for structured results and `outputs/execution_jobs/` for the calculation files.

<details>
<summary>Optional: check the API and job submission on a small budget</summary>

This command uses model credits. It allows 360 effective seconds, 22 responses (including 8 for reporting), 4 CPUs and 8 GiB RAM. Do not compare this short run with study scores.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

If the status is `budget_exhausted`, start a new run with the default budget. `--resume` does not extend the budget.

</details>

## Configure a judge and run the paired benchmark

Automatic grading uses a separate **Responses** configuration, even if the same provider serves both roles. Skip these three variables if you use `--no-score`.

```bash
export JUDGE_MODEL_NAME='<judge-model-id>'
export JUDGE_API_BASE='https://your-judge.example/v1'
read -rsp 'Judge API key: ' JUDGE_API_KEY
export JUDGE_API_KEY
```

### Grade a saved submission

Set `RUN` to a `completed` run directory. This command grades the submission once, saves a separate verdict and leaves the published score unchanged:

```bash
RUN='workspaces/main40/<id>/cli_runs/<batch>/<run>'
CHECK="workspaces/panels/$(basename "$RUN")/single"
.cache/envs/general-modern-openmpi5/bin/python -m evaluation.scoring.cli \
  --workspace "$RUN" --output-dir "$CHECK" --resume
```

Read `status` and `score` from `$CHECK/verdict.json`. A status of `scored` indicates success. Repeating the command reuses a completed verdict. Use a new directory for a different judge.

### Run both modes

Start 80 research runs. Each run is graded automatically once it reaches `completed`.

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

The default is local, foreground and sequential: AR first, then MG. CLI flags override script settings. An invocation creates a new batch unless you use `--resume`. See the [parameter guide](../../scripts/README.md).

## Outputs and recovery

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

**Keep recovery data in place.** Preserve the entire batch and `workspaces/.judge-materials/`. The grading directories contain [absolute symlinks](../../evaluation/scoring/blind.py) named `evidence` and `initial` pointing to evidence and sessions there. The standalone examples also write to `workspaces/panels/`. Recovery files and CLI snapshots can contain credentials. Share only reviewed outputs.

<details>
<summary>Compute paired AR and MG means from one default batch</summary>

`summary.mean_score` mixes all scored runs in a batch. For a single agent with one published grade per task and mode, replace the path below. The check rejects missing grades, repeated runs and unmatched IDs. For separately graded panels, use the [panel scores](grading.md) instead of the published single grades.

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

## Evaluation protocol

| Per-run default | Value |
|---|---|
| Effective time | 96 h, union of model inference and scientific computation; overlaps count once |
| Compute | 48 logical CPUs, 204,800 MiB RAM, 0 GPUs |
| Model responses | 2,000 total, including 100 reserved for reporting |
| Context / automatic compaction | 500,000 / 400,000 tokens where supported |
| Long-running job | Review after 24 h of execution. If continued, the next interval starts when the agent returns to waiting. |
| Wait heartbeat | 48 h without an earlier update |

The 24 h review wakes the agent without killing the job. Queue time does not count toward this check. The separate job and research budgets still apply. A grading session can make multiple requests. See [launcher defaults](../../scripts/run_main40.sh).
