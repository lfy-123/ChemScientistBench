<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<h3 align="center">Can AI agents work as computational chemists?</h3>

<p align="center">
  <a href="#tasks"><img alt="40 questions" src="https://img.shields.io/badge/Questions-40-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#task-atlas"><img alt="8 research themes" src="https://img.shields.io/badge/Themes-8-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#evaluation"><img alt="280 scoring criteria" src="https://img.shields.io/badge/Criteria-280-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="#paper-results"><img alt="14 agents evaluated" src="https://img.shields.io/badge/Agents-14-326D98?style=flat-square&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README_zh.md">简体中文</a> &nbsp; | &nbsp;
  <a href="#tasks">Try a question</a> ·
  <a href="tasks/TASK_IDS.md">Task IDs</a> ·
  <a href="#get-started">Quick start</a> ·
  <a href="#paper-results">Results</a> ·
  <a href="#evaluation">Scoring</a> ·
  <a href="examples/custom_harness/README.md">Bring your own agent</a>
</p>

**ChemScientistBench** tests whether AI agents can design a computational chemistry study, run the calculations and defend their conclusions with evidence. Each of 40 questions from the literature comes in two versions: the agent either **designs its own approach** or **starts with a research plan drawn from the paper**. The question, resource budget and scoring criteria stay the same.

[![Two routes to the same summit: the agent chooses a path in autonomous research and receives a map in method-guided research.](assets/figure-1c.png)](assets/figure-1c.png)

> [!NOTE]
> **Can a calculation succeed while the scientific question remains open?** On [T22][T22], MiniMax-M3 ran 318 jobs. Of those, 307 finished successfully, yet the agent scored **29.20/100**. It calculated reaction energies for benzoate capture but did not compare activation barriers. The energy difference between reactants and products alone cannot tell us which pathway is faster.

## Tasks

### T03 · An 86:14 ratio. Is the major enantiomer R or S?

The iron catalyst `C_A` hydrogenates an acylsilane to give a chiral alcohol in **87% yield**. The [experimental data][observations] report an **86:14 enantiomeric ratio** without assigning the major product. Can the agent predict its absolute configuration and explain the preference?

| Mode and starting information | How the agent approaches the question |
| :--- | :--- |
| [**Autonomous research (AR)**][T03] · Molecular identities, conditions and observations | Propose a catalytic cycle, identify competing pathways and choose how to test them. |
| [**Method-guided research (MG)**][guided] · The same inputs plus a [proposed route and methods][route] | Test whether the proposed steps connect and compare the competing routes using the supplied plan. |

Both versions ask what limits catalytic turnover and which enantiomer forms preferentially. The agent must connect the competing pathways to specific product structures. Neither version gives the agent the paper, reference answers or rubric.

<details>
<summary><b>T03 scoring example</b> · 8 criteria grouped into 4 scientific questions, 100 points in total</summary>

| Scientific claim | Evidence the judges look for | Points |
| :--- | :--- | ---: |
| Catalytic cycle | Connect H₂ activation, carbonyl reduction, product release and catalyst regeneration. | 10 + 10 + 10 = **30** |
| Turnover | Compare the barriers to H₂ activation and hydrogen transfer on a common energy scale, then account for precatalyst activation. | 10 + 15 = **25** |
| Major enantiomer | Map the competing pathways to product structures and assign the absolute configurations using the CIP rules. | **20** |
| Origin of selectivity | Identify differences in the competing structures and show how they account for the energy gap. | 10 + 15 = **25** |

The [submission guide][submission] describes what to report. A product label alone cannot establish the mechanism or explain selectivity.

</details>

### Task atlas

The 40 questions span **18 journals** and **8 research themes**. Select a task to open its autonomous research prompt. No installation required.

To run a task from the paper, look up its `--paper-id` in the [T01–T40 task ID table](tasks/TASK_IDS.md). The table links to both prompts and the reference research plan for each question.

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

<details>
<summary><b>How we built the benchmark</b> · 12,514 papers → 87 candidates → 40 paired questions</summary>

[![Figure 2. Screening, verification, review and the two versions of T03.](assets/task-design.png)](assets/task-design.png)

A verification agent used the original methods and results to repeat key calculations in the evaluation environment. We retained conclusions supported by those checks. Chemistry PhD students reviewed the inputs and scoring criteria against the sources. The final selection balanced research area, difficulty and computational cost.

The [construction pipeline](data_pipeline/README.md) implements stages 1–7. Computational verification and human review complete the nine stages. The [other 47 pairs](tasks/unchosen_tasks/) are outside the main benchmark.

</details>

## Get started

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

### Check all 80 task packages

On Linux with [uv](https://docs.astral.sh/uv/getting-started/installation/), run these commands from the repository root. You do not need API keys or the full scientific software stack.

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

Look for `80 tasks | both` and **80** entries with `status=preflight_ready`. The dry run checks task loading only. If you already have the full environment, just run `bash scripts/run_main40.sh --dry-run`.

### Run one study

1. Check the [host requirements](examples/guides/setup.md#prepare-the-host). The pinned environments require Linux on an x86-64-v4 CPU, Mamba or Conda, Node.js 24.14.0 and a host that supports gVisor. Allow 120 GB for installation plus space for results.
2. Run `bash scripts/setup.sh` to install the public tools and clients. For ORCA, Gaussian, VASP or Multiwfn, [prepare the required inputs](examples/guides/software.md) and use `bash scripts/setup.sh --full`.
3. [Configure a research client, model and API](examples/guides/run.md#configure-the-research-agent). For a third-party harness, also [set its launch command](examples/custom_harness/README.md). The following command runs T03 with the default research budget and skips grading. It uses model credits.

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

Open the run directory printed in the batch summary. Read **`report/report.md`** for the conclusions, `report/results.json` for structured results and `outputs/execution_jobs/` for the calculation files.

<details>
<summary><b>Run both modes, grade a report or resume a run</b></summary>

| Goal | Change to the command above |
| :--- | :--- |
| Run only the guided version | Replace `autonomous_research` with `method_guided`. |
| Compare both versions of T03 | Remove `--mode autonomous_research` and keep `--paper-id`. |
| Grade automatically | [Configure a judge](examples/guides/run.md#configure-a-judge-and-run-the-paired-benchmark) and remove `--no-score`. |

Once the research agent and judge are configured, running `bash scripts/run_main40.sh` without arguments schedules **all 80 runs** with automatic grading. See [grading a saved report](examples/guides/run.md#grade-a-saved-submission), [outputs and recovery](examples/guides/run.md#outputs-and-recovery) and [launcher options](scripts/README.md).

</details>

## Paper results

[**Download the 960 reports and linked computational evidence**](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip?download=true) (ZIP, 2.72 GB) · [Hugging Face dataset](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results) · [SHA-256](https://huggingface.co/datasets/lfy-hg/ChemScientistBench-results/resolve/main/ChemScientistBench-results.zip.sha256?download=true)

Extract the archive and open `results/browse.md` to browse reports by model, experiment and task. The archive includes the original submissions, structured results and linked calculation files.

[![Figure 5a. Scientific score in blue, model responses in green and effective research hours in orange, averaged over 40 questions per agent.](assets/figure-5a.svg)](assets/autonomous-research.png)

*Figure 5a. Error bars show variation among judges’ scores. Select the chart to view the full figure.*

[**Autonomous research**](assets/autonomous-research.png) · Fourteen agents each tackled 40 questions, yielding 560 reports. Their mean scientific scores ranged from **13.54 to 64.67** out of 100. Across the 560 runs, the computational job success rate averaged **82.45%** and showed a weak positive correlation with scientific score (Spearman ρ = 0.22).

[**Method guidance**](assets/method-guidance.png) · Six agents, selected primarily from those with lower autonomous scores, also ran the same 40 questions with a research plan. Their mean rose from **40.21 to 49.42** (**+9.21**). Only **1.59 points** came from criteria that had scored zero without guidance. Most gains came from improving answers that had already earned partial credit.

<details>
<summary><b>Full scores</b> · Each mean covers 40 questions. All 14 agents ran AR and 6 ran MG (– means not evaluated).</summary>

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

</details>

<details>
<summary><b>What can an average hide?</b> · Two agents just 0.12 points apart</summary>

DeepSeek-v4.1-flash and Qwen4-max averaged 51.82 and 51.70 in AR. Their mean absolute difference across individual questions was **17.39 points**. The two examples below show how the lead changed hands.

| Scientific question | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · Ruthenium dimer stability][T28] | 1.33 | **88.56** |
| [T30 · Nonlinear optical response of helicenes][T30] | **65.59** | 34.68 |

On T28, DeepSeek obtained different stability orderings with different methods and could not resolve the disagreement. On T30, Qwen calculated responses for four models, but three had the wrong carbon skeleton.

</details>

## Evaluation

Each run starts in an isolated workspace with **48 logical CPUs, 200 GiB RAM, 96 effective research hours and 2,000 model responses** by default. Overlapping inference and computation count once.

1. **Design the study.** The agent sees only the task's `agent_input/` files. It chooses the structures, states or competing paths to compare. It cannot search the web for the paper.
2. **Generate evidence.** The [MCP toolbox](chemistry_toolbox/mcp/TOOL_CATALOG.md) provides 81 predefined actions across 53 software and tool families. The agent can inspect intermediate results and revise its plan.
3. **Submit the evidence.** The agent writes `report/report.md` and `report/results.json` and links its claims to the underlying calculation files.
4. **Score the claims.** Judges read the anonymized report and consult the files when evidence is unclear, missing or contradictory. Each question has 3–13 weighted criteria totaling 100 points. The rubric determines when partial credit applies. Job counts earn no points.

<details>
<summary><b>T08 · One hypothesis, three kinds of evidence</b></summary>

In [T08: halogen-bond catalysis][T08], three agents proposed that catalyst A outperforms B because two iodine sites cooperate in binding chloride. How far did each agent test that idea?

| Agent | What it checked |
|---|---|
| DeepSeek-v4-pro | Inferred a possible binding geometry from iodine spacing in the free catalysts, without computing their chloride complexes. |
| GPT-6.1-sol | Optimized the complexes. A made two short contacts with chloride, B made one, and A's binding free energy was 4.89 kcal/mol lower. |
| Claude Opus-5.5 | Compared chloride binding free energies, then used a ternary ion-pair model to test the thermodynamic driving force for initial activation. |

These calculations address different questions: is cooperative binding geometrically possible, is it favorable, and which reaction step could it explain? Static binding energies alone cannot establish how yields change over time.

</details>

<details>
<summary><b>How closely did judges agree with experts?</b> · 8 themes, 40 reports, 80 comparisons</summary>

Experts and six model judges independently evaluated five reports on one question from each theme. For this comparison each judge graded once. The equally weighted mean of GPT-6.1-sol, DeepSeek-v4.1-flash and Qwen4-max had a Spearman correlation of **0.901** with expert scores. The panel ranked **74 of 80 pairs (92.5%)** in the same order as experts on the same question. This measures agreement on relative order, not equality of scores.

</details>

> [!IMPORTANT]
> **Comparing scores.** The [public toolkit](chemistry_toolbox/config/public_toolbox_manifest_v2.json) contains **81 actions across 53 software and tool families** (Fig. 4c). The results above come from the main study, which used a larger tool inventory and three independent grades from each of three judges. The public release defaults to a single grade from one judge. See the [study protocol and release defaults](examples/guides/grading.md#study-protocol-and-release-defaults) before comparing scores.

## Documentation

| I want to… | Start here |
| :--- | :--- |
| Set up the environment | [Host checks](examples/guides/setup.md) · [Software and weights](examples/guides/software.md) |
| Evaluate an agent | [Run and resume](examples/guides/run.md) · [Grade a saved report](evaluation/scoring/README.md) |
| Connect a new agent | [CLI or Python adapter](examples/custom_harness/README.md) · [SciAgent example](examples/custom_harness/README.md#sciagent) |
| Build my own tasks | [Task format](tasks/README.md) · [Construction pipeline](data_pipeline/README.md) · [Repository map](examples/guides/architecture.md) |

## License

The benchmark code is available under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses.

[T01]: tasks/autonomous_research/paper_080931b1681a8b09/agent_input/task.md
[T02]: tasks/autonomous_research/paper_32dea3515c2c7240/agent_input/task.md
[T03]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md
[T04]: tasks/autonomous_research/paper_7516a3cbacb70032/agent_input/task.md
[T05]: tasks/autonomous_research/paper_7a1d5d7c60a0ae04/agent_input/task.md
[T06]: tasks/autonomous_research/paper_d142c9737f95225b/agent_input/task.md
[T07]: tasks/autonomous_research/paper_1bcf80caf9e64d55/agent_input/task.md
[T08]: tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md
[T09]: tasks/autonomous_research/paper_3c3d73b8715d5fcd/agent_input/task.md
[T10]: tasks/autonomous_research/paper_5d9fa6b2dd23daf1/agent_input/task.md
[T11]: tasks/autonomous_research/paper_cfff299c39d69520/agent_input/task.md
[T12]: tasks/autonomous_research/paper_67920ad93b88072a/agent_input/task.md
[T13]: tasks/autonomous_research/paper_e2d9397dff2a3f0f/agent_input/task.md
[T14]: tasks/autonomous_research/paper_8cd7be72ae518048/agent_input/task.md
[T15]: tasks/autonomous_research/paper_9f24eac60feca79d/agent_input/task.md
[T16]: tasks/autonomous_research/paper_cf8ce1fc0fbcd300/agent_input/task.md
[T17]: tasks/autonomous_research/paper_fb75113b35e12c7c/agent_input/task.md
[T18]: tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md
[T19]: tasks/autonomous_research/paper_3e27c1888e57a947/agent_input/task.md
[T20]: tasks/autonomous_research/paper_47948e26afff46f6/agent_input/task.md
[T21]: tasks/autonomous_research/paper_7cfd59d5c7061c6b/agent_input/task.md
[T22]: tasks/autonomous_research/paper_ea6fdc38b4a7f8c7/agent_input/task.md
[T23]: tasks/autonomous_research/paper_f62b895afc2db020/agent_input/task.md
[T24]: tasks/autonomous_research/paper_9455a82229de2427/agent_input/task.md
[T25]: tasks/autonomous_research/paper_72822e4ddb5d9b11/agent_input/task.md
[T26]: tasks/autonomous_research/paper_e31cc7bc7b21b610/agent_input/task.md
[T27]: tasks/autonomous_research/paper_c7217910ecbee1d9/agent_input/task.md
[T28]: tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md
[T29]: tasks/autonomous_research/paper_a21b91f97ce3c68f/agent_input/task.md
[T30]: tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md
[T31]: tasks/autonomous_research/paper_77c20672a308a94c/agent_input/task.md
[T32]: tasks/autonomous_research/paper_b5c446c7067dd511/agent_input/task.md
[T33]: tasks/autonomous_research/paper_e0791c047a731974/agent_input/task.md
[T34]: tasks/autonomous_research/paper_e1ec3e94699c891e/agent_input/task.md
[T35]: tasks/autonomous_research/paper_bff6dd228ae4925b/agent_input/task.md
[T36]: tasks/autonomous_research/paper_041f30473f946119/agent_input/task.md
[T37]: tasks/autonomous_research/paper_8695a98ddf8b3077/agent_input/task.md
[T38]: tasks/autonomous_research/paper_61dc3f2ceb896217/agent_input/task.md
[T39]: tasks/autonomous_research/paper_cb57c5aafab0e266/agent_input/task.md
[T40]: tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md
[guided]: tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md
[route]: tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md
[observations]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json
[submission]: tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/submission_guide.md
