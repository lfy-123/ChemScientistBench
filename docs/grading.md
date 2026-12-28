# Grading and replication

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/grading.md)

[Environment](setup.md) · [Software and weights](software.md) · [Run evaluations](run.md) · **Grading and replication** · [Repository map](architecture.md)

## From research to a score

Each run starts in an isolated workspace with **48 logical CPUs, 200 GiB RAM, 96 effective research hours and 2,000 model responses** by default. Overlapping inference and computation count once.

1. **Design the study.** The agent sees only the task's `agent_input/` files. It chooses the structures, states or competing paths to compare. It cannot search the web for the paper.
2. **Generate evidence.** The [MCP toolbox](../chemistry_toolbox/mcp/TOOL_CATALOG.md) provides 81 predefined actions across 53 software and tool families. The agent can inspect intermediate results and revise its plan.
3. **Submit the evidence.** The agent writes `report/report.md` and `report/results.json` and links its claims to the underlying calculation files.
4. **Score the claims.** The [judge](../evaluation/scoring/lightweight.py) reads the anonymized report first and checks the structured results and original files when evidence is unclear, missing or contradictory. It does not rerun calculations.

The 40 questions have **280 criteria** in total. Each question has 3–13 criteria worth 100 points together. Each criterion contributes its maximum points times the awarded fraction, subject to the task’s partial-credit rules. All 280 criteria in each main-study mode are `semantic`: the judge assesses the evidence. Only explicitly `numeric` rules trigger automated tolerance checks. Job counts earn no points. See the [worked scoring example](tasks.md#how-t03-is-scored).

## Study protocol and release defaults

Figure 4c describes the public toolkit. The paper scores were obtained with the study inventory shown below. For each run, the computational job success rate is the fraction of executed jobs that terminated normally. The reported 82.45% is the unweighted mean of these rates across 560 autonomous runs. The Spearman correlation with scientific score uses those same runs (ρ = 0.224, rounded to 0.22 in the main text).

| Setting | Main study | Public release |
|---|---|---|
| Tool inventory | 94 actions across 80 software and tool families | [81 actions across 53 software and tool families](../chemistry_toolbox/config/public_toolbox_manifest_v2.json) |
| Reporting | 1 h reserved; overruns only for finishing the report and submission | [Reminder at 2 h remaining](../chemistry_toolbox/src/research_time.py), capped at half of short budgets. [Time and response limits still apply](../evaluation/execution/network.py). |
| Grading | Three judges × three independent grades | One lightweight judge pass by default |
| Main-run effort | Medium for GPT-6-astra, GPT-6.1-sol and Claude Opus-5.5 | `medium` where supported; judge `high` |

**Main study.** Average three independent grades per judge, then weight the three judge means equally. Compute each agent’s score separately for each mode as the mean over all 40 questions.

**Expert comparison (JudgeEval).** Six judges each graded 40 reports once (eight questions × five agents). The three-judge mean agreed with experts on 74 of 80 within-question pairs. Spearman correlation with the expert scores was 0.901 for the panel and 0.925 for Qwen4-max alone.

The [published reports](results.md) are available for reading. The commands below require a complete run directory from your own evaluation. Report the software inventory, models and judge settings when comparing experiments.

## Grade one report with three judges

For a new study, use `--no-score` during research to avoid an extra default grade. Keep the saved snapshot and ledger. Set `JUDGE_API_BASE` and `JUDGE_API_KEY` for a Responses endpoint serving all three IDs. Replace the sample path and, if necessary, the IDs in **both** snippets with the exact provider names. Run from the repository root in one shell. This issues up to nine **paid grading sessions** per report.

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
RUN='workspaces/<harness>_<model>/<task>_<time>'
for judge in Qwen4-max DeepSeek-v4.1-flash GPT-6.1-sol; do
  for round in 1 2 3; do
    JUDGE_MODEL_NAME="$judge" "$PY" -m evaluation.scoring.cli \
      --workspace "$RUN" || break 2
  done
done
```

Each invocation starts a new round. After an interruption use `--workspace "$RUN" --resume` for the same judge, then run only the remaining rounds. Do not repeat the entire loop. `scores/summary.json` averages successful rounds within each judge, then weights the judge means equally.

## Compute the panel score

```bash
"$PY" - "$RUN" <<'PY'
import json, statistics, sys
from pathlib import Path
run = Path(sys.argv[1])
meta = json.loads((run / "_meta.json").read_text())
summary = json.loads((run / "scores" / "summary.json").read_text())
if summary["run_id"] != meta["run_id"]:
    raise SystemExit("Check run ID")
judges = ("Qwen4-max", "DeepSeek-v4.1-flash", "GPT-6.1-sol")
if len(set(judges)) != 3:
    raise SystemExit("Expected three distinct judge IDs")
means = []
for judge in judges:
    rounds = summary["judges"].get(judge, {})
    if set(rounds) != {"1", "2", "3"}:
        raise SystemExit(f"Check {judge}: expected rounds 1, 2, 3")
    scores = [rounds[r] for r in ("1", "2", "3")]
    means.append(statistics.mean(scores))
    print(judge, scores, means[-1])
print("Panel score:", statistics.mean(means))
PY
```

Do not average missing or failed grades. For a full benchmark, select one report per paper and mode before grading. See the [grading CLI](../evaluation/scoring/README.md).
