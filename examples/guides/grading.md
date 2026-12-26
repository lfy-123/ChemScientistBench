# Grading and replication

[ChemScientistBench](../../README.md) · [简体中文](grading_zh.md)

[Environment](setup.md) · [Software and weights](software.md) · [Run evaluations](run.md) · **Grading and replication** · [Repository map](architecture.md)

The [judge](../../evaluation/scoring/lightweight.py) reads the report first. For unclear or conflicting claims it checks the underlying results and calculation files. It does not rerun calculations. Each criterion contributes its maximum points times the awarded fraction, subject to the task's partial-credit and numerical rules. Job counts do not earn points.

## Study protocol and release defaults

| Setting | Main study | Public release |
|---|---|---|
| Tool catalog | 94 actions / 80 families | [81 actions / 53 families](../../chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| Reporting | 1 h reserved; overruns only for finishing the report and submission | [Reminder at 2 h remaining](../../chemistry_toolbox/src/research_time.py), capped at half of short budgets. [Time and response limits still apply](../../evaluation/execution/network.py). |
| Grading | Three judges × three independent grades | One lightweight judge pass by default |
| Main-run effort | Medium for GPT-6-astra, GPT-6.1-sol and Claude Opus-5.5 | `medium` where supported; judge `high` |

**Main study.** Average three independent grades per judge, then weight the three judge means equally. Compute each agent’s score separately for each mode as the mean over all 40 questions.

**Expert comparison (JudgeEval).** Six judges each graded 40 reports once (eight questions × five agents). The three-judge mean agreed with experts on 74 of 80 within-question pairs. Spearman correlation with the expert scores was 0.901 for the panel and 0.925 for Qwen4-max alone.

The repository includes the tasks and scoring code, but not the complete set of original submissions and verdicts. Use your saved runs for the commands below. Report the software inventory, models and judge settings when comparing experiments.

## Grade one report with three judges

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

## Compute the panel score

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

Do not average missing or failed grades. For a full benchmark, select one report per paper and mode before grading. See the [grading CLI](../../evaluation/scoring/README.md).
