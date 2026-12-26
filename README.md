<p align="center">
  <img src="assets/wordmark.svg" width="900" alt="ChemScientistBench">
</p>

<h3 align="center">Can AI agents work as computational chemists?</h3>

<p align="center">
  <a href="tasks/README.md"><img alt="40 paired tasks" src="https://img.shields.io/badge/Tasks-40_%C3%97_2-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/grading.md"><img alt="280 scoring criteria" src="https://img.shields.io/badge/Scoring-280_criteria-117E79?style=flat-square&amp;labelColor=14344B"></a>
  <a href="examples/guides/setup.md"><img alt="Linux, Python 3.11" src="https://img.shields.io/badge/Linux-Python_3.11-326D98?style=flat-square&amp;logo=python&amp;logoColor=white&amp;labelColor=14344B"></a>
  <a href="chemistry_toolbox/mcp/TOOL_CATALOG.md"><img alt="Model Context Protocol" src="https://img.shields.io/badge/MCP-Toolbox-326D98?style=flat-square&amp;logo=modelcontextprotocol&amp;logoColor=white&amp;labelColor=14344B"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-A85428?style=flat-square&amp;logo=opensourceinitiative&amp;logoColor=white&amp;labelColor=14344B"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README_zh.md">简体中文</a> &nbsp; | &nbsp;
  <a href="#tasks">Try a question</a> · <a href="#evaluation">Evaluation</a> · <a href="#paper-results">Results</a> · <a href="#get-started">Quick start</a> · <a href="examples/custom_harness/README.md">Bring your own agent</a>
</p>

**ChemScientistBench** tests whether an agent can design a study, run real calculations and decide which conclusions the evidence supports. It pairs 40 open questions from the chemistry literature with two ways to approach each one: choose a research route independently, or start with the route used in the paper. The question, budget and scoring criteria stay the same.

[![Figure 1c: Two climbers face the same summit. In autonomous research the agent chooses the route; in method-guided research it receives a map.](assets/figure-1c.png)](assets/figure-1c.png)

> [!NOTE]
> **What does a successful calculation tell us?** Across 560 autonomous studies, the 14 agents averaged **82.51%** job completion. Yet their mean scientific scores ranged from **13.54 to 69.08** out of 100. The rank correlation between the two metrics was just **0.23**.

## Tasks

**T03 · The experiment gives you the ratio. Which enantiomer wins?** An iron catalyst hydrogenates an acylsilane. The chemists report yield and an enantiomeric ratio, but the task withholds whether the major product is *R* or *S*. To make that assignment, the agent must build molecular models, compare competing pathways and connect transition state geometries to product configurations.

| Mode | Starting information | Decisions left to the agent |
|---|---|---|
| [Autonomous research (AR)](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) | Molecular identities, conditions and [observations](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/data/system.json) | How does the catalyst activate? Which paths compete? What limits turnover? |
| [Method guided (MG)](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/task.md) | The same inputs plus a [candidate route and computational methods](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md) | Does the route hold up? Which path is favored? Can the calculations explain selectivity? |

Neither mode provides the paper, answers, scoring rubric or unrestricted web search. Even with a route, the agent must locate transition states, verify structures and interpret the results. Pairing the two runs lets us ask **which scientific judgments improve with guidance and which remain difficult**.

<details>
<summary><b>Explore more questions</b> · 18 journals, 8 research themes and 5 kinds of scientific judgment</summary>

| Scientific goal | Open the task |
|---|---|
| Explain a mechanism | [T08 · What molecular features explain activity differences between halogen-bond catalysts?](tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md) |
| Compare competing paths | [T18 · Which rearrangement of a cyclopropane-bridged polyene is faster?](tasks/autonomous_research/paper_a3892396b1843698/agent_input/task.md) |
| Determine stability | [T28 · Which chiral arrangement of a ruthenium dimer is thermodynamically favored?](tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md) |
| Compare properties | [T30 · How does structure affect the nonlinear optical response of four helicenes?](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) |
| Interpret spectra | [T40 · Which changes in a dye explain both absorption and NMR observations?](tasks/autonomous_research/paper_988bc12ae3768679/agent_input/task.md) |

The study covered eight themes across 18 journals: stereochemistry, catalytic activation, competing pathways, radical/photochemical/redox processes, electronic structure, structure–property relations, excited states and responsive spectroscopy. Each question has 3–13 criteria, 280 in total. The [other 47 pairs](tasks/unchosen_tasks/) are outside the main benchmark.

</details>

<details>
<summary><b>How we selected and checked the tasks</b> · 12,514 papers → 87 candidates → 40 paired questions</summary>

[![Study design: paper screening, independent review, public inputs and the two versions of T03](assets/task-design.png)](assets/task-design.png)

During construction, a verification agent had access to each paper's methods and results and repeated key calculations in the evaluation environment. Only conclusions supported by these checks were retained. Chemistry PhD students reviewed the prompts, inputs and scoring criteria against the sources. The final selection balanced research area, difficulty and computational cost.

*Manuscript Fig. 2. The nine research stages include known-result verification and human review. The optional [construction pipeline](data_pipeline/README.md) implements stages 01–07; it does not automate the last two.*

</details>

## Evaluation

Each run starts in an isolated workspace. The default budget is **48 logical CPUs, 200 GiB RAM, 96 effective research hours and 2,000 model responses**. Time spent computing and reasoning simultaneously counts once.

1. **Form hypotheses.** Decide which molecular structures, electronic states or reaction paths could distinguish competing explanations.
2. **Collect evidence.** Build models, submit calculations and inspect outputs using the [MCP toolbox](chemistry_toolbox/mcp/TOOL_CATALOG.md). The release exposes 81 predefined actions across 53 software and tool families.
3. **Submit a study.** Explain the conclusions in `report/report.md`, record structured results in `report/results.json` and retain the calculation inputs, outputs, geometries and analyses.
4. **Score each claim.** Judges read the anonymized report and inspect original files when evidence is missing or contradictory. Each task has 3 to 13 weighted criteria worth 100 points in total. Job counts earn no points.

### One hypothesis, three kinds of evidence

In [T08: halogen-bond catalysis](tasks/autonomous_research/paper_2a71ffa4b0a90809/agent_input/task.md), three agents proposed that catalyst A outperforms B because two iodine sites cooperate in binding chloride. How far did each agent test that idea?

| Agent | What it checked |
|---|---|
| DeepSeek-v4-pro | Inferred a possible binding geometry from iodine spacing in the free catalysts, without computing their chloride complexes. |
| GPT-6.1-sol | Optimized the complexes. A made two short contacts with chloride, B made one, and A's binding free energy was 4.89 kcal/mol lower. |
| Claude Opus-5.5 | Compared chloride binding free energies, then used a ternary ion-pair model to test the thermodynamic driving force for initial activation. |

These calculations address different questions: is cooperative binding geometrically possible, is it favorable, and which reaction step could it explain? Static binding energies alone cannot establish how yields change over time.

## Paper results

All 14 agents ran the 40 autonomous tasks. Six agents, selected primarily from those with lower autonomous scores, also ran the same tasks with guidance. Results below come from Figures 5 and 6 and the accompanying analyses.

[![Figure 5a. Mean scientific score, model responses and effective time for 14 agents on 40 autonomous research tasks](assets/figure-5a.svg)](assets/autonomous-research.png)

Fig. 5a · Blue: mean scientific score. Green: model responses. Orange: effective hours. Select the chart for all of Fig. 5, or see [Fig. 6: effects of guidance](assets/method-guidance.png).

<details>
<summary>All 14 scores and paired differences (– means not evaluated)</summary>

| Agent | AR | MG | MG − AR |
|---|---:|---:|---:|
| Claude Opus-5.5 | **69.08** | – | – |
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

### What do averages hide?

DeepSeek-v4.1-flash and Qwen4-max finished **0.12 points** apart in autonomous research. Their mean absolute difference on individual questions was **17.39 points**. The stronger agent changed with the question.

| Scientific question | DeepSeek-v4.1-flash | Qwen4-max |
|---|---:|---:|
| [T28 · Ruthenium dimer stability](tasks/autonomous_research/paper_fe71929d6038691c/agent_input/task.md) | 1.33 | **88.56** |
| [T30 · Nonlinear optical response of helicenes](tasks/autonomous_research/paper_746e066c163800d8/agent_input/task.md) | **65.59** | 34.68 |

On T28, DeepSeek obtained different stability orderings with different methods and could not resolve the disagreement. On T30, Qwen calculated responses for four models, but three had the wrong carbon skeleton.

### How much does a research plan help?

On the same six agents, guidance raised the mean from **40.21 to 49.42**. Of the **9.21 points** gained per question, only **1.59** came from criteria that had earned zero without guidance. Most of the benefit came from strengthening answers the agents could already support in part. [Explore Figure 6](assets/method-guidance.png).

<details>
<summary><b>How closely did judges agree with experts?</b> · 8 themes, 40 reports, 80 comparisons</summary>

Experts and six model judges independently evaluated five reports on one question from each theme. For this comparison each judge graded once. The equally weighted mean of GPT-6.1-sol, DeepSeek-v4.1-flash and Qwen4-max had a Spearman correlation of **0.901** with expert scores. The panel ranked **74 of 80 pairs (92.5%)** in the same order as experts on the same question. This measures agreement on relative order, not equality of scores.

</details>

> [!IMPORTANT]
> **Reproducing the study.** The paper used 94 actions and 80 software families. Each of three judges graded independently three times. The final score was the equally weighted mean of their three averages. This release offers 81 actions and 53 families and defaults to one lightweight grade. [See the nine-grade protocol](examples/guides/grading.md).

## Get started

To explore the benchmark without installing anything, compare the [open question](tasks/autonomous_research/paper_6d19b537a0030e5a/agent_input/task.md) with its [research route](tasks/method_guided/paper_6d19b537a0030e5a/agent_input/computational_route.md). To run an evaluation, follow the steps below.

### 📦 Get the tasks and prepare your environment

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

The [task directory](tasks/README.md) includes both versions of all 40 questions. A full installation requires Linux x86-64, Mamba or Conda, Node.js and a host that supports gVisor. Check the [host requirements](examples/guides/setup.md#prepare-the-host) before installing.

<details>
<summary>Only checking task packages? Use uv without API keys or chemistry software</summary>

On Linux with [uv](https://docs.astral.sh/uv/getting-started/installation/), run:

```bash
uv venv --seed --python 3.11 .cache/preflight
PIP_CONFIG_FILE=/dev/null .cache/preflight/bin/python -m pip install -e . rdkit
RCB_PYTHON="$PWD/.cache/preflight/bin/python" bash scripts/run_main40.sh --dry-run
```

Expect 80 `preflight_ready` entries. This checks task loading only.

</details>

### 🧰 Install scientific software and clients

```bash
bash scripts/setup.sh
```

The installer builds the three scientific environments and installs public software, retrieval weights and agent clients. For ORCA, Gaussian, VASP or Multiwfn, follow the [software guide](examples/guides/software.md) to prepare the required inputs, then run `bash scripts/setup.sh --full`.

### 🧪 Run one task

[Configure your client, model and API](examples/guides/run.md#configure-the-research-agent). This command runs T03 in autonomous mode using your model endpoint and skips grading:

```bash
bash scripts/run_main40.sh --mode autonomous_research \
  --paper-id paper_6d19b537a0030e5a --no-score
```

Find the batch under `workspaces/main40/`. Omit `--mode` to run both versions of this question. See [full runs, outputs and recovery](examples/guides/run.md) for more examples.

### 📊 Grade a submission

[Configure a judge](examples/guides/run.md#configure-a-judge-and-run-the-paired-benchmark) and omit `--no-score` to grade automatically after submission. You can also [grade a saved report](evaluation/scoring/README.md) without repeating the research. The [study protocol](examples/guides/grading.md) averages three independent grades from each of three judges, then weights the judges equally.

## Extend the benchmark

### 🔌 Bring your own agent

[Map an existing CLI or write a Python adapter](examples/custom_harness/README.md). The [SciAgent example](examples/custom_harness/README.md#sciagent) includes a key-free integration check and a command for a live evaluation.

### 🧬 Build new tasks from papers

The [data pipeline](data_pipeline/README.md) turns papers and supporting information into paired tasks. The [repository map](examples/guides/architecture.md) explains how the framework separates public inputs, research workspaces and grading evidence.

## License

The benchmark code is distributed under the [MIT License](LICENSE). Third-party software, data, models and vendor packages retain their own licenses. When reporting results, record the revision, task IDs, mode, model and client versions, effort, budgets, catalog hash, available backends and judge settings.
