# Paper results and agent reports

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/results.md) · [Task design](tasks.md) · [Grading](grading.md)

The archive contains **960 research reports and supporting computational evidence** submitted by the evaluated agents. The leaderboard uses 560 autonomous and 240 method-guided reports. The archive also includes 160 supplementary reports.

[**Download from Hugging Face**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true) (ZIP, 2.72 GB)

[Read the T03 report online](../examples/sample_report/report.md) · [Reading guide](../examples/sample_report/README.md)

Allow about 22.5 GB for the extracted files. To [grade a submission](run.md#grade-a-saved-submission), you need the complete run workspace.

<a id="scores"></a>

## Find a score

[Download Supplementary Data 1 (Excel)](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true) without the report archive. To check the 29.20 score on T22, filter the research sheets by `Task ID = T22`, `Agent = MiniMax-M3` and `Research mode = Autonomous research`.

| Worksheet | What to look for |
| --- | --- |
| S4 Autonomous Research / S7 Method-Guided Research | Scientific score for each report in the two modes |
| S5 Resource Use | Total jobs, jobs completed normally and other resource use |
| Criterion Scores (Three Judges) | Points available, individual judges’ scores and the aggregate for each criterion |
| JudgeEval / Expert Scores by Item | Judge evaluation results and expert scores by item |

[Follow the scores through three case studies](../examples/cases/README.md)

## Scores by research mode

Each score averages 40 questions. All 14 agents completed autonomous research (AR). A dash indicates that the agent did not participate in the method-guided (MG) study.

| Agent | AR | MG | MG − AR | AR mean SD | MG mean SD |
|---|---:|---:|---:|---:|---:|
| Claude Opus-5.5 | **64.67** | – | – | 8.68 | – |
| GPT-6-astra | 62.29 | – | – | 3.93 | – |
| GPT-6.1-sol | 60.96 | – | – | 5.24 | – |
| DeepSeek-v4.1-flash | 51.82 | **63.16** | +11.34 | 10.76 | 9.82 |
| Qwen4-max | 51.70 | – | – | 11.05 | – |
| Qwen3.8-flash | 50.03 | 53.18 | +3.15 | 12.12 | 11.75 |
| Nex-N2.6 | 45.72 | 56.83 | +11.11 | 11.11 | 11.50 |
| MiniMax-M3 | 43.23 | – | – | 9.60 | – |
| MiniMax-M3.1-Flash | 40.89 | 50.46 | +9.57 | 9.35 | 11.57 |
| GLM-5.3 | 37.90 | – | – | 12.33 | – |
| Kimi-K3.1-pro | 34.44 | – | – | 8.38 | – |
| Gemini-3.8-flash | 30.97 | 39.02 | +8.05 | 9.93 | 11.14 |
| GLM-5.3-flash | 21.81 | 33.86 | **+12.05** | 11.08 | 11.68 |
| DeepSeek-v4-pro | 13.54 | – | – | 5.21 | – |

**Mean SD measures disagreement among judges on the same report.** Average each judge’s three ratings, then take the sample standard deviation of the three judge means (denominator 2). Average these 40 task SDs arithmetically, rounding only for display. This measures neither score variation across tasks nor a confidence interval for the mean.

[All 24 conditions (CSV)](mean_judge_sd.csv) · [Recompute from raw ratings](../scripts/mean_judge_sd.py). Repeat runs and High reasoning effort are summarized separately.

```bash
uv run scripts/mean_judge_sd.py ChemScientistBench_Supplementary_Data_1.xlsx
```

## Study figures and analysis

[![Figure 5a. Scientific score in blue, model responses in green and effective research hours in orange, averaged over 40 questions per agent.](../assets/figure-5a.svg)](../assets/autonomous-research.png)

*Figure 5a. Error bars show the mean scientific score ± mean judge SD. Select the chart to view the full figure.*

[**Autonomous research**](../assets/autonomous-research.png) · Mean scientific scores ranged from **13.54 to 64.67** out of 100. Across the 560 AR reports, the fraction of jobs that finished normally per report averaged **82.45%** and showed a weak positive correlation with scientific score (Spearman ρ = 0.22).

[**Method guidance**](../assets/method-guidance.png) · The six agents evaluated in both modes were drawn mainly from the lower AR ranks. With a research plan, their mean score rose from **40.21 to 49.42** (**+9.21**). Only **1.59 points** came from criteria that had scored zero without guidance. Most gains came from improving answers that had already earned partial credit.

## How rankings change across questions

DeepSeek-v4.1-flash and Qwen4-max averaged 51.82 and 51.70 in AR. Their mean absolute difference across individual questions was **17.39 points**. The two examples below show how the lead changed hands.

| Scientific question | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · Ruthenium dimer stability][T28] | 1.33 | **88.56** |
| [T30 · Nonlinear optical response of helicenes][T30] | **65.59** | 34.68 |

On T28, DeepSeek obtained different stability orderings with different methods and could not resolve the disagreement. On T30, Qwen calculated responses for four models, but three had the wrong carbon skeleton.

## Do successful calculations answer the question?

On [T22][T22], MiniMax-M3 ran 318 jobs. Of those, 307 finished successfully, yet the agent scored **29.20/100**. It calculated reaction energies for benzoate capture but did not compare activation barriers. The energy difference between reactants and products alone cannot tell us which pathway is faster.

## Agreement with expert judgments

Across 40 reports, the panel scores had a Spearman correlation of **0.901** with expert scores. The panel agreed with experts on the relative ranking of **74 of 80 pairs (92.5%)** of reports answering the same question.

[T22]: ../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T28]: ../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T30]: ../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
