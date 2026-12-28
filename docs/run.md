# Run evaluations

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/run.md)

[Environment](setup.md) · [Software and weights](software.md) · **Run evaluations** · [Grading and replication](grading.md) · [Repository map](architecture.md)

For your own agent, see [Custom harnesses](../examples/custom_harness/README.md). Research session recovery on this page applies to built-in clients.

## Configure the research agent

Use [one launcher](../scripts/run_main40.sh) for both modes. Edit its header or export the same variables. Replace the sample IDs and URLs; keep keys in the shell. The commands below use the Codex adapter with a **Responses-compatible** provider. Supply the base URL, not a URL ending in `/responses`. [Other client protocols](software.md#external-agent-clis) differ.

Codex defaults to a 500,000-token context and a 400,000-token compaction threshold. For a shorter context, adjust both on every run, including the short test. For example, append `--context-window-tokens 128000 --auto-compact-token-limit 96000` for a 128k model. Keep the threshold below the context limit.

```bash
export RCB_AGENT=codex
export RCB_MODEL='<research-model-id>'
export RCB_API_BASE='https://your-provider.example/v1'
export RCB_API_KEY
read -rsp 'Research API key: ' RCB_API_KEY
```

## Run one task

This command uses model credits. It allows 360 effective seconds, 22 responses (including 8 for reporting), 4 CPUs and 8 GiB RAM. Do not compare this short run with study scores.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score --effort medium \
  --timeout-seconds 360 --max-turns 22 --report-reserve 8 \
  --available-cpu-cores 4 --available-memory-mb 8192
```

If `status=budget_exhausted` accompanies exit code 1, check the logs at `workspace=`. This can simply mean the short budget ran out. `--resume` does not extend it.

### Full T03 run (up to 96 hours and 2,000 responses)

Run [T03 · iron-catalyzed asymmetric hydrogenation](../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) with the default research budget and no automatic grading:

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

The batch summary lists the run directory. Open `report/report.md` for the report, `report/results.json` for structured results and `outputs/execution_jobs/` for the calculation files.

## Configure a judge and run the paired benchmark

Automatic grading uses a separate **Responses** configuration, even if the same provider serves both roles. Skip these three variables if you use `--no-score`.

```bash
export JUDGE_MODEL_NAME='<judge-model-id>'
export JUDGE_API_BASE='https://your-judge.example/v1'
export JUDGE_API_KEY
read -rsp 'Judge API key: ' JUDGE_API_KEY
```

### Grade a saved submission

Configure the judge and replace `RUN` with a completed run directory. This command adds one independent grade:

```bash
RUN='workspaces/<harness>_<model>/<task>_<time>'
.cache/envs/general-modern-openmpi5/bin/python -m evaluation.scoring.cli \
  --workspace "$RUN"
```

Read the criteria and reasons in `$RUN/scores/<judge>/round_01.json` and the aggregate in `$RUN/scores/summary.json`. Repeat for a new round. Add `--resume` to continue the latest round for this judge or reuse its completed verdict.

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

The default is local, foreground and sequential: AR first, then MG. CLI flags override script settings. An invocation creates a new batch unless you use `--resume`. See the [parameter guide](../scripts/README.md).

## Outputs and recovery

```text
workspaces/<harness>_<model>/<task>_<time>/
├── config.json
├── task.md
├── data/  code/  research/
├── report/{report.md,results.json}
├── outputs/execution_jobs/
├── logs/
├── scores/<judge>/round_01.json
├── scores/summary.json
├── results.json
└── .runtime/
```
Task labels combine the mode and the first four paper ID characters, e.g. `AR-a389` or `MG-a389`. Timestamps use UTC with microseconds. `results.json` summarizes time, model usage, tools and scores. Preflight checks live in `.cache/runtime/checks/` and batch summaries in `.cache/runtime/batches/`. Use `--max-concurrent-runs` to limit simultaneous tasks.

Resume **one run** using its actual directory, not the batch. For unfinished research, restore the original `RCB_AGENT`, `RCB_MODEL`, `RCB_API_BASE` and `RCB_API_KEY`. Set `JUDGE_API_KEY` if the saved judge is enabled.

Pass `--resume` alone:

```bash
bash scripts/run_main40.sh --resume 'workspaces/<harness>_<model>/<task>_<time>'
```

If only grading failed, the completed research is reused. Missing scores are **unscored**, not zero.

**Recovery data.** Keep the run and its private `.runtime/` in place. While grading is unfinished, also retain `.cache/runtime/.judge-materials/`. Successful grading removes that session’s anonymous copy. CLI snapshots may contain credentials. Share only reviewed deliverables.

<details>
<summary>Compute paired AR and MG means from one default batch</summary>

Batch summaries are snapshots. The example follows the batch list to each current `results.json` and checks for duplicates, missing grades and unpaired tasks. For a panel, also check [round coverage](grading.md).

```bash
python3 - '.cache/runtime/batches/<batch>/results.json' <<'PY'
import json, statistics, sys
from pathlib import Path
batch = json.loads(Path(sys.argv[1]).read_text())
ar, mg = {}, {}
modes = {"autonomous_research": ar, "paper_reproduction": mg}
for entry in batch["runs"]:
    row = json.loads((Path(entry["run"]["workspace"]) / "results.json").read_text())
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

The 24 h review wakes the agent without killing the job. Queue time does not count toward this check. The separate job and research budgets still apply. A grading session can make multiple requests. See [launcher defaults](../scripts/run_main40.sh).
