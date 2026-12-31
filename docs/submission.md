# Submit results to the leaderboard

[简体中文](zh/submission.md) · [Submission form](https://lfy-123.github.io/ChemScientistBench/submit.html) · [Run the benchmark](run.md)

You can apply with just the exported `results.json`, a display name and a GitHub account. Keep the matching `submission.zip` locally for review. No separate toolkit, storage account or API key is needed to package a fully scored experiment.

## 1. Select the runs

Use the same environment as the [evaluation](setup.md). Run the commands below in a single Bash session at the repository root. If your checkout predates [the script](../scripts/submission.sh), update your checkout first. Set `CSB_SUBMISSION_PYTHON` to the benchmark Python executable if the tool cannot find your environment.

Replace the example directory with the **parent of the per-task run folders**. Set `MODE=ar` for autonomous research or `MODE=mg` for method-guided research. Run this block again when switching modes so the output path changes too.

```bash
RUNS="workspaces/claude_deepseek-v4.1-flash"
MODE=ar
OUT="submissions/$MODE"
bash scripts/submission.sh check --workspace "$RUNS" --mode "$MODE"
```

Each row lists a task, the three judge counts, the original score (reference only), the recomputed score, SD, status and run ID. A complete batch has T01 through T40 exactly once, each with `3/3 3/3 3/3`, and ends with `Ready for evidence checks`. If so, skip to step 3.

## 2. Fill missing judge rounds only if needed

```bash
bash scripts/submission.sh score --workspace "$RUNS" --mode "$MODE" --dry-run
```

The dry run lists missing rounds for eligible runs. If a run is unfinished or its report is missing, resolve that before scoring. Inspect any excluded rounds in the check output. `0 missing rounds` alone does not guarantee that all 40 tasks are present.

Configure only the judges that need to run. Supply the API **base URL** and key through the environment or fill in the corresponding fields in a private copy of the script. When using a private copy, invoke that copy for scoring. Keep keys out of Git, issues and evidence packages.

| Judge | Required model | Base URL variable | Key variable |
|---|---|---|---|
| GPT | `gpt-6.1-sol` | `CSB_JUDGE_GPT_API_URL` | `CSB_JUDGE_GPT_API_KEY` |
| DeepSeek | `deepseek-v4.1-flash` | `CSB_JUDGE_DEEPSEEK_API_URL` | `CSB_JUDGE_DEEPSEEK_API_KEY` |
| Qwen | `qwen4-max` | `CSB_JUDGE_QWEN_API_URL` | `CSB_JUDGE_QWEN_API_KEY` |

Only the following `score` command makes paid judge calls. It runs up to three jobs concurrently. Use `--workers 1` for sequential grading.

```bash
bash scripts/submission.sh score --workspace "$RUNS" --mode "$MODE" --workers 3
bash scripts/submission.sh check --workspace "$RUNS" --mode "$MODE"
```

The first three valid rounds per judge count. The tool checks the saved report and frozen task snapshot, excludes invalid or repeated verdicts, and stores extra rounds in `.cache/submission-grading/`. Rerunning the command reuses successful rounds. It does not overwrite the original workspace scores. Custom judge model names are for drafts only.

## 3. Package and verify

Choose a **new** output directory outside your workspaces. The following commands run locally; neither calls a judge nor uploads files.

```bash
bash scripts/submission.sh package --workspace "$RUNS" --mode "$MODE" --strict --output "$OUT"
bash scripts/submission.sh verify "$OUT/submission.zip"
```

Look for `ready_for_review`, `40` tasks and `360` rounds in the verification output. Each export contains:

| File | Purpose |
|---|---|
| `results.json` | Select this file on the website. The single-task files in your workspace and `report/` are different. |
| `submission.zip` | Keep for review. Includes the same JSON, reports, tool traces, calculation files, judge records, and a checksum manifest. |
| `results.xlsx` | Optional local workbook, generated when `openpyxl` is available. |

For practice, omit `--strict` and choose a different output directory. Use `--scores-only` for a lightweight draft, or `--reuse-evidence previous/submission.zip` to reuse matching evidence from a trusted full draft. Neither option produces a reviewable entry.

## 4. Request review on GitHub

1. Open the [submission form](https://lfy-123.github.io/ChemScientistBench/submit.html). Drop the exported `results.json` into the first field. If you ran the benchmark remotely, this is the only file you need to bring to your browser.
2. Check the model, harness, mode, effort, mean and judge SD. Type your leaderboard display name. Affiliation, project URL and evidence URL are optional. No hosting account is required.
3. Select **Continue to GitHub**. Sign in and review the public draft, including the per-task score table and the SHA-256 of the original JSON. The browser sends the summary and any optional fields you enter, not the JSON or ZIP files.
4. Click **Create**. Keep the issue link and the exact exported files. Closing the draft without creating the issue does not notify the maintainers.
5. During review, provide the matching full ZIP as agreed with the maintainers in the issue. If you already have a public download URL, you can include it with your application. Inspect the files for private data before sharing. Never share credentials, caches or the whole workspace.

The reviewers use the **Results SHA-256** from the issue to match the package, check member checksums and recompute scores from the original judge records:

```bash
bash scripts/submission.sh verify "$OUT/submission.zip" --results-sha256 "<Results SHA-256>"
```

Reviewers also inspect the evidence, provenance and resource budgets. Filing an issue does not automatically add a result to the leaderboard.

## Common problems

| Message | What to do |
|---|---|
| `No AR or MG workspaces found` | Point to the parent of the `AR-…` or `MG-…` folders and check the mode. |
| `duplicate task` | Pass `--run RUN_ID` once for each run in a single replicate, using the same selection in check, score and package. Do not mix replicates or select by best score. |
| `mixed models, modes, effort or budgets` | Use a single configuration, including the same harness and resource limits. |
| `not_finished` or `active_jobs` | [Resume the run](run.md#outputs-and-recovery) or wait for it to finish. Completed and budget-exhausted runs require a valid report. |
| Historical task or missing evidence | Use the current task release and the original evidence. Do not transfer scores to a different task snapshot. |
| `Choose a new directory` | Set a fresh path such as `OUT=submissions/ar-2` and repeat step 3. |

**Scoring.** Average each judge's three scores. Compute the mean and sample standard deviation of the three judge means for each task. The leaderboard reports the arithmetic mean of the 40 task scores and the arithmetic mean of the 40 task SDs. Missing scores are never treated as zero.
