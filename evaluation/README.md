# Evaluation engine

The evaluation engine prepares isolated workspaces, runs agents and scores their submissions. The [chemistry toolbox](../chemistry_toolbox/README.md) runs scientific software. The [task packages](../tasks/README.md) separate public inputs from private grading criteria.

## Components

| Path | Responsibility |
|---|---|
| `cli.py` | Single-run and batch command-line orchestration |
| `settings.py` | Environment-backed evaluator settings and Agent presets |
| `schemas/` | Validated task models and evaluation launch specifications |
| [`agent_plugins/`](../examples/custom_harness/README.md) | External CLI arguments, request and event formats, sandbox checks and shared response limits. External research sessions do not resume. |
| `execution/` | Workspace construction, Agent adapters, process supervision, and live progress |
| `scoring/` | Judge prompts, deterministic scoring policies, and scoring service |
| `provenance/` | Managed traces, model I/O, token usage, and result summaries |
| `repository.py` | Task/run discovery and safe file-tree access |
| `web/` | Flask API and static browser interface |
| `testing/` | Deterministic test Agent used by local validation |

## Entry points

For the 40 paired questions, follow the [evaluation guide](../examples/guides/run.md). Use the [grading guide](../examples/guides/grading.md) to score saved reports. The following commands start the web application and check one task from the command line, respectively:

```bash
python -m evaluation
python -m evaluation.cli --agent mock --paper-id paper_2a71ffa4b0a90809 --task-type autonomous_research --no-score --dry-run
```

