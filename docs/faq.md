# Frequently asked questions

[All guides](README.md) · [简体中文](zh/faq.md)

### Can I run without a GPU?

Yes. The default research allocation has zero GPUs. Check the [Linux CPU, disk and sandbox requirements](setup.md#prepare-the-host).

### Can I run a single task?

Yes. Specify **both** the paper ID and the mode. [Run T03 only](quickstart.md). A paper ID alone selects both versions.

### How much compute should I plan for?

The [short test](quickstart.md) uses 4 cores and 8 GiB. Default per-run limits are 48 logical CPUs, 200 GiB, 96 effective hours and 2,000 responses. Actual cost depends on your model and usage.

### Do I need Gaussian, ORCA or VASP?

No for preflight. The public installation works without them. Live workflows that rely on restricted programs need the corresponding [licensed inputs](software.md).

### Can I bring my model or agent?

Use a [compatible endpoint](software.md#external-agent-clis) with a built-in client, or [connect a custom CLI](../examples/custom_harness/README.md).

### What changes between AR and MG?

AR lets the agent choose methods. MG adds a plan from the paper. The question, budget and rubric are shared. [Compare T03](tasks.md#how-t03-is-scored).

### Why are only 40 of 87 questions ranked?

The paper evaluates 40 selected questions in two modes. The [other 47](../tasks/unchosen_tasks/README.md) are outside the main study.

### Why 960 reports?

There are 560 autonomous, 240 guided, 80 repeat and 80 higher-effort submissions. [See the breakdown](results.md).

### Can I compare my score directly with the leaderboard?

Not under default settings. Report the task set, tools, budgets and judges alongside any comparison. [Study protocol](grading.md#study-protocol-and-release-defaults).

### Can I resume a run?

[Resume one built-in run](run.md#outputs-and-recovery) from its own directory. External research sessions do not resume. A spent budget is not extended.

### Can I grade a saved report?

Yes, with a [complete local run](run.md#grade-a-saved-submission). A downloaded report alone lacks the required workspace state.

### How do I build my own tasks?

Use the [paper pipeline](../data_pipeline/README.md) to construct task pairs. It is optional for evaluation.
