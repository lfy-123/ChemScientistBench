# Task catalog

[简体中文](README_zh.md) · [Browse by theme](../docs/tasks.md) · [Quick start](../docs/quickstart.md)

| Collection | Questions | Task packages | Use |
| --- | ---: | ---: | --- |
| [Main benchmark](TASK_IDS.md) | 40 | 80 | Paper scores and leaderboard |
| [Additional tasks](unchosen_tasks/README.md) | 47 | 94 | Outside the main study |
| Total | 87 | 174 | Two versions per question |

In [autonomous research](autonomous_research/) (AR) the agent chooses its methods. In [method-guided research](method_guided/) (MG) it also receives a plan. Both versions share a `paper_id`.

## Main benchmark

Use the [T01–T40 lookup](TASK_IDS.md) to match a paper ID to a prompt. [Check both versions of the 40 main tasks](../docs/quickstart.md) or [run T03](../docs/run.md#configure-the-research-agent).

## Additional tasks

The main launcher defaults to T01–T40. Use `--paper-id` for a new paper under `tasks/<mode>/`. For papers in `tasks/unchosen_tasks/`, pick an ID from the [additional task index](unchosen_tasks/README.md). After installing the framework, run this check from the repository root with the generic CLI:

```bash
CSB_TASK_ROOTS="$PWD/tasks/unchosen_tasks" \
  .cache/envs/general-modern-openmpi5/bin/python -m evaluation.cli --agent mock --paper-id paper_0cd74ae20ab933f3 \
  --task-type autonomous_research --no-score --dry-run
```

## What the agent sees

Expose only `agent_input/` to the agent. The evaluator uses [reference evidence and scoring rules](../evaluation/scoring/README.md) under `evaluation/`. Source fields such as `archive_file` identify provenance; they are not required local downloads. The package manifest covers these files, so even a documentation edit inside a task can change its hash.
