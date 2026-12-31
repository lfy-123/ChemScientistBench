# Submit results to the leaderboard

[简体中文](zh/submission.md) · [Submission form](https://lfy-123.github.io/ChemScientistBench/submit.html) · [Run the benchmark](run.md)

Submit one model’s results for the website leaderboard. The website validates `results.json`; include the requested attachments or the Hugging Face link in the same GitHub issue.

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
| `submission.zip` | Complete archive. Use this file for Hugging Face, or attach it directly when there is no `upload/` directory. Includes the same JSON, reports, structured findings, selected molecular geometries, tool timelines, judge scores and available rationales. Raw calculation directories are excluded. |
| `results.xlsx` | Optional local workbook, generated when `openpyxl` is available. |

The viewer uses the agent’s structured report for decisions and quantitative results. It shows up to 100 frames from referenced XYZ files and up to three thumbnails from referenced PNG/JPEG files when Pillow is installed. Visuals are limited by file size and availability. The timeline keeps selected calculation settings and job references; it does not contain full requests or raw program output. Review the package before sharing it publicly.

For practice, omit `--strict` and choose a different output directory. Use `--scores-only` for a lightweight draft, or `--reuse-evidence previous/submission.zip` to reuse matching evidence from a trusted draft in the current format. Neither option produces a reviewable entry.

## 4. Submit to the website leaderboard

1. Open the [submission page](https://lfy-123.github.io/ChemScientistBench/submit.html) and select the exported `results.json`. The browser validates the scores locally. Check the model, harness, mode, effort and scores, then enter your display name.
2. Choose **GitHub attachments** or **Hugging Face link**. For the latter, paste the public file URL before continuing. Select **Continue to GitHub** and sign in. Check the prefilled scores and **Results SHA-256**. If the fields are blank, return to the website after signing in and reopen the form.
3. Check the prefilled link or attach exactly the files listed on the website, all from one export. Do not rename, extract or edit them. The archive already includes the selected `results.json`. Check that the reports can be shared publicly. Click **Create** after every upload finishes.
4. Keep the issue URL to follow the review. Only approved results appear on the [leaderboard](https://lfy-123.github.io/ChemScientistBench/leaderboard.html).

### Upload limits and verification

The project accepts **up to 512 MB by Hugging Face link** or **96 MB via GitHub attachments** (1 MB = 1,000,000 bytes). GitHub accepts [25 MB per ZIP](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema#upload). The website reads `results.json` locally (up to 16 MiB) and opens the correct issue form.

| Complete ZIP | Attach to one issue |
|---|---|
| Up to 25 MB | `submission.zip` or a public Hugging Face link. |
| Over 25 MB to 96 MB | A public Hugging Face link or all 2–4 ZIPs in `upload/`, starting with `submission-01.zip`. |
| Over 96 MB to 512 MB | Public Hugging Face file link only. |
| Over 512 MB | Export stops. Check the source reports for large embedded files. Do not upload an incomplete result. |

**Hugging Face (any size up to 512 MB):** upload the original `submission.zip` from the output directory, not the numbered parts. Use a public file page or a direct download link such as `https://huggingface.co/datasets/OWNER/REPO/resolve/main/submission.zip`. Use a commit revision instead of `main` to pin the file. The form checks URL format only. Test the link while signed out. Keep it accessible without login or tokens.

**Maintainers:** download the full linked ZIP or all attachments to one empty directory. Preserve the original filenames. Run the command below from the benchmark root, using the path to the single ZIP or the first numbered part. The verifier automatically joins parts in temporary storage, checks the archive and the issue's **Results SHA-256**, and recomputes all 360 scores. Missing, mismatched and damaged parts block approval.

```bash
# Single ZIP or a full download from Hugging Face
bash scripts/submission.sh verify path/to/submission.zip --results-sha256 "<Results SHA-256>"

# Multipart: specify the first ZIP
bash scripts/submission.sh verify path/to/submission-01.zip --results-sha256 "<Results SHA-256>"
```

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
