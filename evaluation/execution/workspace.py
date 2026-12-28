"""Workspace construction, input extraction, and run instructions."""

from __future__ import annotations

import json
from datetime import datetime, timezone

from chemistry_toolbox.src.catalog import catalog_snapshot, toolbox_overview
from chemistry_toolbox.src.environment_layout import software_root
from chemistry_toolbox.src.visibility import visibility_for_task
from chemistry_toolbox.src.distributed_pool import pool_snapshot

from ..repository import materialize_agent_files
from .instructions import INSTRUCTIONS_TEMPLATE


class WorkspaceLifecycleMixin:
    def _execution_resource_guidance(self) -> str:
        if self.execution_mode == "local":
            return (
                "This run has an evaluator-controlled per-task resource envelope:\n\n"
                f"- CPU: {self.available_cpu_cores} logical cores\n"
                f"- Memory: {self.available_memory_mb} MiB\n"
                f"- GPU: {self.available_gpu_count}\n\n"
                "Each calculation's resource request must fit this envelope. Simultaneous CPU, "
                "memory, and GPU reservations must also fit it. Accepted queued jobs wait for "
                "capacity without reserving resources; their combined requests may exceed the "
                "envelope. Individual requests above the budget are rejected rather than silently reduced."
            )
        snapshot = pool_snapshot()
        cpu_label = (
            "physical cores"
            if snapshot.get("cpu_core_semantics") == "physical"
            else "logical CPUs"
        )
        topology_note = (
            "- SMT sibling threads are excluded from scientific scheduling\n"
            if snapshot.get("cpu_core_semantics") == "physical"
            else (
                f"- Physical cores backing the pool: "
                f"{snapshot['physical_cpu_cores_backing_pool']}\n"
            )
        )
        return (
            "This run uses a toolbox-managed distributed CPU compute pool. The coordinator node "
            "runs the Agent, model calls, MCP services, and scheduler only; it is not available "
            "for scientific calculations.\n\n"
            f"- Compute workers: {snapshot['worker_count']} anonymous nodes\n"
            f"- Total schedulable CPU: {snapshot['total_cpu_cores']} {cpu_label}\n"
            f"{topology_note}"
            f"- Total schedulable memory: {snapshot['total_memory_mb']} MiB\n"
            f"- Maximum per job: {snapshot['maximum_cpu_cores_per_job']} {cpu_label} and "
            f"{snapshot['maximum_memory_mb_per_job']} MiB\n"
            f"- Reference memory ratio: 2000 MiB per {cpu_label[:-1] if cpu_label.endswith('s') else cpu_label}; "
            "this is planning guidance, "
            "not a hard CPU-to-memory ratio\n"
            "- One job never crosses nodes; CPU and memory are requested and reserved independently\n\n"
            "You choose which scientifically independent calculations to submit together and the "
            "CPU/memory request for each, but never choose a worker. Use "
            "`submit_action_batch_async` for independent predefined Actions and "
            "`wait_execution_events` for evaluator-controlled stable completion/failure feedback. "
            "Prepare the complete unique list of independent inputs, group those sharing the same "
            "Action, backend, and settings into batches, and let the toolbox queue excess items. "
            "Reuse pilot results and avoid duplicate inputs across batches. Submit "
            "independent native and analysis jobs together, then pass all their IDs to "
            "`wait_execution_jobs`; the toolbox performs internal supervision, automatic terminal "
            "collection, and stable batched notification while queues continue to fill. Waiting requests are "
            "ordered by CPU, then "
            "memory, from largest to smallest. Submit currently known independent work together "
            "so large jobs are visible before small jobs fragment capacity. Keep dependent stages sequential, "
            "and use the resource snapshot returned by `wait_execution_jobs` when replanning after "
            "completions or failures."
        )

    def _build_instructions(self) -> str:
        data_text = "\n".join(
            f"- `{item['path']}`: {item['description']}" for item in self.task_info["data"]
        ) or "No additional input files."
        deliverable_lines = []
        for item in self.task_info["required_deliverables"]:
            description = item["description"].strip()
            deliverable_lines.append(f"- `{item['path']}`" + (f": {description}" if description else ""))
        task_type = self.task_type
        if task_type == "method_guided":
            default_mode_description = (
                "Use the supplied research plan as your primary approach. Explain any necessary "
                "changes and their impact, and support your conclusions with newly generated evidence."
            )
        elif task_type == "autonomous_research":
            default_mode_description = (
                "The scientific objective and public boundaries are fixed; choose and justify "
                "a valid workflow without access to the private reference."
            )
        else:
            default_mode_description = (
                "The objective is fixed, while scientific planning and execution remain autonomous."
            )
        return INSTRUCTIONS_TEMPLATE.format(
            agent_network_policy=("Autonomous Internet access is enabled for this run." if self.agent_allow_internet else
                "Autonomous Internet access is disabled for this run. Model API and MCP connections remain available; approved data tools may contact their fixed scientific services."),
            software_manual_root=str(software_root() / 'documentation/offline'),
            workspace=str(self.workspace.resolve()),
            task_desc=self.task_text,
            category=self.task_info.get("category", "uncategorized"),
            data_text=data_text,
            scientific_mode=task_type,
            scientific_mode_description=default_mode_description,
            scientific_requirements="Follow the scientific validity requirements stated in the task.",
            execution_resource_guidance=self._execution_resource_guidance(),
            required_deliverables="\n".join(deliverable_lines),
            toolbox_overview=toolbox_overview(
                persistent=self.recovery_enabled or self.agent.get("kind") == "external",
                discovery_mode=self.tool_discovery_mode,
                include_health=True,
                snapshot=(
                    json.loads((self.workspace / "_toolbox_catalog.json").read_text(encoding="utf-8"))
                    if (self.workspace / "_toolbox_catalog.json").is_file()
                    else None
                ),
            ),
        )

    def setup_workspace(self) -> None:
        if not self.task_dir.is_dir():
            raise FileNotFoundError(
                f"Task not found: {self.task_type}/{self.paper_id}"
            )
        self.workspace.mkdir(parents=True, exist_ok=False)
        (self.workspace / ".runtime").mkdir(mode=0o700)
        (self.workspace / "logs").mkdir()
        self.first_started_at = datetime.now(timezone.utc).isoformat()
        self.public_task_files = materialize_agent_files(
            paper_id=self.paper_id,
            task_type=self.task_type,
            destination=self.workspace,
            repository=self.task_repository,
        )
        from .output_contract import prepare_public_output_contract
        prepare_public_output_contract(self.workspace)
        (self.workspace / "data").mkdir(exist_ok=True)
        for directory in (
            "code",
            "outputs",
            "report",
            "report/images",
            "tool_logs",
            "_tool_results",
            "_tool_artifacts",
        ):
            (self.workspace / directory).mkdir(parents=True, exist_ok=True)

        # Public task definitions and input data are immutable inside a run.
        for relative in self.public_task_files:
            path = self.workspace / relative
            if path.is_file():
                path.chmod(0o444)

        catalog = catalog_snapshot(
            include_health=True,
            discovery_mode=self.tool_discovery_mode,
            resource_budget=self.resource_budget_record(),
            visibility=visibility_for_task(self.paper_id),
        )
        (self.workspace / "_toolbox_catalog.json").write_text(
            json.dumps(
                catalog,
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )
        self.instructions_path.write_text(
            self._build_instructions() + f"\nResearch time budget: {self.timeout_seconds} seconds of computation and inference (overlaps counted once). API failures and pauses do not count.\n",
            encoding="utf-8",
        )
        if self.tool_response_profile == "compact_v1":
            from chemistry_toolbox.mcp.response_policy import context_reading_instructions
            with self.instructions_path.open("a", encoding="utf-8") as handle:
                handle.write("\n" + context_reading_instructions() + "\n")
        if self.recovery_enabled:
            with self.instructions_path.open("a", encoding="utf-8") as handle:
                handle.write("\n## Persistent execution\nUse a stable submission_key for each intended computation (native, analysis, or Action). Reuse that key only for a communication retry; changed inputs or a new scientific attempt require a new key. Actions return an asynchronous job_id. Use lookup_execution_submission and list_execution_jobs after disconnection, then wait/collect the original job. Batch item identities are retained. Never resubmit solely because a response was lost. collect_execution_job returns a stable result_receipt_id; acknowledge_execution_result records that you have observed it. Consumed effective research time and model response usage are preserved across recovery; API failures and pauses do not consume research time.\n")
        elif self.agent.get("kind") == "external":
            with self.instructions_path.open("a", encoding="utf-8") as handle:
                handle.write("\n## Managed execution\nAll roles share one run, deadline and computation budget. Use a stable submission_key for each intended native, analysis or Action computation; prefix keys with a role identifier to avoid collisions. Reuse a key only for a communication retry with identical inputs. Actions return asynchronous job IDs; wait/collect their results before finishing. Lookup existing submissions after a tool connection failure instead of duplicating work. Agent session resume is not supported. Returning with active jobs fails final validation and cancels those jobs.\n")
        with self.instructions_path.open("a", encoding="utf-8") as handle:
            handle.write("\nElectronic state policy: " + self.electronic_state_policy + ". Molecular quantum calculations require a declared charge and spin in strict mode. Supply method_spec.charge and method_spec.multiplicity (or the backend's declared spin field), or a structure with explicit state. Unrecognized free-form XYZ comments do not establish electronic state. Inspect execution_feedback for effective values and their sources.\n")
        if self.agent.get("kind") == "antigravity":
            self._agent_environment()
        catalog_path = self.workspace / "_toolbox_catalog.json"
        self._write_meta(
            "ready",
            {
                "instruction_bytes": self.instructions_path.stat().st_size,
                "catalog_snapshot_bytes": catalog_path.stat().st_size,
                "mcp_public_tool_count": len(self._mcp_server_specs()[0].get("tools", [])),
                "public_task_files": self.public_task_files,
            },
        )
        from .output_contract import freeze_public_output_contract
        freeze_public_output_contract(self)
        if self.recovery_enabled:
            from .recovery import freeze_runner
            freeze_runner(self)
        elif self.archive_policy == "indexed" or self.agent.get("kind") == "external" or self._task_source is not None:
            from .recovery import freeze_task_snapshot
            freeze_task_snapshot(self)
        if self.agent.get("kind") == "external":
            from ..agent_plugins.protocol import write_external_request
            write_external_request(self, self.agent)
        self._persist_run_manifest(run_state="ready")
