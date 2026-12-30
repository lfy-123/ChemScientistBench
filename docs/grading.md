# Grading

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/grading.md)

[Environment](setup.md) · [Software and weights](software.md) · [Run evaluations](run.md) · **Grading** · [Repository map](architecture.md)

## From research to a score

Each question is worth **100 points**. Judges evaluate the evidence for each scientific claim. The 40 questions have 280 criteria in total, with 3–13 per question. The number of jobs earns no credit.

For example, [T03](tasks.md#how-t03-is-scored) asks the agent to connect competing reaction pathways to product configurations and explain the preference. A product label alone cannot establish that explanation.

## Grade your own report

1. Keep the [complete run directory](run.md#outputs-and-recovery), including the report, structured results and calculation files.
2. [Configure a judge](run.md#configure-a-judge-and-run-the-paired-benchmark) and [grade a saved submission](run.md#grade-a-saved-submission). If automatic grading succeeded, go straight to the results.
3. Read the total in `scores/summary.json` and the decisions for each criterion in `scores/<judge>/round_01.json`.

The judge reads the anonymized report first and checks the structured results and calculation files when evidence is unclear, missing or contradictory. It does not rerun calculations. A failed grading attempt leaves a submission unscored.

**Mean judge SD in the study.** Each judge rated a report three times. For Claude Opus-5.5 on T03, the three judge means were 86.50, 86.83 and 89.67. Their mean was 87.67 and their sample SD was 1.74. For each agent and condition, the [results table](results.md#scores-by-research-mode) reports the arithmetic mean of the 40 task SDs. Values are rounded only for display.

[Grading and recovery](../evaluation/scoring/README.md) · [Read a submitted report](../examples/sample_report/report.md)
