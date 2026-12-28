# Repository map

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/architecture.md)

[Environment](setup.md) · [Software and weights](software.md) · [Run evaluations](run.md) · [Grading](grading.md) · **Repository map**

**Read the code in execution order:** [launcher](../scripts/run_main40.py) → [evaluation engine](../evaluation/cli.py) → [workspace](../evaluation/execution/workspace.py) → [toolbox](../chemistry_toolbox/mcp/server.py) → [judge](../evaluation/scoring/service.py) → [results](../evaluation/provenance/results.py).

| Path | Role |
|---|---|
| [`tasks/`](../tasks/README.md) | [40 benchmark questions](../tasks/TASK_IDS.md) and [47 additional questions](../tasks/unchosen_tasks/README.md), each with autonomous and method-guided versions. |
| [`scripts/`](../scripts/README.md) | `setup.sh` installs the [software environments](../scripts/environment/). `run_main40.sh` launches evaluations. |
| [`docs/`](./) | Environment, software, evaluation and grading guides. |
| [`examples/`](../examples/README.md) | [Sample report](../examples/sample_report/report.md), [custom agent integration and SciAgent adapter](../examples/custom_harness/README.md). |
| [`evaluation/`](../evaluation/README.md) | Loads tasks, runs client adapters and isolated workspaces, records provenance, scores evidence and serves the optional web UI. |
| [`chemistry_toolbox/`](../chemistry_toolbox/README.md) | [MCP tools](../chemistry_toolbox/mcp/TOOL_CATALOG.md), action implementations, native software, job supervision, searchable manuals and data. |
| [`data_pipeline/`](../data_pipeline/README.md) | Optional local paper processing and paired task construction. It has a separate environment and model cache. |
| [`pyproject.toml`](../pyproject.toml) · [`uv.lock`](../uv.lock) | Framework packaging and Python resolution. The reference scientific environments use separate Conda and pip locks. |
| [`assets/`](../assets/) | Project wordmark and figures displayed on the project homepage. |
| `workspaces/` | One directory per run holds submissions, calculations, logs and grades. Checks and batch summaries live in `.cache/runtime/`. |

When connecting a custom agent, expose only `agent_input/` in its workspace. The evaluator uses the reference materials under `evaluation/` to grade the report and supporting files. See [task inputs](../tasks/README.md#what-the-agent-sees) and [output files](run.md#outputs-and-recovery).
