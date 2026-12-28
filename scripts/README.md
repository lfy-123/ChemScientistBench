# Evaluation launcher

[简体中文](README_zh.md) · [Quick start](../docs/quickstart.md) · [Installation](../docs/setup.md) · [Software profiles](../docs/software.md)

Run [run_main40.sh](run_main40.sh) in Bash from the repository root. Its `params` array sets defaults. [run_main40.py](run_main40.py) validates the 40 pairs, applies command-line overrides and schedules local runs. With no task filters, a live invocation starts **80 runs**. The [additional tasks](../tasks/README.md#additional-tasks) use the generic CLI.

## Select tasks

After [model configuration](../docs/run.md#configure-the-research-agent), start with one autonomous task without a judge:

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

| Arguments after `bash scripts/run_main40.sh` | Research runs at one repeat |
| --- | ---: |
| `--dry-run` | 0 (preflight only) |
| `--paper-id paper_6d19b537a0030e5a --mode autonomous_research` | 1 |
| `--paper-id paper_6d19b537a0030e5a` | 2 |
| `--mode autonomous_research` or `--mode method_guided` | 40 |
| No filters | 80 |

Live runs require [judge settings](../docs/run.md#configure-a-judge-and-run-the-paired-benchmark) unless you pass `--no-score`. AR runs before MG; MG appears as `paper_reproduction` in logs. Each invocation creates a new batch unless you [resume a built-in client](../docs/run.md#outputs-and-recovery).

## Options

| Option | Default | Meaning |
| --- | ---: | --- |
| `--timeout-seconds` | 345600 | 96 effective research hours. Overlapping inference and computation count once. |
| `--available-cpu-cores` | 48 | Logical cores per run |
| `--available-memory-mb` | 204800 | 200 GiB per run; GPU count defaults to zero |
| `--max-turns` | 2000 | Model responses per run |
| `--report-reserve` | 100 | Responses reserved for reporting; must be below the turn limit |
| `--effort` / `--judge-effort` | medium / high | Research and judge reasoning effort |
| `--max-concurrent-runs` | 1 | Local concurrency; budget resources per run |
| `--repeats` | 1 | Independent research runs per task and mode, not grading rounds |
| `--job-review-seconds` | 86400 | Wake the agent to review a running job without terminating it |
| `--job-wait-heartbeat-seconds` | 172800 | Heartbeat if no earlier event occurs |

Use `bash scripts/run_main40.sh --help` for all options. The launcher uses `RCB_PYTHON` when set, otherwise the general environment’s Python, falling back to `python3`. OpenCode and distributed settings at the end of the script are for the generic CLI only.

For [external clients](../examples/custom_harness/README.md), place all benchmark flags **before** `--external-command`. External research sessions cannot resume. See [output paths and recovery](../docs/run.md#outputs-and-recovery) for built-in clients.
