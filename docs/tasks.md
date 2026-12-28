# Task design and scoring examples

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/tasks.md) · [Evaluation protocol](grading.md) · [Paper results](results.md)

## Task atlas

The 40 questions span **18 journals** and **8 research themes**. Select a task to open its autonomous research prompt. No installation required.

To run a task from the paper, look up its `--paper-id` in the [T01–T40 task ID table](../tasks/TASK_IDS.md). The table links to both prompts and the reference research plan for each question.

| Theme and example question | Autonomous tasks |
| :--- | :--- |
| **Stereochemistry**<br>[Which enantiomer forms preferentially?][T03] | [T01][T01] [T02][T02] [T03][T03] [T04][T04] [T05][T05] [T06][T06] |
| **Catalysis and bond formation**<br>[Why does one halogen-bond catalyst outperform another?][T08] | [T07][T07] [T08][T08] [T09][T09] [T10][T10] [T11][T11] [T12][T12] [T13][T13] |
| **Competing pathways**<br>[Which thermal rearrangement is faster?][T18] | [T14][T14] [T15][T15] [T16][T16] [T17][T17] [T18][T18] |
| **Radicals, light and redox**<br>[How does an iron–peroxo complex initiate oxidation?][T21] | [T19][T19] [T20][T20] [T21][T21] [T22][T22] [T23][T23] [T24][T24] |
| **Electronic structure**<br>[What accounts for the short Ir···Ir contact?][T26] | [T25][T25] [T26][T26] [T27][T27] |
| **Structure and properties**<br>[How does helicene structure affect optical response?][T30] | [T28][T28] [T29][T29] [T30][T30] [T31][T31] |
| **Excited states and energy or charge transfer**<br>[Which charge-separated states are energetically plausible in palladium cages?][T35] | [T32][T32] [T33][T33] [T34][T34] [T35][T35] [T36][T36] |
| **Responsive spectroscopy**<br>[What explains both the absorption and NMR spectra?][T40] | [T37][T37] [T38][T38] [T39][T39] [T40][T40] |

## From papers to tasks

Screening 12,514 papers yielded 87 candidate questions. We selected 40 and prepared both an autonomous and a method-guided version of each.

[![Figure 2. Screening, verification, review and the two versions of T03.](../assets/task-design.png)](../assets/task-design.png)

A verification agent used the original methods and results to repeat key calculations in the evaluation environment. We retained conclusions supported by those checks. Chemistry PhD students reviewed the inputs and scoring criteria against the sources. The final selection balanced research area, difficulty and computational cost.

The [construction pipeline](../data_pipeline/README.md) implements stages 1–7. Computational verification and human review complete the nine stages. The [other 47 pairs](../tasks/unchosen_tasks/README.md) are outside the main benchmark.

## T03 · An 86:14 ratio. Is the major enantiomer R or S?

The iron catalyst `C_A` hydrogenates an acylsilane to give a chiral alcohol in **87% yield**. The [experimental data][observations] report an **86:14 enantiomeric ratio** without assigning the major product. Can the agent predict its absolute configuration and explain the preference?

| Mode and starting information | How the agent approaches the question |
| :--- | :--- |
| [**Autonomous research (AR)**][T03] · Molecular identities, conditions and observations | Propose a catalytic cycle, identify competing pathways and choose how to test them. |
| [**Method-guided research (MG)**][guided] · The same inputs plus a [proposed route and methods][route] | Test whether the proposed steps connect and compare the competing routes using the supplied plan. |

Both versions ask what limits catalytic turnover and which enantiomer forms preferentially. The agent must connect the competing pathways to specific product structures. Neither version gives the agent the paper, reference answers or rubric.

### How T03 is scored

| Scientific claim | Evidence the judges look for | Points |
| :--- | :--- | ---: |
| Catalytic cycle | Show hydrogen transfer to the carbonyl, product release with catalyst regeneration, and how precatalyst activation and H₂ fit into this cycle. | 10 + 10 + 10 = **30** |
| Turnover | Compare the barriers to H₂ activation and hydrogen transfer on a common energy scale, then account for precatalyst activation. | 10 + 15 = **25** |
| Major enantiomer | Map the competing pathways to product structures and assign the absolute configurations using the CIP rules. | **20** |
| Origin of selectivity | Identify differences in the competing structures and show how they account for the energy gap. | 10 + 15 = **25** |

The [submission guide][submission] describes what to report. A product label alone cannot establish the mechanism or explain selectivity.

[Inspect all eight scoring rules](../tasks/autonomous_research/paper_6d19b537a0030e5a/evaluation/scoring_rules.json) · [Read a submitted report](../examples/sample_report/report.md)

## T08 · One hypothesis, three kinds of evidence

In [T08: halogen-bond catalysis][T08], three agents proposed that catalyst A outperforms B because two iodine sites cooperate in binding chloride. How far did each agent test that idea?

| Agent | What it checked |
|---|---|
| DeepSeek-v4-pro | Inferred a possible binding geometry from iodine spacing in the free catalysts, without computing their chloride complexes. |
| GPT-6.1-sol | Optimized the complexes. A made two short contacts with chloride, B made one, and A's binding free energy was 4.89 kcal/mol lower. |
| Claude Opus-5.5 | Compared chloride binding free energies, then used a ternary ion-pair model to test the thermodynamic driving force for initial activation. |

These calculations address different questions: is cooperative binding geometrically possible, is it favorable, and which reaction step could it explain? Static binding energies alone cannot establish how yields change over time.

[T01]: ../tasks/autonomous_research/paper_080931b1681a8b09/agent_input/task.md
[T02]: ../tasks/autonomous_research/paper_32dea3515c2c7240/agent_input/task.md
[T03]: ../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md
[T04]: ../tasks/autonomous_research/paper_7516a3cbacb70032/agent_input/task.md
[T05]: ../tasks/autonomous_research/paper_7a1d5d7c60a0ae04/agent_input/task.md
[T06]: ../tasks/autonomous_research/paper_d142c9737f95225b/agent_input/task.md
[T07]: ../tasks/autonomous_research/paper_1bcf80caf9e64d55/agent_input/task.md
[T08]: ../tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md
[T09]: ../tasks/autonomous_research/paper_3c3d73b8715d5fcd/agent_input/task.md
[T10]: ../tasks/autonomous_research/paper_5d9fa6b2dd23daf1/agent_input/task.md
[T11]: ../tasks/autonomous_research/paper_cfff299c39d69520/agent_input/task.md
[T12]: ../tasks/autonomous_research/paper_67920ad93b88072a/agent_input/task.md
[T13]: ../tasks/autonomous_research/paper_e2d9397dff2a3f0f/agent_input/task.md
[T14]: ../tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md
[T15]: ../tasks/autonomous_research/paper_9f24eac60feca79d/agent_input/task.md
[T16]: ../tasks/autonomous_research/paper_cf8ce1fc0fbcd300/agent_input/task.md
[T17]: ../tasks/autonomous_research/paper_fb75113b35e12c7c/agent_input/task.md
[T18]: ../tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md
[T19]: ../tasks/autonomous_research/paper_3e27c1888e57a947/agent_input/task.md
[T20]: ../tasks/autonomous_research/paper_47948e26afff46f6/agent_input/task.md
[T21]: ../tasks/autonomous_research/paper_7cfd59d5c7061c6b/agent_input/task.md
[T22]: ../tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T23]: ../tasks/autonomous_research/paper_f62b895afc2db020/agent_input/task.md
[T24]: ../tasks/autonomous_research/paper_9455a82229de2427/agent_input/task.md
[T25]: ../tasks/autonomous_research/paper_72822e4ddb5d9b11/agent_input/task.md
[T26]: ../tasks/autonomous_research/paper_e31cc7bc7b21b610/agent_input/task.md
[T27]: ../tasks/autonomous_research/paper_c7217910ecbee1d9/agent_input/task.md
[T28]: ../tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T29]: ../tasks/autonomous_research/paper_a21b91f97ce3c68f/agent_input/task.md
[T30]: ../tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
[T31]: ../tasks/autonomous_research/paper_77c20672a308a94c/agent_input/task.md
[T32]: ../tasks/autonomous_research/paper_b5c446c7067dd511/agent_input/task.md
[T33]: ../tasks/autonomous_research/paper_e0791c047a731974/agent_input/task.md
[T34]: ../tasks/autonomous_research/paper_e1ec3e94699c891e/agent_input/task.md
[T35]: ../tasks/autonomous_research/paper_bff6dd228ae4925b/agent_input/task.md
[T36]: ../tasks/autonomous_research/paper_041f30473f946119/agent_input/task.md
[T37]: ../tasks/autonomous_research/paper_8695a98ddf8b3077/agent_input/task.md
[T38]: ../tasks/autonomous_research/paper_61dc3f2ceb896217/agent_input/task.md
[T39]: ../tasks/autonomous_research/paper_cb57c5aafab0e266/agent_input/task.md
[T40]: ../tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md
[guided]: ../tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md
[route]: ../tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md
[observations]: ../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json
[submission]: ../tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/submission_guide.md
