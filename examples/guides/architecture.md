# Repository map

[ChemScientistBench](../../README.md) · [简体中文](architecture_zh.md)

[Environment](setup.md) · [Software and weights](software.md) · [Run evaluations](run.md) · [Grading and replication](grading.md) · **Repository map**

**Read the code in execution order:** [launcher](../../scripts/run_main40.py) → [evaluation engine](../../evaluation/cli.py) → [workspace](../../evaluation/execution/workspace.py) → [toolbox](../../chemistry_toolbox/mcp/server.py) → [judge](../../evaluation/scoring/service.py) → [results](../../evaluation/provenance/results.py).

| Path | Role |
|---|---|
| [`tasks/`](../../tasks/README.md) | 87 paper IDs × two modes = 174 packages. `autonomous_research/` and `method_guided/` supply the main 40 pairs. The latter is called `paper_reproduction` in logs. |
| [`scripts/`](../../scripts/README.md) | `setup.sh` installs; `run_main40.sh` sets defaults; `run_main40.py` validates pairs and dispatches runs. [Environment locks](../../scripts/environment/) and internal installers live here. |
| [`examples/guides/`](./) | Environment, software, evaluation and grading guides. |
| [`examples/custom_harness/`](../custom_harness/README.md) | Third-party harness protocol, SciAgent adapter and integration check. |
| [`evaluation/`](../../evaluation/README.md) | Loads tasks, runs client adapters and isolated workspaces, records provenance, scores evidence and serves the optional web UI. |
| [`chemistry_toolbox/`](../../chemistry_toolbox/README.md) | [MCP tools](../../chemistry_toolbox/mcp/TOOL_CATALOG.md), action implementations, native software, job supervision, searchable manuals and data. |
| [`data_pipeline/`](../../data_pipeline/README.md) | Optional local paper processing and paired task construction. It has a separate environment and model cache. |
| [`pyproject.toml`](../../pyproject.toml) · [`uv.lock`](../../uv.lock) | Framework packaging and Python resolution. The reference scientific environments use separate Conda and pip locks. |
| [`assets/`](../../assets/) | Project wordmark and figures displayed on the project homepage. |
| `workspaces/` · `outputs/` | Runs and evidence live under `workspaces/`. The root `outputs/` is created on demand for judge coordination. Neither ships with the source. |

Fields such as `archive_file` in the evaluation records identify source documents or verification artifacts, not local paths. Grading does not require the original archives.

One task flows from `agent_input/` to an isolated research workspace. The agent schedules jobs through the toolbox, then submits its report and evidence. Only the evaluator reads the reference material under the task's `evaluation/`. **Never mount the entire task package into a solver's workspace.** The `researchchembench` package name and `RCB_` variable prefix are used in configuration and source code.

<details>
<summary>Check a task outside the main 40</summary>

```bash
RESEARCHCHEMBENCH_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock \
  --paper-id paper_0cd74ae20ab933f3 --task-type autonomous_research --no-score --dry-run
```

</details>

## Building new tasks from papers

Skip this for the published tasks. The [pipeline guide](../../data_pipeline/README.md) covers preparing PDFs and supporting information, running GROBID and MinerU on the local host, configuring model services and screening through synthesis and audit. Stage05 reads this checkout's public toolbox definitions; it does not certify local installations. Start with `cd data_pipeline` and follow the pipeline's own setup.
