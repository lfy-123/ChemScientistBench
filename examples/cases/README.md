# Three research questions, five agent reports

[ChemScientistBench](../../README.md) · [简体中文](README_zh.md) · [T03](#t03) · [T08](#t08) · [T22](#t22)

All five reports come from **autonomous research**: the agents chose their own calculations. Read the question before opening each result to see which evidence you would ask for.

<a id="t03"></a>

## T03 · Can you assign the major enantiomer from an 86:14 ratio?

An iron catalyst converts an acylsilane into a chiral alcohol in 87% yield. The ratio tells us **how strongly** the reaction favors one enantiomer. It does not tell us **which one**. [Read the question](../../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md).

**How Claude Opus-5.5 approached it.** The agent traced two competing hydrogen transfers to their products. It assigned the new stereocenter using the priority order Si > O > phenyl carbon > H. It then compared the transition states leading to *R* and *S*.

| Evidence from the report | What it tells us |
| :--- | :--- |
| The experimental ratio corresponds to a barrier difference of about 1.27 kcal/mol at 353.15 K. | This gives a magnitude to compare against, but no sign. |
| The lowest transition states gave ΔG‡(*R*) − ΔG‡(*S*) = +1.33 kcal/mol. | The agent predicted **S** because the pathway to *S* had the lower barrier. |
| Boltzmann weighting over 17 distinct transition states gave +0.94 kcal/mol. | The prediction still favored *S*, with a ratio of about 79:21 rather than 86:14. |
| In the *R* pathway, the trimethylsilyl group approached a ligand arm more closely. | The report linked the less favorable pathway to greater substrate distortion and weaker interactions. |

**Score: 87.67/100.** The agent earned 18.56/20 for the major enantiomer, but only 16.94/25 for identifying what controls turnover. The report explains why the proposed bottleneck depends on whether alcohol or water assists H₂ cleavage.

[Read the original answer](../sample_report/report.md#answers-in-brief) · [Check its limitations](../sample_report/report.md#limitations) · [See the rubric](../../docs/tasks.md#how-t03-is-scored)

<a id="t08"></a>

## T08 · Three agents, one explanation for a catalyst’s advantage

After four hours, catalyst A gave **76% yield** and B gave **39%**. All three agents suggested that A’s two iodine sites work together to bind chloride. How far did each agent test that idea? [Read the question](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) · [Inspect the measurements](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/data/observations.json).

| Agent | How it tested the hypothesis | A vs B / 30 | Full task / 100 |
| :--- | :--- | ---: | ---: |
| DeepSeek-v4-pro | Used iodine spacing in the free catalyst to infer how chloride might bind. It did not model the chloride complex. | 7.41 | 28.78 |
| GPT-6.1-sol | Optimized both chloride complexes. A formed two short iodine–chloride contacts, B only one. Binding to A was more favorable by 4.89 kcal/mol. | **30.00** | 82.25 |
| Claude Opus-5.5 | Added the substrate and calculated free energies for ternary ion-pair formation: −7.99 kcal/mol with A and −4.54 with B. | 29.76 | **96.58** |

**Why the rankings differ.** GPT-6.1-sol earned full credit on A versus B. The rest of T08 asks about three other catalysts and the uncatalyzed reaction. Claude Opus-5.5 also examined how readily catalysts change conformation. Binding energies for a single geometry cannot tell us how often that geometry occurs in solution.

[Compare the three approaches](../../docs/tasks.md#t08--one-hypothesis-three-kinds-of-evidence) · [Inspect the scoring criteria](../../tasks/autonomous_research/paper_2a71ffa4b0a90809/evaluation/scoring_rules.json)

<a id="t22"></a>

## T22 · Why did 307 successful calculations earn just 29.20 points?

[Seven related alkoxyamines](../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md) behaved differently in benzoate substitution and electrochemical measurements. Could the same molecular features explain both observations?

**What MiniMax-M3 calculated.** The agent examined bond dissociation energies, radical ion properties and the energy change for benzoate capture across all seven substrates. It also considered competing reactions such as hydrogen abstraction. **307 of 318** computational jobs finished normally.

| Quantity | Question it answers |
| :--- | :--- |
| Reaction energy | How far apart in energy are the reactants and products? |
| Activation barrier | How high is the energy barrier along a particular route? |

**What was missing.** The agent computed the first quantity but did not compare the barriers along competing routes. A more favorable final state can still take longer to reach. Reaction energies alone could not establish whether benzoate capture outpaced competing reactions or explain the differences in product yields.

**Score: 29.20/100.** The judges awarded 10.41/35 for the carbonyl comparison, 9.97/35 for the side chain and 8.83/30 for primary versus secondary ketones. The total uses unrounded scores.

[Inspect the task inputs](../../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/data/system.json) · [Job success and scores across 560 reports](../../docs/results.md#study-figures-and-analysis)

---

### Check the numbers

[Supplementary Data 1 (Excel, 1.08 MB)](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench_Supplementary_Data_1.xlsx?download=true) contains all five scores. Filter by task ID, agent and `Autonomous research` in **S4 Autonomous Research** for totals, **S5 Resource Use** for job counts and **Criterion Scores (Three Judges)** for individual scores. The A/B column above sums the two `axial_activity_contrast` criteria.

To find the original reports in the [ZIP archive](../../README.md#reports), filter `results/reading_index.csv` by `task` and `model`, then open the `read` path under `results/`. For the T08 comparison, select `gpt-6.1-sol` with `condition = autonomous_research_medium` and search the report for `4.889`.

[Try T03 yourself](../../README.md#quick-start)
