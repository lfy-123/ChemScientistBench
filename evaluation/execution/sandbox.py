"""Connect the existing controller to a scoped MCP and an OCI agent process."""
import os
from pathlib import Path
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import time
from urllib.request import Request, urlopen
from urllib.error import URLError

from chemistry_toolbox.src.sandbox import SOFTWARE_ROOT, Sandbox, agent_environment, child_environment, software_mounts
from ..settings import PROJECT_ROOT
from .recovery import runner_store


def prepare(runner):
    if runner.agent.get('kind') == 'mock':
        return
    runner._sandbox_services = []
    runner._mcp_connections = {}
    runner._mcp_token = secrets.token_urlsafe(32)
    directory = runner_store(runner).directory / 'sandbox'
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    runner._sandbox_relays = []
    for index, spec in enumerate(runner._mcp_server_specs()):
        spec = {**spec, 'environment': {**child_environment(spec['environment']), 'RCB_SANDBOX_CONTROL_ROOT': str(directory.parent),
                                      'RCB_AGENT_ALLOW_INTERNET': '1' if runner.agent_allow_internet else '0'}}
        if runner.agent.get('kind') == 'external':
            from chemistry_toolbox.src.sandbox_stdio import serve
            relay, children = serve(spec, runner._mcp_token, runner.workspace, directory / (spec['name'] + '.log'))
            runner._sandbox_relays.append((relay, children))
            runner._mcp_connections[spec['name']] = {'endpoint': f'127.0.0.1:{relay.server_address[1]}'}
            continue
        with socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            port = listener.getsockname()[1]
            endpoint = f'http://127.0.0.1:{port}'
            log = (directory / (spec['name'] + '.log')).open('ab')
            process = subprocess.Popen([*spec['command'], '--transport', 'streamable_http', '--listen-fd', str(listener.fileno())],
                env={**spec['environment'], 'RCB_MCP_AUTH_TOKEN': runner._mcp_token},
                cwd=runner.workspace, stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                pass_fds=(listener.fileno(),), start_new_session=True)
            log.close()
        runner._sandbox_services.append(process)
        headers = {'Authorization': 'Bearer ' + runner._mcp_token}
        deadline = time.monotonic() + 180
        while True:
            if runner._stop_requested:
                raise RuntimeError('Agent startup cancelled')
            if process.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError(f'MCP {spec["name"]} did not become ready; see {directory / (spec["name"] + ".log")}')
            try:
                with urlopen(Request(endpoint + '/health', headers=headers), timeout=1) as response:
                    if response.status == 200:
                        break
            except (URLError, TimeoutError, ConnectionError):
                time.sleep(.2)
        runner._mcp_connections[spec['name']] = {'url': endpoint + '/mcp', 'headers': headers}
    from .network import prepare as prepare_network
    prepare_network(runner)
    if runner.agent['kind'] == 'claude':
        runner._write_claude_mcp_config()
    elif runner.agent['kind'] == 'opencode':
        runner._write_opencode_config()


def launch(runner, argv, env, **kwargs):
    if runner.agent.get('kind') == 'mock':
        return subprocess.Popen(argv, cwd=runner.workspace, env=env, **kwargs)
    mounts = software_mounts()
    for name in ('outputs', 'code', 'report', 'research'):
        (runner.workspace / name).mkdir(exist_ok=True)
    (runner.workspace / 'outputs/execution_jobs').mkdir(exist_ok=True)
    private = {'_meta.json', '_score.json', 'results.json', '_agent_output.jsonl', '_tool_trace.jsonl', '_tool_call_events.jsonl', '_live_progress.log'}
    for path in runner.workspace.iterdir():
        if path.name not in private and not path.name.startswith(('_score', '_scoring')) and not path.is_symlink():
            mounts.append((path, path.name in {'outputs', 'code', 'report', 'research'}))
    mounts.append((runner.workspace / 'outputs/execution_jobs', False))
    for key in ('CODEX_HOME', 'CLAUDE_CONFIG_DIR'):
        if env.get(key):
            mounts.append((Path(env[key]), True))
    if env.get('OPENCODE_DB'):
        mounts.append((Path(env['OPENCODE_DB']).parent, True))
    executable = Path(shutil.which(argv[0]) or argv[0]).resolve()
    # npm launchers need the .bin symlink, package files and platform binary.
    harness_root = PROJECT_ROOT / '.cache/harness'
    if executable.is_relative_to(harness_root):
        mounts.append((harness_root / executable.relative_to(harness_root).parts[0], False))
    else:
        mounts.append((executable, False))
    if runner.agent.get('kind') == 'antigravity':
        from .antigravity_adapter import session_home
        home = session_home(runner)
        mounts.append((home, True))
        mounts.append((Path(__file__).with_name('antigravity_tools.py'), False))
        for name in ('mcp_config.json', 'hooks.json'):
            mounts.append((home / '.gemini/config' / name, False))
        argv = ['/bin/sh', '-c', 'set -e; ln -s "$1/.gemini" /tmp/.gemini; shift; exec "$@"',
                'rcb-antigravity', str(home), *argv]
    if runner.agent.get('kind') == 'external':
        guest = Path(__file__).parent.parent / 'agent_plugins/guest.py'
        mounts.append((guest, False))
        if root := runner.agent.get('root'):
            mounts.append((Path(root), False))
        python_prefix = Path(runner.agent['command'][0]).parent.parent
        if (python_prefix / 'pyvenv.cfg').is_file():
            mounts.append((python_prefix, False))
        else:
            mounts.append((Path(runner.agent['command'][0]), False))
        argv = [sys.executable, '-S', str(guest), *argv]
        mounts.extend((Path(arg), False) for arg in runner.agent['command'][1:] if Path(arg).is_absolute() and Path(arg).is_file())
        mounts.append((Path(env['HOME']), True))
        mounts.append((Path(__file__).with_name('resume_policy.py'), False))
    if runner.agent.get('kind') == 'codex':
        runner.final_message_path.touch()
        mounts.append((runner.final_message_path, True))
    guest_env = dict(env) if runner.agent.get('kind') == 'external' else agent_environment(env, runner.agent.get('kind'))
    guest_env.update(getattr(runner, '_network_env', {}))
    guest_env['RCB_MCP_AUTH_TOKEN'] = runner._mcp_token
    guest_env['RESEARCHCHEMBENCH_MODEL_CACHE'] = '/tmp/model-cache'
    for index, connection in enumerate(runner._mcp_connections.values()):
        if 'endpoint' in connection:
            guest_env[f'RCB_MCP_ENDPOINT_{index}'] = connection['endpoint']
    sandbox = Sandbox(runner_store(runner).directory / 'sandbox', argv, cwd=runner.workspace,
                      env=guest_env, mounts=mounts,
                      cpu_ids=sorted(os.sched_getaffinity(0))[:runner.available_cpu_cores],
                      internet=runner.agent_allow_internet, gateway=runner._network_gateway)
    runner._agent_sandbox = sandbox
    runner_store(runner).put_record('agent', 'sandbox', {'directory': str(sandbox.directory), 'runtime_id': sandbox.identity})
    runner._write_meta('running', {'agent_isolation': {'runtime': 'gvisor', 'version': 'release-20261102.0',
                                                      'platform': 'systrap', 'runtime_id': sandbox.identity}})
    # The host launcher needs the configured runsc path even for a restricted external agent.
    launcher_env = {**env, 'RESEARCHCHEMBENCH_SOFTWARE_ROOT': str(SOFTWARE_ROOT)}
    return subprocess.Popen(sandbox.command(), cwd=runner.workspace, env=launcher_env, **kwargs)


def close(runner):
    cleanup_error = None
    sandbox = getattr(runner, '_agent_sandbox', None)
    if sandbox:
        try:
            result = sandbox.control('delete', '--force')
            if result.returncode:
                cleanup_error = {'source': 'sandbox_delete', 'message': result.stderr}
            else:
                runner._agent_sandbox = None
        except (subprocess.TimeoutExpired, OSError) as exc:
            cleanup_error = {'source': 'sandbox_delete', 'message': str(exc)}
    for process in getattr(runner, '_sandbox_services', []):
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                try: process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    cleanup_error = {'source': 'mcp_shutdown', 'message': 'MCP process did not exit after SIGKILL'}
    runner._sandbox_services = []
    for relay, children in getattr(runner, '_sandbox_relays', []):
        relay.shutdown(); relay.server_close()
        for child in children:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGTERM)
                try: child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid, signal.SIGKILL)
                    try: child.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        cleanup_error = {'source': 'relay_shutdown', 'message': 'Relay process did not exit after SIGKILL'}
    runner._sandbox_relays = []
    gateway = getattr(runner, '_network_gateway', None)
    if gateway:
        gateway.close(); runner._network_gateway = None
    return cleanup_error
