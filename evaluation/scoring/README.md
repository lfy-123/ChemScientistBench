# Grading a submission

[简体中文](README_zh.md) · [Grade one saved run](../../docs/run.md#grade-a-saved-submission) · [How scoring works](../../docs/grading.md)

One invocation grades one anonymized submission. The judge reads the question, rubric and report first. When a claim is unclear or unsupported, the judge checks the structured results and original files. It does not rerun jobs or award points for effort.

## Scoring inputs

Each task’s `evaluation/` directory is for the judge only.

| File | Role |
| --- | --- |
| `scoring_rules.json` | Criterion weights, partial credit and numerical tolerances |
| `reference_conclusions.json` | Reference conclusions corresponding to the criteria |
| `reference_key_points.json` | Supporting facts without separate points |
| `evidence_map.json` | Reference sources and evidence |

The criteria total 100 points. Each earns its weight times the awarded fraction. Both modes share the same 280 `semantic` criteria across 40 questions: judges assess evidence and the evaluator enforces partial-credit rules. Only `numeric` rules trigger automatic tolerance checks in the original units. An invalid verdict or API failure leaves the submission unscored.

## Saved runs

Configure the judge and use the [saved submission command](../../docs/run.md#grade-a-saved-submission) with a complete run directory. By default the judge uses the frozen task snapshot. Use `--rules` to specify a task package explicitly.

- A new invocation adds a round under `scores/<judge>/`. Use `--resume` with the same judge and task package to continue or reuse the latest verdict.
- `scores/summary.json` includes only successful rounds with the same task package hash as the published round. It averages rounds per judge, then gives each judge equal weight.
- Use `--output-dir` for separate output. With this flag, only `--publish` writes back to the run. The `--archive` mode requires output outside the archive, disallows `--publish` and does not accept the Hugging Face report archive.
