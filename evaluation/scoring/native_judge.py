"""One persistent Codex session reads complete evidence and returns a judgment."""
import json
import os
from pathlib import Path
import re
import signal
import selectors
import subprocess
import sys
import time

from chemistry_toolbox.src.recovery_io import atomic_json
from chemistry_toolbox.src.network_gateway import Gateway
from chemistry_toolbox.mcp.execution_store import ExecutionStore
from evaluation.execution.provider_errors import normalize_error
from evaluation.execution.resume_policy import track_outage, outage_expired, validate_policy
from evaluation.settings import PROJECT_ROOT
from . import sandbox

CODEX_VERSION = "0.165.0"
CODEX = PROJECT_ROOT / f".cache/harness/codex-{CODEX_VERSION}/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex"
RECONNECT_TIMEOUT_SECONDS = 600
SILENCE_TIMEOUT_SECONDS = 1800


class JudgePaused(RuntimeError):
    """A saved Judge session can retry transient failures within its original budget."""

    def __init__(self, message, provider_error=None):
        super().__init__(message)
        self.provider_error = provider_error or normalize_error(TimeoutError(message), source='judge')


def _events(process, gateway=None, store=None, stop_event=None):
    """Bound failed reconnects and silent hangs without timing out active grading."""
    last_output, failed_since, pending = time.monotonic(), None, b''
    last_failure, last_gateway_event = None, None
    outage = store.get_record('resume', 'state', {}) if store else {}
    policy = store.get_record('resume', 'policy') if store else None
    if policy:
        policy = {**policy, 'limits': validate_policy(policy.get('limits'))}
    with selectors.DefaultSelector() as selector:
        selector.register(process.stdout, selectors.EVENT_READ)
        while selector.get_map() or process.poll() is None:
            if stop_event is not None and stop_event.is_set():
                raise JudgePaused('Judge interrupted by operator', {'retryable': False, 'category': 'cancelled', 'source': 'judge', 'message': 'Judge interrupted by operator'})
            now = time.monotonic()
            event = getattr(gateway, 'model_event', None)
            if event and event != last_gateway_event:
                last_gateway_event = event
                if event.get('error'):
                    last_failure = normalize_error(event['error'], source='judge')
                    if store: outage = track_outage(store, last_failure, started_at=event['started_at'], recovered_at=event.get('recovered_at'))
                    if failed_since is None or time.time() - (now - failed_since) < event.get('recovered_at', 0):
                        failed_since = now - max(0, time.time() - event['started_at'])
                elif event.get('recovered'):
                    failed_since = None
                    last_failure = None
                    if store: outage = track_outage(store, recovered=True)
            if policy and outage_expired(outage, policy):
                raise JudgePaused('Judge continuous provider outage limit reached', outage['outage_error'])
            if last_failure and last_failure['category'] in {'quota', 'authentication', 'permission', 'configuration', 'context_length', 'output_limit'}:
                raise JudgePaused(last_failure['message'], last_failure)
            if failed_since is not None and now - failed_since >= RECONNECT_TIMEOUT_SECONDS:
                failure = last_failure or normalize_error(TimeoutError('Judge connection timeout'), source='judge')
                raise JudgePaused('Judge paused after continuous connection/turn failures; resume this scoring session',
                                  {**failure, 'outage_started_at': time.time() - (now - failed_since)})
            if now - last_output >= SILENCE_TIMEOUT_SECONDS:
                failure = normalize_error(TimeoutError('Judge output timeout'), source='judge')
                raise JudgePaused('Judge paused after prolonged silence; resume this scoring session',
                                  {**failure, 'outage_started_at': time.time() - (now - last_output)})
            for key, _ in selector.select(.1):
                chunk = os.read(key.fd, 65536)
                if not chunk:
                    selector.unregister(key.fd)
                    continue
                pending += chunk
                while b'\n' in pending:
                    line, pending = pending.split(b'\n', 1)
                    event = json.loads(line)
                    last_output = time.monotonic()
                    if event.get('type') in {'error', 'turn.failed'}:
                        last_failure = normalize_error(event, source='judge')
                        if store: outage = track_outage(store, last_failure)
                        failed_since = failed_since or last_output
                    elif event.get('type') in {'item.started', 'item.updated', 'item.completed', 'turn.completed'}:
                        failed_since = None
                        last_failure = None
                        if store: outage = track_outage(store, recovered=True)
                    yield event
        if pending.strip():
            yield json.loads(pending)


def run_agent(directory, config, prompt, *, stop_event=None):
    from .admission import judge_slot
    with judge_slot(stop_event):
        return _run_agent(directory, config, prompt, stop_event=stop_event)


def _run_agent(directory, config, prompt, *, stop_event=None):
    directory = Path(directory).resolve()
    key_env = config.get("api_key_env", "JUDGE_API_KEY")
    if not os.getenv(key_env, "").strip():
        raise ValueError(f"{key_env} is missing or empty; load the configured Judge credentials before grading")
    executable = Path(os.environ.get("RCB_JUDGE_CODEX_EXECUTABLE", str(CODEX))).resolve()
    version = subprocess.check_output([str(executable), "--version"], text=True).strip()
    if version != f"codex-cli {CODEX_VERSION}":
        raise ValueError(f"Judge requires Codex {CODEX_VERSION}; got {version}")
    evidence = directory / "evidence"
    for name in ("session", "output", "scratch"):
        (directory / name).mkdir(exist_ok=True)
    state_path = directory / "native_session.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {"turns": 0, "usage": {}}
    state["completed"] = False
    atomic_json(state_path, state)
    output = directory / "output/judgment.json"
    output.unlink(missing_ok=True)
    gateway = Gateway(internet=True)
    model_url = gateway.model(config['judge_base'], event_log=directory / 'model_requests.jsonl')
    settings = {
        "model": config["judge_model"], "model_reasoning_effort": config["reasoning_effort"],
        "model_context_window": config["context_window_tokens"], "model_auto_compact_token_limit": config["auto_compact_token_limit"],
        "model_provider": "judge", "model_providers.judge.name": "ChemScientistBench Judge",
        "model_providers.judge.base_url": model_url, "model_providers.judge.env_key": "RCB_JUDGE_API_KEY",
        "model_providers.judge.wire_api": "responses", "approval_policy": "never", "sandbox_mode": "danger-full-access",
        "model_providers.judge.stream_idle_timeout_ms": 900000,
        "web_search": "disabled",
        "shell_environment_policy.inherit": "none", "shell_environment_policy.set.PATH": f"{sys.prefix}/bin:/usr/local/bin:/usr/bin:/bin",
        "shell_environment_policy.set.LD_LIBRARY_PATH": f"{sys.prefix}/lib",
    }
    argv = [str(executable), "exec"]
    if state.get("session_id"):
        argv += ["resume", state["session_id"]]
    argv += ["--ignore-user-config", "--skip-git-repo-check", "--json",
             "--output-schema", str(evidence / "judge_schema.json"), "--output-last-message", str(output)]
    for key, value in settings.items():
        argv += ["-c", key + "=" + json.dumps(value)]
    argv.append(prompt)
    # The outer Landlock policy also covers native tools; no namespace creation is needed.
    readable = [evidence, executable.parent.parent, Path(sys.prefix), Path(sys.base_prefix)]
    readable += [p.resolve() for p in evidence.iterdir() if p.is_symlink()]
    readable += [Path(p) for p in ("/usr", "/bin", "/lib", "/lib64", "/etc/ssl", "/etc/ld.so.cache",
        "/etc/resolv.conf", "/etc/hosts", "/etc/nsswitch.conf", "/etc/services", "/etc/protocols",
        "/etc/passwd", "/etc/group", "/etc/localtime",
        "/proc/cpuinfo", "/proc/meminfo", "/sys/devices/system/cpu", "/dev/urandom", "/dev/random") if Path(p).exists()]
    policy = {"readable": list(dict.fromkeys(str(p.resolve()) for p in readable)),
              "writable": [str(directory / n) for n in ("session", "output", "scratch")] + ["/dev/null"]}
    atomic_json(directory / "sandbox.json", policy)
    env = {"HOME": str(directory / "session"), "CODEX_HOME": str(directory / "session"), "SHELL": "/bin/bash",
           "PATH": settings["shell_environment_policy.set.PATH"], "LD_LIBRARY_PATH": f"{sys.prefix}/lib",
           "RCB_JUDGE_API_KEY": os.environ[key_env], "GIT_CEILING_DIRECTORIES": str(evidence),
           "TMPDIR": str(directory / "scratch"), "PYTHONDONTWRITEBYTECODE": "1"}
    env.update({k: v for k, v in os.environ.items() if k.lower() in {"http_proxy", "https_proxy", "all_proxy", "no_proxy"}})
    bypass = ','.join(filter(None, [env.get('no_proxy') or env.get('NO_PROXY'), 'localhost', '127.0.0.1']))
    env.update(NO_PROXY=bypass, no_proxy=bypass)
    command = [sys.executable, str(Path(sandbox.__file__).resolve()), str(directory / "sandbox.json"), *argv]
    store = ExecutionStore.open_existing(Path(config['workspace']))
    if store:
        store.read_only = False  # Persist recovery state in the existing ledger.
    with (directory / "events.jsonl").open("a") as events, (directory / "stderr.log").open("a") as errors:
        process = subprocess.Popen(command, cwd=evidence, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=errors,
                                   start_new_session=True)
        completed = False
        try:
            for event in _events(process, gateway, store, stop_event):
                events.write(json.dumps(event) + '\n'); events.flush()
                if event.get("type") == "thread.started":
                    state["session_id"] = event["thread_id"]
                elif event.get("type") == "turn.completed":
                    completed = True
                    state["completed"] = True
                    state.pop("error", None)
                    state["turns"] += 1
                    # Codex reports cumulative session usage, including earlier resumed turns.
                    state["usage"] = event.get("usage", {})
                elif event.get("type") in {"turn.failed", "error"}:
                    state["error"] = event.get("error") or event.get("message")
                atomic_json(state_path, state)
            code = process.wait()
        except RuntimeError as exc:
            state['error'] = str(exc)
            atomic_json(state_path, state)
            raise
        finally:
            if not completed or process.poll() is None:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    pass
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
            gateway.close()
    if code or not completed or not output.is_file():
        raise RuntimeError(f"Judge CLI did not complete (exit={code}): {state.get('error', 'see stderr.log')}")
    return parse_judgment(output.read_text(), json.loads((evidence / "judge_schema.json").read_text()))


def parse_judgment(text, schema):
    """Accept a single intact JSON payload; never infer a missing score or decision."""
    text = text.strip()
    start = re.search(r"[\[{]", text)
    if start and start.start() and "\n" in text[:start.start()] and "```" not in text:
        text = text[start.start():]
    if text.startswith(("```json\n", "```\n")) and text.endswith("```"):
        text = text.split("\n", 1)[1][:-3]
    value = json.loads(text)
    if isinstance(value, dict) and value.get("technical_error"):
        raise RuntimeError(value["technical_error"])
    if isinstance(value, dict) and "judgment" in value:
        return value["judgment"]
    expected = schema["properties"]["judgment"]["properties"]
    if isinstance(value, dict) and value.keys() == expected.keys():
        return value
    raise ValueError("Missing or unexpected judgment fields")
