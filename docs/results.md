# Paper results and agent reports

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/results.md) · [Task design](tasks.md) · [Grading and replication](grading.md)

The agents evaluated in the study submitted 960 research reports along with supporting computational evidence.

[**Download from Hugging Face**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true) (ZIP, 2.72 GB) · [SHA-256](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip.sha256?download=true)

[Read the full T03 report online](../examples/sample_report/README.md). The full archive expands to about 22.5 GB. Reports and evidence are for inspection; [grading](run.md#grade-a-saved-submission) needs the complete run workspace.

| Experiment | Reports |
| --- | ---: |
| Autonomous research: 14 agents × 40 tasks | 560 |
| Method guidance: 6 agents × 40 tasks | 240 |
| Two additional autonomous repeats per task for Nex-N2.6 | 80 |
| High reasoning effort for GPT-6-astra and GPT-6.1-sol | 80 |
| Total | 960 |

Only the first two rows feed the leaderboard. The expert comparison reuses 40 reports and adds no new submissions.

## Scores by research mode

Each score averages 40 questions. All 14 agents completed autonomous research (AR). A dash indicates that the agent did not participate in the method-guided (MG) study.

| Agent | AR | MG | MG − AR |
|---|---:|---:|---:|
| Claude Opus-5.5 | **64.67** | – | – |
| GPT-6-astra | 62.29 | – | – |
| GPT-6.1-sol | 60.96 | – | – |
| DeepSeek-v4.1-flash | 51.82 | **63.16** | +11.34 |
| Qwen4-max | 51.70 | – | – |
| Qwen3.8-flash | 50.03 | 53.18 | +3.15 |
| Nex-N2.6 | 45.72 | 56.83 | +11.11 |
| MiniMax-M3 | 43.23 | – | – |
| MiniMax-M3.1-Flash | 40.89 | 50.46 | +9.57 |
| GLM-5.3 | 37.90 | – | – |
| Kimi-K3.1-pro | 34.44 | – | – |
| Gemini-3.8-flash | 30.97 | 39.02 | +8.05 |
| GLM-5.3-flash | 21.81 | 33.86 | **+12.05** |
| DeepSeek-v4-pro | 13.54 | – | – |

> [!IMPORTANT]
> **Comparing scores.** The [public toolkit](../chemistry_toolbox/config/public_toolbox_manifest_v2.json) contains **81 actions across 53 software and tool families** (Fig. 4c). The results above come from the main study, which used a larger tool inventory and three independent grades from each of three judges. The public release defaults to a single grade from one judge. See the [study protocol and release defaults](grading.md#study-protocol-and-release-defaults) before comparing scores.

## Study figures and analysis

[![Figure 5a. Scientific score in blue, model responses in green and effective research hours in orange, averaged over 40 questions per agent.](../assets/figure-5a.svg)](../assets/autonomous-research.png)

*Figure 5a. Error bars show variation among judges’ scores. Select the chart to view the full figure.*

[**Autonomous research**](../assets/autonomous-research.png) · Fourteen agents each tackled 40 questions, yielding 560 reports. Their mean scientific scores ranged from **13.54 to 64.67** out of 100. Across the 560 runs, the computational job success rate averaged **82.45%** and showed a weak positive correlation with scientific score (Spearman ρ = 0.22).

[**Method guidance**](../assets/method-guidance.png) · Six agents, selected primarily from those with lower autonomous scores, also ran the same 40 questions with a research plan. Their mean rose from **40.21 to 49.42** (**+9.21**). Only **1.59 points** came from criteria that had scored zero without guidance. Most gains came from improving answers that had already earned partial credit.

## How rankings change across questions

DeepSeek-v4.1-flash and Qwen4-max averaged 51.82 and 51.70 in AR. Their mean absolute difference across individual questions was **17.39 points**. The two examples below show how the lead changed hands.

| Scientific question | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · Ruthenium dimer stability][T28] | 1.33 | **88.56** |
| [T30 · Nonlinear optical response of helicenes][T30] | **65.59** | 34.68 |

On T28, DeepSeek obtained different stability orderings with different methods and could not resolve the disagreement. On T30, Qwen calculated responses for four models, but three had the wrong carbon skeleton.

### T22

**Can a calculation succeed while the scientific question remains open?** On [T22][T22], MiniMax-M3 ran 318 jobs. Of those, 307 finished successfully, yet the agent scored **29.20/100**. It calculated reaction energies for benzoate capture but did not compare activation barriers. The energy difference between reactants and products alone cannot tell us which pathway is faster.

## Agreement with expert judgments

Experts and six model judges independently evaluated 40 reports: eight questions (one per theme) with five reports each. Each question yields ten report pairs, for 80 comparisons. For this comparison each judge graded once. The equally weighted mean of GPT-6.1-sol, DeepSeek-v4.1-flash and Qwen4-max had a Spearman correlation of **0.901** with expert scores. The panel ranked **74 of 80 pairs (92.5%)** in the same order as experts on the same question. This measures agreement on relative order, not equality of scores.

[T22]: ../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T28]: ../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T30]: ../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
