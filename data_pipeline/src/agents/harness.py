from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import tempfile
import time
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

import jsonschema
from json_repair import repair_json

from src.agents.responses_bridge import ResponsesBridge, _file_first_artifact_complete
from src.contracts import now_utc, write_json
from src.model_client import DEFAULT_REMOTE_API_PROXY


@dataclass(frozen=True)
class AgentRunRequest:
    phase: str
    record_id: str
    workspace: Path
    instructions: str
    output_schema: dict[str, Any]
    timeout_seconds: int = 3600
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentRunResult:
    status: str
    response: dict[str, Any] | None
    harness: str
    model: str
    phase: str
    attempt_id: str
    started_at: str
    duration_seconds: float
    command: list[str]
    exit_code: int | None
    workspace: str
    stdout_path: str | None = None
    stderr_path: str | None = None
    final_message_path: str | None = None
    failure_class: str | None = None
    retryable: bool = False
    tool_calls: int = 0
    error: dict[str, Any] | None = None
    usage: dict[str, Any] = field(default_factory=dict)

    def audit_record(self) -> dict[str, Any]:
        return {key: value for key, value in self.__dict__.items() if key != "response"}


class AgentExecutionError(RuntimeError):
    def __init__(
        self,
        message: str,
        *,
        failure_class: str,
        retryable: bool,
        result: AgentRunResult | None = None,
    ) -> None:
        super().__init__(message)
        self.failure_class = failure_class
        self.retryable = retryable
        self.result = result


def _apply_schema_defaults(value: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
    """Apply only defaults declared explicitly by the response contract."""

    output = json.loads(json.dumps(value, ensure_ascii=False))

    def apply(node: Any, node_schema: Any) -> None:
        if not isinstance(node_schema, dict):
            return
        if isinstance(node, dict):
            for key, child_schema in (node_schema.get("properties") or {}).items():
                if key not in node and isinstance(child_schema, dict) and "default" in child_schema:
                    node[key] = json.loads(json.dumps(child_schema["default"], ensure_ascii=False))
                if key in node:
                    apply(node[key], child_schema)
        elif isinstance(node, list):
            child_schema = node_schema.get("items")
            for child in node:
                apply(child, child_schema)

    apply(output, schema)
    return output


def _validated_agent_response(
    response: dict[str, Any],
    *,
    request: AgentRunRequest,
) -> dict[str, Any]:
    """Validate the small terminal receipt returned by the Agent CLI.

    Scientific artifacts are written directly by the Agent into its file-first
    workspace. A malformed terminal message may use the exact Agent-written
    receipt only after the file-first barrier and receipt schema pass; the
    stages still independently validate source, artifact hashes and science.
    """

    candidates = [response]
    if len(response) == 1:
        wrapped = next(iter(response.values()))
        if isinstance(wrapped, dict):
            candidates.insert(0, wrapped)
    response_error: jsonschema.ValidationError | None = None
    for candidate in candidates:
        normalized = _apply_schema_defaults(candidate, request.output_schema)
        try:
            jsonschema.validate(normalized, request.output_schema)
            return normalized
        except jsonschema.ValidationError as exc:
            response_error = exc
    assert response_error is not None
    raise response_error


def _file_first_transport_receipt(request: AgentRunRequest, bridge: ResponsesBridge | None) -> dict[str, Any] | None:
    """Recover transport only; never create a receipt or change its decisions."""
    names = {"stage06_final_task_synthesis": "construction_receipt.json",
             "final_task_scientific_audit": "audit_receipt.json"}
    name = names.get(request.phase)
    if name is None or bridge is None or not _file_first_artifact_complete(
        bridge.file_first_artifact_path, bridge.file_first_required_files,
        bridge.file_first_required_modified_files, bridge.file_first_modified_baseline_fingerprints,
        bridge.file_first_completion_variants,
    ):
        return None
    path = request.workspace / "outputs" / name
    if path.is_symlink():
        return None
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
        jsonschema.validate(receipt, request.output_schema)
    except (OSError, ValueError, jsonschema.ValidationError):
        return None
    if receipt.get("paper_id") != request.record_id:
        return None
    return receipt


def _codex_stdout_usage(path: Path) -> dict[str, Any]:
    """Read cumulative token usage from Codex's terminal JSONL event stream."""

    if not path.is_file():
        return {}
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return {}
    completed: list[dict[str, Any]] = []
    for line in lines:
        try:
            event = json.loads(line)
        except (TypeError, ValueError, json.JSONDecodeError):
            continue
        if event.get("type") == "turn.completed" and isinstance(event.get("usage"), dict):
            completed.append(event["usage"])
    if not completed:
        return {}
    usage = completed[-1]
    prompt = int(usage.get("input_tokens") or 0)
    cache_hit = int(usage.get("cached_input_tokens") or 0)
    output = int(usage.get("output_tokens") or 0)
    reasoning = int(usage.get("reasoning_output_tokens") or 0)
    return {
        "source": "codex_turn_completed",
        "request_count": len(completed),
        "prompt_tokens": prompt,
        "prompt_cache_hit_tokens": cache_hit,
        "prompt_cache_miss_tokens": max(0, prompt - cache_hit),
        "cache_write_input_tokens": int(usage.get("cache_write_input_tokens") or 0),
        "completion_tokens": output,
        "reasoning_output_tokens": reasoning,
        "total_tokens": prompt + output,
    }


def _agent_usage_summary(bridge: ResponsesBridge | None, stdout_path: Path) -> dict[str, Any]:
    bridge_usage = bridge.usage_summary() if bridge is not None else {}
    if int(bridge_usage.get("total_tokens") or 0) > 0:
        return {"source": "responses_bridge", **bridge_usage}
    return {**bridge_usage, **_codex_stdout_usage(stdout_path)}


def agent_model_fields(agent_run: dict[str, Any] | None) -> dict[str, Any]:
    """Expose only model and fallback metadata for the construction and audit records."""
    usage = agent_run.get("usage") if isinstance(agent_run, dict) else None
    usage = usage if isinstance(usage, dict) else {}
    return {
        "model_returned": usage.get("model_returned"),
        "models_returned": usage.get("models_returned") or [],
        "fallback_used": bool(usage.get("fallback_used")),
    }


class AgentHarness(ABC):
    def __init__(
        self,
        *,
        name: str,
        config: dict[str, Any],
        model_config: dict[str, Any],
        model_client: Any = None,
    ) -> None:
        self.name = name
        self.config = dict(config)
        self.model_config = dict(model_config)
        self.model_client = model_client

    @property
    def model(self) -> str:
        return str(self.model_config.get("model") or "")

    @abstractmethod
    def run(self, request: AgentRunRequest) -> AgentRunResult:
        raise NotImplementedError

    def command_preview(self, request: AgentRunRequest) -> list[str]:
        raise NotImplementedError


def _progress_signature(
    workspace: Path,
    *,
    artifact_root: Path | None,
    activity_path: Path,
) -> tuple[tuple[str, int, int], ...]:
    """Read cheap mtime/size signals used by the process watchdog."""

    paths = [
        activity_path,
        workspace / "_bridge_trace.jsonl",
        workspace / "_agent_stdout.jsonl",
        workspace / "_agent_stderr.log",
    ]
    if artifact_root is not None:
        paths.append(artifact_root)
    values: list[tuple[str, int, int]] = []
    for path in paths:
        try:
            stat = path.stat()
        except OSError:
            values.append((str(path), 0, 0))
        else:
            values.append((str(path), int(stat.st_size), int(stat.st_mtime_ns)))
    return tuple(values)


def _artifact_tree_signature(root: Path | None) -> tuple[int, int, int] | None:
    """Return file count, latest mtime and total bytes for an artifact tree."""

    if root is None or not root.is_dir():
        return None
    count = 0
    latest = 0
    total_bytes = 0
    try:
        paths = root.rglob("*")
        for path in paths:
            if not path.is_file() or path.is_symlink():
                continue
            stat = path.stat()
            count += 1
            latest = max(latest, int(stat.st_mtime_ns))
            total_bytes += int(stat.st_size)
    except OSError:
        return (count, latest, total_bytes)
    return (count, latest, total_bytes)


def _relative_files_complete(root: Path | None, relative_files: list[str]) -> bool:
    """Check a milestone file set without allowing paths outside the workspace."""

    if not relative_files:
        return True
    if root is None:
        return False
    try:
        root = root.resolve()
    except OSError:
        return False
    for value in relative_files:
        relative = Path(value)
        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
            return False
        path = (root / relative).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            return False
        if not path.is_file() or path.is_symlink():
            return False
        try:
            if path.stat().st_size <= 0:
                return False
            if path.suffix.casefold() == ".json":
                json.loads(path.read_text(encoding="utf-8", errors="strict"))
        except (OSError, UnicodeError, ValueError, json.JSONDecodeError):
            return False
    return True


class CliAgentHarness(AgentHarness):
    executable = ""

    def run(self, request: AgentRunRequest) -> AgentRunResult:
        workspace = request.workspace.expanduser().resolve()
        workspace.mkdir(parents=True, exist_ok=True)
        instruction_path = workspace / "INSTRUCTIONS.md"
        schema_path = workspace / "output.schema.json"
        stdout_path = workspace / "_agent_stdout.jsonl"
        stderr_path = workspace / "_agent_stderr.log"
        final_path = workspace / "_final_message.txt"
        instruction_path.write_text(request.instructions, encoding="utf-8")
        write_json(schema_path, request.output_schema)
        attempt_id = f"attempt_{uuid.uuid4().hex[:12]}"
        started_at = now_utc()
        started = time.monotonic()
        bridge: ResponsesBridge | None = None
        process: subprocess.Popen[str] | None = None
        isolation_root: Path | None = None
        command: list[str] = []
        exit_code: int | None = None
        try:
            if shutil.which(self.executable) is None:
                raise AgentExecutionError(
                    f"Agent executable is not installed: {self.executable}",
                    failure_class="harness_unavailable",
                    retryable=True,
                )
            bridge = self._bridge(request)
            if bridge is not None:
                bridge.__enter__()
            command = self._build_command(
                request=request,
                instruction_path=instruction_path,
                schema_path=schema_path,
                final_path=final_path,
                bridge=bridge,
            )
            if bool(self.config.get("filesystem_isolation", True)) and os.name == "posix":
                command, isolation_root = self._isolate_command(command, workspace)
            environment = self._environment(bridge)
            transport_error = None
            response = None
            with (
                stdout_path.open("w", encoding="utf-8") as stdout,
                stderr_path.open("w", encoding="utf-8") as stderr,
            ):
                process = subprocess.Popen(
                    command,
                    cwd=workspace,
                    env=environment,
                    stdout=stdout,
                    stderr=stderr,
                    text=True,
                    start_new_session=os.name == "posix",
                )
                try:
                    exit_code = self._wait_for_process(process, request)
                except AgentExecutionError as exc:
                    # The terminal watchdog has stopped the writer. A finalized
                    # on-disk receipt can recover transport, but never bypasses
                    # the stages' source, snapshot, blind-review or release gates.
                    if (exc.failure_class != "agent_terminal_response_timeout"
                            or process.poll() is None):
                        raise
                    response = _file_first_transport_receipt(request, bridge)
                    if response is None:
                        raise
                    exit_code = process.poll()
                    transport_error = {
                        "error_type": "agent_receipt_transport_fallback",
                        "cause": exc.failure_class,
                        "message": "Terminal transport timed out; recovered the exact finalized Agent-written receipt, pending external validation.",
                    }
            if response is None and exit_code != 0:
                stderr_tail = _tail(stderr_path, 5000)
                failure_class, retryable = classify_cli_failure(stderr_tail)
                raise AgentExecutionError(
                    f"{self.name} exited with code {exit_code}: {stderr_tail[-1000:]}",
                    failure_class=failure_class,
                    retryable=retryable,
                )
            try:
                if response is None:
                    response = self._parse_response(stdout_path, final_path)
                response = _validated_agent_response(response, request=request)
            except (ValueError, jsonschema.ValidationError) as exc:
                response = _file_first_transport_receipt(request, bridge)
                if response is None:
                    raise
                transport_error = {
                    "error_type": "agent_receipt_transport_fallback",
                    "message": f"Terminal message was invalid ({type(exc).__name__}); using the exact schema-valid Agent-written receipt, pending external validation.",
                }
            usage = _agent_usage_summary(bridge, stdout_path)
            if bridge is not None:
                self._check_provider_model(bridge)
            result = AgentRunResult(
                status="succeeded",
                response=response,
                harness=self.name,
                model=self.model,
                phase=request.phase,
                attempt_id=attempt_id,
                started_at=started_at,
                duration_seconds=round(time.monotonic() - started, 3),
                command=_redact_command(command),
                exit_code=exit_code,
                workspace=str(workspace),
                stdout_path=str(stdout_path),
                stderr_path=str(stderr_path),
                final_message_path=str(final_path) if final_path.exists() else None,
                tool_calls=bridge.tool_call_count if bridge is not None else 0,
                usage=usage,
                error=transport_error,
            )
            write_json(workspace / "agent_run.json", result.audit_record())
            return result
        except AgentExecutionError as exc:
            result = AgentRunResult(
                status="failed",
                response=None,
                harness=self.name,
                model=self.model,
                phase=request.phase,
                attempt_id=attempt_id,
                started_at=started_at,
                duration_seconds=round(time.monotonic() - started, 3),
                command=_redact_command(command),
                exit_code=exit_code,
                workspace=str(workspace),
                stdout_path=str(stdout_path) if stdout_path.exists() else None,
                stderr_path=str(stderr_path) if stderr_path.exists() else None,
                final_message_path=str(final_path) if final_path.exists() else None,
                failure_class=exc.failure_class,
                retryable=exc.retryable,
                tool_calls=bridge.tool_call_count if bridge is not None else 0,
                usage=_agent_usage_summary(bridge, stdout_path),
                error={"error_type": type(exc).__name__, "message": str(exc)},
            )
            write_json(workspace / "agent_run.json", result.audit_record())
            exc.result = result
            raise
        except (jsonschema.ValidationError, ValueError, json.JSONDecodeError) as exc:
            result = AgentRunResult(
                status="failed",
                response=None,
                harness=self.name,
                model=self.model,
                phase=request.phase,
                attempt_id=attempt_id,
                started_at=started_at,
                duration_seconds=round(time.monotonic() - started, 3),
                command=_redact_command(command),
                exit_code=exit_code,
                workspace=str(workspace),
                stdout_path=str(stdout_path) if stdout_path.exists() else None,
                stderr_path=str(stderr_path) if stderr_path.exists() else None,
                final_message_path=str(final_path) if final_path.exists() else None,
                failure_class="invalid_agent_output",
                retryable=True,
                tool_calls=bridge.tool_call_count if bridge is not None else 0,
                usage=_agent_usage_summary(bridge, stdout_path),
                error={"error_type": type(exc).__name__, "message": str(exc)[:3000]},
            )
            write_json(workspace / "agent_run.json", result.audit_record())
            raise AgentExecutionError(
                f"{self.name} returned invalid structured output: {exc}",
                failure_class="invalid_agent_output",
                retryable=True,
                result=result,
            ) from exc
        finally:
            if process is not None and process.poll() is None:
                self._terminate(process)
            if bridge is not None:
                bridge.__exit__(None, None, None)
            if isolation_root is not None:
                shutil.rmtree(isolation_root, ignore_errors=True)

    def command_preview(self, request: AgentRunRequest) -> list[str]:
        workspace = request.workspace.resolve()
        return self._build_command(
            request=request,
            instruction_path=workspace / "INSTRUCTIONS.md",
            schema_path=workspace / "output.schema.json",
            final_path=workspace / "_final_message.txt",
            bridge=None,
        )

    def _check_provider_model(self, bridge: ResponsesBridge) -> None:
        accepted = {self.model.casefold(), *(name.casefold() for name in self.model_config.get("accepted_returned_models", []))}
        returned = bridge.returned_models
        if not returned or len(returned) != len(bridge.usage_records):
            raise AgentExecutionError("Missing provider model ID", failure_class="model_mismatch", retryable=False)
        if bridge.fallback_used or any(name.casefold() not in accepted for name in returned):
            raise AgentExecutionError(f"Expected {self.model} without fallback, received {sorted(set(returned))}",
                                      failure_class="model_mismatch", retryable=False)

    def _wait_for_process(self, process: subprocess.Popen[str], request: AgentRunRequest) -> int:
        """Wait for a CLI Agent while bounding a post-artifact hang.

        A file-first Agent can finish writing every required artifact and then
        remain stuck in the CLI/provider transport before creating
        ``--output-last-message``.  Waiting only on ``process.wait`` would hold
        a batch worker until the much longer phase timeout.  Once the declared
        artifact tree is complete, allow a short, configurable grace period for
        the terminal response, then classify the attempt as a retryable
        technical transport failure. The caller can recover the exact finalized
        on-disk receipt after stopping the writer; all stage-level validation
        still runs before any publication.
        """

        timeout_seconds = max(1.0, float(request.timeout_seconds))
        idle_timeout_seconds = max(
            1.0,
            float(
                request.metadata.get(
                    "idle_timeout_seconds",
                    self.config.get("idle_timeout_seconds", 300),
                )
            ),
        )
        first_milestone_timeout_seconds = max(
            1.0,
            float(
                request.metadata.get(
                    "first_milestone_timeout_seconds",
                    self.config.get("first_milestone_timeout_seconds", timeout_seconds),
                )
            ),
        )
        post_milestone_timeout_seconds = max(
            1.0,
            float(
                request.metadata.get(
                    "post_milestone_timeout_seconds",
                    self.config.get("post_milestone_timeout_seconds", timeout_seconds),
                )
            ),
        )
        grace_seconds = max(
            0.0,
            float(
                request.metadata.get(
                    "file_first_terminal_grace_seconds",
                    self.config.get("file_first_terminal_grace_seconds", 180),
                )
            ),
        )
        artifact_root: Path | None = None
        artifact_value = request.metadata.get("file_first_artifact_path")
        if artifact_value:
            relative = Path(str(artifact_value))
            if not relative.is_absolute() and ".." not in relative.parts:
                artifact_root = (request.workspace / relative).resolve()
        required_files = [
            str(value) for value in request.metadata.get("file_first_required_files") or []
        ]
        required_modified_files = [
            str(value) for value in request.metadata.get("file_first_required_modified_files") or []
        ]
        completion_variants = [
            value
            for value in request.metadata.get("file_first_completion_variants") or []
            if isinstance(value, dict)
        ]
        first_milestone_files = [
            str(value) for value in request.metadata.get("first_milestone_files") or []
        ]
        activity_path = request.workspace / str(
            request.metadata.get("activity_path", "_agent_activity.json")
        )
        terminal_seen_at: float | None = None
        started = time.monotonic()
        last_activity_at = started
        first_milestone_at: float | None = None
        last_artifact_progress_at = started
        previous_signature: tuple[tuple[str, int, int], ...] = ()
        previous_artifact_signature: tuple[int, int, int] | None = None
        while True:
            exit_code = process.poll()
            if exit_code is not None:
                return int(exit_code)
            now = time.monotonic()
            signature = _progress_signature(
                request.workspace,
                artifact_root=artifact_root,
                activity_path=activity_path,
            )
            if signature != previous_signature:
                last_activity_at = now
                previous_signature = signature
            artifact_signature = _artifact_tree_signature(artifact_root)
            if artifact_signature != previous_artifact_signature:
                last_artifact_progress_at = now
                last_activity_at = now
                previous_artifact_signature = artifact_signature
            first_milestone_complete = _relative_files_complete(
                artifact_root, first_milestone_files
            )
            if first_milestone_complete and first_milestone_at is None:
                first_milestone_at = now
            if not first_milestone_complete:
                if now - started >= first_milestone_timeout_seconds:
                    self._terminate(process)
                    raise AgentExecutionError(
                        "Agent did not write its first required milestone within the deadline",
                        failure_class="agent_no_first_milestone",
                        retryable=True,
                    )
                # A bridge heartbeat keeps this timer from firing while a
                # healthy upstream request is in flight; it does not count as
                # scientific progress for the first-milestone deadline.
            if now - last_activity_at >= idle_timeout_seconds:
                self._terminate(process)
                raise AgentExecutionError(
                    "Agent produced no bridge, process, or artifact activity within the idle deadline",
                    failure_class="agent_idle_timeout",
                    retryable=True,
                )
            if first_milestone_complete and now - last_artifact_progress_at >= post_milestone_timeout_seconds:
                self._terminate(process)
                raise AgentExecutionError(
                    "Agent stopped making artifact progress after its first milestone",
                    failure_class="agent_post_milestone_timeout",
                    retryable=True,
                )
            if _file_first_artifact_complete(
                artifact_root,
                required_files,
                required_modified_files,
                {},
                completion_variants,
            ):
                if terminal_seen_at is None:
                    terminal_seen_at = now
                elif now - terminal_seen_at >= grace_seconds:
                    self._terminate(process)
                    raise AgentExecutionError(
                        "file-first artifacts completed but the Agent did not return "
                        "the terminal receipt within the grace period",
                        failure_class="agent_terminal_response_timeout",
                        retryable=True,
                    )
            else:
                terminal_seen_at = None
            if now - started >= timeout_seconds:
                self._terminate(process)
                raise AgentExecutionError(
                    f"{self.name} timed out after {request.timeout_seconds} seconds",
                    failure_class="agent_timeout",
                    retryable=True,
                )
            time.sleep(min(0.5, max(0.05, timeout_seconds - (now - started))))

    @staticmethod
    def _descendant_pids(pid: int) -> set[int]:
        """Return descendants of *pid* using the portable procfs view."""

        if os.name != "posix":
            return set()
        parent_map: dict[int, int] = {}
        for entry in Path("/proc").iterdir():
            if not entry.name.isdigit():
                continue
            try:
                status = (entry / "status").read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            parent = next(
                (
                    int(line.split("\t", 1)[1])
                    for line in status.splitlines()
                    if line.startswith("PPid:\t") and line.split("\t", 1)[1].isdigit()
                ),
                None,
            )
            if parent is not None:
                parent_map[int(entry.name)] = parent
        descendants: set[int] = set()
        frontier = {pid}
        while frontier:
            children = {child for child, parent in parent_map.items() if parent in frontier}
            children -= descendants
            descendants.update(children)
            frontier = children
        return descendants

    def _bridge(self, request: AgentRunRequest) -> ResponsesBridge | None:
        return None

    def _environment(self, bridge: ResponsesBridge | None) -> dict[str, str]:
        environment = os.environ.copy()
        environment["PYTHONUNBUFFERED"] = "1"
        return environment

    def _isolate_command(self, command: list[str], workspace: Path) -> tuple[list[str], Path]:
        unshare = shutil.which("unshare")
        executable = shutil.which(str(self.config.get("executable") or self.executable))
        if not unshare or not executable:
            raise AgentExecutionError(
                "mount-namespace filesystem isolation is unavailable",
                failure_class="harness_isolation_unavailable",
                retryable=False,
            )
        root = Path(tempfile.mkdtemp(prefix="csb-agent-rootfs-"))
        helper = Path(__file__).with_name("namespace_exec.py").resolve()
        return (
            [
                unshare,
                "--user",
                "--map-root-user",
                "--mount",
                "--pid",
                "--fork",
                os.sys.executable,
                str(helper),
                "--workspace",
                str(workspace),
                "--rootfs",
                str(root),
                "--executable",
                executable,
                "--",
                *command,
            ],
            root,
        )

    @abstractmethod
    def _build_command(
        self,
        *,
        request: AgentRunRequest,
        instruction_path: Path,
        schema_path: Path,
        final_path: Path,
        bridge: ResponsesBridge | None,
    ) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def _parse_response(self, stdout_path: Path, final_path: Path) -> dict[str, Any]:
        raise NotImplementedError

    @staticmethod
    def _terminate(process: subprocess.Popen[str]) -> None:
        if os.name == "posix":
            descendants = CliAgentHarness._descendant_pids(process.pid)
            if process.poll() is None:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except (ProcessLookupError, subprocess.TimeoutExpired):
                    pass
            for child in descendants:
                try:
                    os.kill(child, signal.SIGTERM)
                except ProcessLookupError:
                    continue
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            # Children such as namespace helpers or Node launchers may create
            # their own session and therefore escape killpg.  Kill the saved
            # descendants directly after the grace period as well.
            descendants.update(CliAgentHarness._descendant_pids(process.pid))
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            for child in descendants:
                try:
                    os.kill(child, signal.SIGKILL)
                except ProcessLookupError:
                    continue
            try:
                process.wait(timeout=5)
            except (subprocess.TimeoutExpired, ChildProcessError):
                pass
            return
        process.kill()


class CodexHarness(CliAgentHarness):
    executable = "codex"

    def _bridge(self, request: AgentRunRequest) -> ResponsesBridge | None:
        wire_api = str(
            request.metadata.get("codex_wire_api")
            or self.model_config.get("codex_wire_api")
            or self.config.get("codex_wire_api")
            or "chat_completions"
        ).casefold()
        key_name = str(self.model_config.get("api_key_env") or "")
        api_key = os.environ.get(key_name, "")
        if not api_key:
            raise AgentExecutionError(
                f"missing API key environment variable: {key_name}",
                failure_class="missing_credentials",
                retryable=True,
            )
        file_first_value = request.metadata.get("file_first_artifact_path")
        file_first_path: Path | None = None
        file_first_required_files: list[str] = []
        file_first_required_modified_files: list[str] = []
        file_first_completion_variants: list[dict[str, Any]] = []
        if file_first_value:
            file_first_relative = Path(str(file_first_value))
            if file_first_relative.is_absolute() or ".." in file_first_relative.parts:
                raise AgentExecutionError(
                    "file-first artifact path must be workspace-relative",
                    failure_class="invalid_agent_configuration",
                    retryable=False,
                )
            file_first_path = (request.workspace / file_first_relative).resolve()
            try:
                file_first_path.relative_to(request.workspace.resolve())
            except ValueError as exc:
                raise AgentExecutionError(
                    "file-first artifact path escapes the Agent workspace",
                    failure_class="invalid_agent_configuration",
                    retryable=False,
                ) from exc
            for value in request.metadata.get("file_first_required_files") or []:
                relative = Path(str(value))
                if relative.is_absolute() or ".." in relative.parts:
                    raise AgentExecutionError(
                        "file-first required file must be artifact-relative",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                file_first_required_files.append(relative.as_posix())
            for value in request.metadata.get("file_first_required_modified_files") or []:
                relative = Path(str(value))
                if relative.is_absolute() or ".." in relative.parts:
                    raise AgentExecutionError(
                        "file-first modified file must be artifact-relative",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                file_first_required_modified_files.append(relative.as_posix())
            for raw_variant in request.metadata.get("file_first_completion_variants") or []:
                if not isinstance(raw_variant, dict):
                    raise AgentExecutionError(
                        "file-first completion variant must be an object",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                values = raw_variant.get("required_files") or []
                if not isinstance(values, list) or not values:
                    raise AgentExecutionError(
                        "file-first completion variant is invalid",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                normalized_files: list[str] = []
                for value in values:
                    relative = Path(str(value))
                    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
                        raise AgentExecutionError(
                            "file-first variant file must be artifact-relative",
                            failure_class="invalid_agent_configuration",
                            retryable=False,
                        )
                    normalized_files.append(relative.as_posix())
                selectors = raw_variant.get("selectors")
                if selectors is None and raw_variant.get("selector_file"):
                    selectors = [
                        {
                            "file": raw_variant.get("selector_file"),
                            "field": raw_variant.get("selector_field"),
                            "equals": raw_variant.get("selector_equals"),
                        }
                    ]
                if not isinstance(selectors, list) or not selectors:
                    raise AgentExecutionError(
                        "file-first completion variant requires JSON selectors",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                normalized_selectors: list[dict[str, Any]] = []
                for selector in selectors:
                    if not isinstance(selector, dict):
                        raise AgentExecutionError(
                            "file-first completion selector must be an object",
                            failure_class="invalid_agent_configuration",
                            retryable=False,
                        )
                    relative = Path(str(selector.get("file") or ""))
                    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
                        raise AgentExecutionError(
                            "file-first selector file must be artifact-relative",
                            failure_class="invalid_agent_configuration",
                            retryable=False,
                        )
                    normalized = {
                        "file": relative.as_posix(),
                        "field": str(selector.get("field") or ""),
                    }
                    if "in" in selector:
                        allowed = selector.get("in")
                        if not isinstance(allowed, list) or not allowed:
                            raise AgentExecutionError(
                                "file-first selector in-list must be non-empty",
                                failure_class="invalid_agent_configuration",
                                retryable=False,
                            )
                        normalized["in"] = allowed
                    else:
                        normalized["equals"] = selector.get("equals")
                    normalized_selectors.append(normalized)
                normalized_matches: list[dict[str, Any]] = []
                matches = raw_variant.get("matches") or []
                if not isinstance(matches, list):
                    raise AgentExecutionError(
                        "file-first completion matches must be a list",
                        failure_class="invalid_agent_configuration",
                        retryable=False,
                    )
                for binding in matches:
                    if not isinstance(binding, dict):
                        raise AgentExecutionError(
                            "file-first completion match must be an object",
                            failure_class="invalid_agent_configuration",
                            retryable=False,
                        )
                    normalized_binding: dict[str, Any] = {}
                    for side in ("left", "right"):
                        relative = Path(str(binding.get(f"{side}_file") or ""))
                        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
                            raise AgentExecutionError(
                                "file-first match file must be artifact-relative",
                                failure_class="invalid_agent_configuration",
                                retryable=False,
                            )
                        normalized_binding[f"{side}_file"] = relative.as_posix()
                        normalized_binding[f"{side}_field"] = str(
                            binding.get(f"{side}_field") or ""
                        )
                    normalized_matches.append(normalized_binding)
                file_first_completion_variants.append(
                    {
                        "required_files": normalized_files,
                        "selectors": normalized_selectors,
                        "matches": normalized_matches,
                    }
                )
        return ResponsesBridge(
            upstream_wire_api=wire_api,
            upstream_base_url=str(self.model_config["base_url"]),
            api_key=api_key,
            model=self.model,
            timeout_seconds=float(self.model_config.get("timeout_seconds", 900)),
            proxy_url=_model_proxy_url(self.model_config),
            chat_template_kwargs=self.model_config.get("chat_template_kwargs"),
            thinking=self.model_config.get("thinking"),
            max_tokens=int(self.model_config.get("max_tokens", 16384)),
            finalization_max_tokens=int(self.config.get("finalization_max_tokens", 32768)),
            prefer_json_schema=bool(
                request.metadata.get(
                    "codex_chat_json_schema",
                    self.config.get("codex_chat_json_schema", False),
                )
            ),
            tool_choice_policy=str(
                request.metadata.get("tool_choice_policy")
                or self.model_config.get(
                    "tool_choice_policy", self.config.get("tool_choice_policy", "auto")
                )
            ),
            response_format_policy=str(
                request.metadata.get("response_format_policy")
                or self.model_config.get(
                    "response_format_policy",
                    self.config.get("response_format_policy", "auto"),
                )
            ),
            max_tool_calls=int(
                request.metadata["max_tool_calls"]
                if request.metadata.get("max_tool_calls") is not None
                else self.config.get("max_tool_calls", 24)
            ),
            finalization_reserve=int(
                request.metadata["finalization_reserve"]
                if request.metadata.get("finalization_reserve") is not None
                else self.config.get("finalization_reserve", 4)
            ),
            # Codex is the sole Stage06/07 production harness.  Its terminal
            # response is always gated by the file-first artifact contract;
            # the removed inline/compiler protocol cannot disable that barrier.
            artifact_finalization_required=True,
            file_first_artifact_path=file_first_path,
            file_first_required_files=file_first_required_files,
            file_first_required_modified_files=file_first_required_modified_files,
            file_first_completion_variants=file_first_completion_variants,
            max_tool_output_characters=int(
                request.metadata.get(
                    "max_tool_output_characters",
                    self.config.get("max_tool_output_characters", 12000),
                )
            ),
            retries=int(self.model_config.get("retries", 2)),
        )

    def _environment(self, bridge: ResponsesBridge | None) -> dict[str, str]:
        environment = super()._environment(bridge)
        for key in list(environment):
            if key.endswith("_API_KEY") or key in {
                "OPENAI_API_KEY",
                "CODEX_API_KEY",
                "ANTHROPIC_API_KEY",
            }:
                environment.pop(key, None)
        for key in {
            "HTTP_PROXY",
            "HTTPS_PROXY",
            "ALL_PROXY",
            "http_proxy",
            "https_proxy",
            "all_proxy",
        }:
            environment.pop(key, None)
        # Direct Responses mode sends the request from Codex to the configured
        # upstream. Keep the role credential inside the child only for that
        # mode; bridge mode intentionally never exports it.
        if bridge is None:
            key_name = str(self.model_config.get("api_key_env") or "")
            api_key = os.environ.get(key_name, "")
            if api_key:
                environment["OPENAI_API_KEY"] = api_key
        return environment

    def _build_command(
        self,
        *,
        request: AgentRunRequest,
        instruction_path: Path,
        schema_path: Path,
        final_path: Path,
        bridge: ResponsesBridge | None,
    ) -> list[str]:
        base_url = (
            bridge.base_url
            if bridge is not None
            else str(self.model_config.get("base_url") or "").rstrip("/")
        )
        provider = "csb_pipeline"
        command = [
            str(self.config.get("executable") or self.executable),
            "exec",
            "--ignore-user-config",
            "--ignore-rules",
            "--skip-git-repo-check",
            "--ephemeral",
            "-C",
            str(request.workspace.resolve()),
            "--sandbox",
            "danger-full-access",
            "--json",
            "--output-schema",
            str(schema_path.resolve()),
            "--output-last-message",
            str(final_path.resolve()),
            "-m",
            self.model,
            "-c",
            f'model_provider="{provider}"',
            "-c",
            f'model_providers.{provider}.name="ChemScientistBench"',
            "-c",
            f"model_providers.{provider}.base_url={json.dumps(base_url)}",
            "-c",
            # Codex CLI speaks its Responses protocol to the local bridge.  The
            # model-level codex_wire_api controls the bridge's upstream wire;
            # it must not be passed through as a Codex CLI enum (which currently
            # accepts only `responses`).
            f'model_providers.{provider}.wire_api="responses"',
            "-c",
            f"model_providers.{provider}.requires_openai_auth={'true' if bridge is None else 'false'}",
            "-c",
            'approval_policy="never"',
            "-c",
            f"model_context_window={int(self.config.get('model_context_window', 1_000_000))}",
            "-c",
            f"model_auto_compact_token_limit={int(self.config.get('model_auto_compact_token_limit', 750_000))}",
            "-c",
            f"model_auto_compact_token_limit_scope={json.dumps(str(self.config.get('model_auto_compact_token_limit_scope', 'total')))}",
            "-c",
            "sandbox_workspace_write.network_access=false",
        ]
        reasoning_effort = (
            request.metadata.get("reasoning_effort")
            or self.model_config.get("reasoning_effort")
            or self.config.get("reasoning_effort")
        )
        if reasoning_effort:
            command.extend(
                [
                    "-c",
                    f"model_reasoning_effort={json.dumps(str(reasoning_effort).casefold())}",
                ]
            )
        command.append(request.instructions)
        return command

    def _parse_response(self, stdout_path: Path, final_path: Path) -> dict[str, Any]:
        if not final_path.is_file():
            raise ValueError("Codex did not create --output-last-message")
        return _parse_json_object(final_path.read_text(encoding="utf-8", errors="replace"))


class MockHarness(AgentHarness):
    def run(self, request: AgentRunRequest) -> AgentRunResult:
        responder: Callable[[AgentRunRequest], dict[str, Any]] | None = self.config.get(
            "mock_responder"
        )
        responses = self.config.get("mock_responses") or {}
        response = responder(request) if responder else responses.get(request.phase)
        if response is None:
            raise AgentExecutionError(
                f"no mock response configured for {request.phase}",
                failure_class="mock_response_missing",
                retryable=False,
            )
        response = _apply_schema_defaults(response, request.output_schema)
        jsonschema.validate(response, request.output_schema)
        request.workspace.mkdir(parents=True, exist_ok=True)
        write_json(request.workspace / "mock_response.json", response)
        return AgentRunResult(
            status="succeeded",
            response=response,
            harness=self.name,
            model=self.model or "mock",
            phase=request.phase,
            attempt_id=f"attempt_{uuid.uuid4().hex[:12]}",
            started_at=now_utc(),
            duration_seconds=0.0,
            command=["mock"],
            exit_code=0,
            workspace=str(request.workspace),
        )


def create_agent_harness(
    name: str,
    *,
    config: dict[str, Any],
    model_config: dict[str, Any],
    model_client: Any = None,
) -> AgentHarness:
    normalized = str(name or "").strip().casefold()
    classes: dict[str, type[AgentHarness]] = {
        "codex": CodexHarness,
        "mock": MockHarness,
    }
    if normalized not in classes:
        raise ValueError(
            f"unsupported Agent harness {name!r}; expected codex or mock"
        )
    return classes[normalized](
        name=normalized,
        config=config,
        model_config=model_config,
        model_client=model_client,
    )


def classify_cli_failure(text: str) -> tuple[str, bool]:
    normalized = text.casefold()
    if any(value in normalized for value in ("timed out", "timeout", "deadline exceeded")):
        return "agent_timeout", True
    if any(
        value in normalized
        for value in (
            "connection reset",
            "connection refused",
            "connection failed",
            "502 bad gateway",
            "503 service unavailable",
            "504 gateway timeout",
            "rate limit",
            "capacity",
        )
    ):
        return "model_endpoint_unavailable", True
    if "not found" in normalized and "codex" in normalized:
        return "harness_unavailable", True
    if any(value in normalized for value in ("unauthorized", "forbidden", "invalid api key")):
        return "authentication_failed", True
    return "agent_process_failed", True


def _parse_json_object(content: str) -> dict[str, Any]:
    cleaned = content.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    try:
        value = json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start < 0 or end <= start:
            raise
        value = repair_json(cleaned[start : end + 1], return_objects=True)
    if not isinstance(value, dict):
        raise ValueError("Agent final response must be one JSON object")
    return value


def _model_proxy_url(config: dict[str, Any]) -> str | None:
    if not bool(config.get("use_proxy", True)):
        return None
    env_name = str(config.get("proxy_url_env") or "HTTPS_PROXY")
    return str(
        os.environ.get(env_name)
        or os.environ.get(env_name.lower())
        or config.get("proxy_url")
        or DEFAULT_REMOTE_API_PROXY
    )


def _tail(path: Path, characters: int) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")[-characters:]


def _redact_command(command: list[str]) -> list[str]:
    # Commands contain paths, model names, and prompts but never credentials.
    # Replace the full prompt to keep run records compact and prevent evidence
    # or hidden-reference text from leaking into public audit summaries.
    if not command:
        return []
    output = list(command)
    if output:
        output[-1] = "<PROMPT>"
    return output
