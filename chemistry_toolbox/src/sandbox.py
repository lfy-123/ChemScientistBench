"""The OCI boundary for evaluated agents and scientific programs (Linux/runsc)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import time
import uuid

PROJECT = Path(__file__).resolve().parents[2]
# This file is also run as a standalone launcher outside the package.
SOFTWARE_ROOT = (PROJECT / Path(os.environ.get('CSB_SOFTWARE_ROOT') or '.cache/software').expanduser()).resolve()
RUNSC = SOFTWARE_ROOT / 'shared/gvisor/release-20261102.0/runsc'
STATE = Path('/tmp') / f'csb-runsc-{os.getuid()}'
BASE_ENV = ('PATH', 'LANG', 'LC_ALL', 'LC_CTYPE', 'TZ', 'SSL_CERT_FILE', 'SSL_CERT_DIR',
            'HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'NO_PROXY',
            'http_proxy', 'https_proxy', 'all_proxy', 'no_proxy')
JOB_SETTINGS = {
    'CSB_ROOT', 'CSB_ENV_ROOT', 'CSB_FRAMEWORK_ENV', 'CSB_SOFTWARE_ROOT', 'CSB_MODEL_CACHE',
    'CSB_RUNTIME_CACHE', 'CSB_WORKSPACE', 'CSB_RUN_ID', 'CSB_EXECUTION_MODE', 'CSB_RECOVERY_ENABLED',
    'CSB_AVAILABLE_CPU_CORES', 'CSB_AVAILABLE_GPU_COUNT', 'CSB_AVAILABLE_MEMORY_MB',
    'CSB_GLOBAL_RESOURCE_ALLOCATION_ROOT', 'CSB_COMPUTE_ACTION_TIMEOUT_SECONDS',
    'CSB_FAST_ACTION_TIMEOUT_SECONDS', 'CSB_UNBOUNDED_NATIVE_SOFTWARE_IDS', 'CSB_JOB_WAIT_MODE',
    'CSB_JOB_EVENT_SETTLE_SECONDS', 'CSB_JOB_EVENT_MAX_BATCH_SECONDS', 'CSB_JOB_FAILURE_TAIL_CHARS',
    'CSB_JOB_INTERNAL_POLL_INTERVAL_SECONDS', 'CSB_JOB_REVIEW_SECONDS', 'CSB_JOB_WAIT_HEARTBEAT_SECONDS',
    'CSB_PUBCHEM_PROXY_URL', 'CSB_PUBCHEM_PROXY_MODE', 'CSB_PUBCHEM_NO_PROXY', 'CSB_PUBCHEM_RATE_STATE',
}


def child_environment(overrides):
    """Omitted frozen settings mean toolbox defaults, not shell overrides."""
    env = os.environ.copy()
    for key in ("JOB_WAIT_MODE", "RECOVERY_ENABLED"):
        env.pop("CSB_" + key, None)
    env.pop("JUDGE_API_KEY", None)
    env.update(overrides)
    return env


def agent_environment(env, kind):
    prefixes = {'claude': ('ANTHROPIC_', 'CLAUDE_', 'DISABLE_AUTOUPDATER', 'ENABLE_TOOL_SEARCH', 'MCP_TOOL_TIMEOUT'),
                'codex': ('CSB_CODEX_', 'CODEX_'),
                'antigravity': ('GEMINI_API_KEY', 'GOOGLE_GEMINI_BASE_URL', 'CSB_ANTIGRAVITY_HOME', 'AGY_CLI_AUTO_COMPACT_OVERRIDE'),
                'opencode': ('OPENCODE_', 'OPENAI_')}.get(kind, ())
    return {k: v for k, v in env.items() if k in BASE_ENV or k in {'CSB_AGENT_RUN_TOKEN', 'PYTHONUNBUFFERED'}
            or k.startswith(prefixes)}


def software_mounts():
    """Public runtime code and installed software; never the repository root."""
    from chemistry_toolbox.src.runtime import resolve_configured_path, runtime_names, runtime_spec

    paths = [PROJECT / 'chemistry_toolbox' / name for name in
             ('__init__.py', 'src', 'mcp', 'config', 'native_software_docs', 'scripts', 'environment')]
    # A shared cache can contain installations and manuals outside this release.
    paths.append(SOFTWARE_ROOT / 'shared')
    offline_docs = SOFTWARE_ROOT / 'documentation/offline'
    if offline_docs.is_dir():
        manifest = PROJECT / 'chemistry_toolbox/config/public_toolbox_manifest_v2.json'
        paths.extend(offline_docs / name for name in json.loads(manifest.read_text())['software_catalog_ids'])
    env_root = resolve_configured_path('.envs')
    environments = list(env_root.iterdir()) if env_root.is_dir() else []
    paths += environments
    for environment in environments:
        python = environment / 'bin/python'
        if python.is_symlink():
            target = Path(os.readlink(python))
            if target.is_absolute():
                paths += [target.parent.parent, python.resolve().parent.parent]
    node = shutil.which('node')
    if node:
        paths.append(Path(node).resolve().parent.parent)
    for name in runtime_names():
        specification = runtime_spec(name)
        paths += [resolve_configured_path(p) for p in specification.get('cache_paths', [])]
        paths += [resolve_configured_path(p) for p in specification.get('command_variables', {}).values() if '/' in p]
    # Frozen source releases share installations through symlinks. Executables
    # and virtualenv shebangs can refer to either spelling of those paths.
    return [(p, False) for p in dict.fromkeys([*paths, *(p.resolve() for p in paths)]) if p.exists()]


def calculation(argv, *, runtime, cwd=None, env=None, cpu_ids=(), writable=(), backend_id=None, network=False):
    from chemistry_toolbox.src.runtime import WORKER_ENV, runtime_environment
    from chemistry_toolbox.src.recovery_io import control_directory
    env = env or os.environ
    runtime_values = runtime_environment(runtime)
    from chemistry_toolbox.src.catalog import backend_specs
    backend_keys = set(backend_specs()[backend_id].environment_variables) if backend_id else set()
    keys = set(runtime_values) | set(BASE_ENV) | backend_keys | JOB_SETTINGS | WORKER_ENV | {
            'HOME', 'TMPDIR', 'LM_LICENSE_FILE', 'MLM_LICENSE_FILE',
            'GAUSS_SCRDIR', 'MOLCAS_WORKDIR', 'PYTHONNOUSERSITE', 'MPLCONFIGDIR'}
    guest_env = {k: v for k, v in env.items() if k in keys or k.startswith(('OMP_', 'MKL_',
            'OPENBLAS_', 'NUMEXPR_', 'VECLIB_', 'OMPI_', 'PRTE_', 'CUDA_VISIBLE_', 'ROCR_VISIBLE_'))}
    guest_env.update({k: v for k, v in runtime_values.items() if k not in guest_env})
    guest_env.update(HOME='/tmp', TMPDIR='/tmp', XDG_CACHE_HOME='/tmp/cache',
                     CSB_RUNTIME_CACHE='/tmp/cache', PYTHONDONTWRITEBYTECODE='1')
    for key in ('HOME', 'TMPDIR'):
        if env.get(key) and any(Path(env[key]).is_relative_to(Path(root)) for root in writable):
            guest_env[key] = env[key]
    # The guest must not initialize controllers or inherit an MCP capability.
    for key in list(guest_env):
        if key not in backend_keys and any(word in key for word in ('JUDGE', 'API_KEY', 'AUTH_TOKEN', 'RECOVERY_ENABLED')):
            guest_env.pop(key)
    mounts = software_mounts()
    if runtime == 'services':
        rate = Path(env.get('CSB_PUBCHEM_RATE_STATE', SOFTWARE_ROOT / 'state/pubchem/request_rate.state'))
        rate.parent.mkdir(parents=True, exist_ok=True)
        rate.touch(exist_ok=True)
        guest_env['CSB_PUBCHEM_RATE_STATE'] = str(rate)
        mounts.append((rate, True))
    if cwd:
        cwd = Path(cwd).resolve()
        mounts.append((cwd, False))
        for path in writable:
            path = Path(path); path.mkdir(parents=True, exist_ok=True)
            mounts.append((path, True))
    scratch = None
    if runtime == 'gaussian':
        roots = [Path(path).resolve() for path in writable]
        requested = Path(guest_env['GAUSS_SCRDIR']).resolve()
        if any(requested.is_relative_to(root) for root in roots):
            scratch = requested
        elif backend_id == 'gaussian' and roots:
            # Typed Actions have no output directory yet. Allocate only inside
            # their existing writable outputs, never the shared runtime default.
            scratch = roots[0] / '.gaussian_scratch' / uuid.uuid4().hex
        else:
            raise ValueError('Gaussian scratch must belong to an explicitly writable job directory')
        scratch.mkdir(parents=True, exist_ok=True)
        guest_env['GAUSS_SCRDIR'] = '/scratch'
    model_cache = Path(guest_env.get('CSB_MODEL_CACHE') or PROJECT / '.cache/models')
    if model_cache.is_dir():
        mounts.append((model_cache, False))
    workspace = env.get('CSB_WORKSPACE') or env.get('CSB_MCP_WORKSPACE')
    control = control_directory(Path(workspace), env.get('CSB_RUN_ID', 'sandbox')) if workspace else STATE / 'probes'
    control = Path(env.get('CSB_SANDBOX_CONTROL_ROOT', control))
    owner = env.get('CSB_JOB_LAUNCH_TOKEN', 'probes')
    internet = env.get('CSB_AGENT_ALLOW_INTERNET', '0') == '1'
    gateway = None
    if network and not internet:
        from .network_gateway import Gateway, DATA_HOSTS
        if backend_id not in DATA_HOSTS:
            raise ValueError(f'No approved network service for backend {backend_id}')
        gateway = Gateway()
        proxy = gateway.data_proxy(DATA_HOSTS[backend_id])
        guest_env.update(HTTP_PROXY=proxy, HTTPS_PROXY=proxy, http_proxy=proxy, https_proxy=proxy,
                         NO_PROXY='localhost,127.0.0.1', no_proxy='localhost,127.0.0.1')
    return Sandbox(control / 'sandboxes' / owner, argv, cwd=cwd or '/tmp', env=guest_env,
                   mounts=mounts, cpu_ids=cpu_ids, scratch=scratch,
                   compute=(not internet or (not network and runtime not in {'core', 'services'})),
                   internet=internet, gateway=gateway)


def stop_owned(directory, token):
    if not token:
        return
    for path in (Path(directory) / 'sandboxes' / token).glob('sandbox-*/launch.json'):
        record = json.loads(path.read_text())
        if record['host'] == socket.gethostname():
            sandbox = Sandbox.load(path.parent)
            sandbox.stop(force=True)
            sandbox.control('delete', '--force')


class Sandbox:
    def __init__(self, directory, argv, *, cwd, env, mounts=(), cpu_ids=(), compute=False, internet=False, gateway=None, scratch=None):
        if not RUNSC.is_file():
            raise RuntimeError('runsc is not installed; run scripts/_support/install_runsc.sh')
        self.directory = Path(directory) / ('sandbox-' + uuid.uuid4().hex)
        self.directory.mkdir(parents=True, mode=0o700)
        (self.directory / 'rootfs').mkdir()
        self.identity = self.directory.name
        self.compute = compute
        self.gateway = gateway
        if gateway:
            argv, channels = gateway.wrap(argv)
            mounts = [*mounts, *channels]
        bindings = []
        system = ['/usr', '/bin', '/lib', '/lib64', '/etc/ld.so.cache', '/etc/alternatives',
                  '/etc/ssl/certs', '/etc/resolv.conf', '/etc/hosts', '/etc/nsswitch.conf']
        for path, writable in [*((Path(p), False) for p in system), *mounts]:
            path = Path(path).absolute()
            if not path.exists():
                raise FileNotFoundError(path)
            bindings.append({'destination': str(path), 'type': 'bind', 'source': str(path.resolve()),
                             'options': ['rbind', 'rw' if writable else 'ro', 'nosuid', 'nodev']})
        if scratch is not None:
            source = Path(scratch).resolve()
            if not any(source.is_relative_to(Path(path).resolve()) for path, writable in mounts if writable):
                raise ValueError('Scratch alias cannot grant access outside writable job mounts')
            bindings.append({'destination': '/scratch', 'type': 'bind', 'source': str(source),
                             'options': ['rbind', 'rw', 'nosuid', 'nodev']})
        bindings += [{'destination': p, 'type': t, 'source': t, 'options': ['nosuid', 'nodev']}
                     for p, t in [('/proc', 'proc'), ('/sys', 'sysfs'), ('/dev', 'tmpfs'), ('/tmp', 'tmpfs')]]
        # Map application paths after /tmp so temporary workspaces are not hidden.
        bindings.sort(key=lambda m: (len(Path(m['destination']).parts), m['destination']))
        bindings = list({m['destination']: m for m in bindings}.values())
        guest_env = {'PATH': '/usr/sbin:/usr/bin:/bin', 'HOME': '/tmp', 'LANG': 'C.UTF-8',
                     'PYTHONDONTWRITEBYTECODE': '1', **env, 'CSB_INSIDE_SANDBOX': '1'}
        # runsc exposes the allocated host CPUs as guest CPUs 0..N-1.
        guest_cpus = ','.join(map(str, range(len(cpu_ids or os.sched_getaffinity(0)))))
        for key in ('CSB_WORKER_CPU_IDS', 'OMPI_MCA_hwloc_base_cpu_list', 'PRTE_MCA_hwloc_default_cpu_list'):
            if key in guest_env:
                guest_env[key] = guest_cpus
        spec = {'ociVersion': '1.2.0', 'root': {'path': 'rootfs', 'readonly': True},
                'hostname': 'csb-sandbox', 'process': {'terminal': False, 'user': {'uid': 0, 'gid': 0},
                'args': list(map(str, argv)), 'env': [f'{k}={v}' for k, v in guest_env.items()],
                'cwd': str(cwd), 'noNewPrivileges': True,
                'capabilities': {k: [] for k in ('bounding', 'effective', 'permitted', 'inheritable', 'ambient')}},
                'mounts': bindings, 'linux': {'namespaces': [{'type': 'user'}],
                'uidMappings': [{'containerID': 0, 'hostID': 0, 'size': 1}],
                'gidMappings': [{'containerID': 0, 'hostID': 0, 'size': 1}]}}
        if compute or not internet:
            spec['linux']['namespaces'].append({'type': 'network', 'path': '/proc/self/ns/net'})
        self._write('config.json', spec)
        self._write('launch.json', {'id': self.identity, 'state_root': str(STATE), 'compute': compute,
                                  'internet': internet, 'gateway': gateway is not None,
                                  'cpu_ids': list(cpu_ids) or sorted(os.sched_getaffinity(0)),
                                  'owner_token': os.environ.get('CSB_JOB_LAUNCH_TOKEN', ''), 'host': socket.gethostname()})

    def _write(self, name, value):
        path = self.directory / name
        temporary = path.with_name(name + '.' + uuid.uuid4().hex + '.tmp')
        temporary.write_text(json.dumps(value) + '\n')
        temporary.chmod(0o600)
        os.replace(temporary, path)

    @classmethod
    def load(cls, directory):
        value = cls.__new__(cls)
        value.directory = Path(directory)
        record = json.loads((value.directory / 'launch.json').read_text())
        value.identity, value.compute = record['id'], record['compute']
        return value

    def command(self):
        return [sys.executable, str(Path(__file__).resolve()), str(self.directory)]

    def control(self, command, *options):
        record = json.loads((self.directory / 'launch.json').read_text())
        args = [command, *options, self.identity] if command != 'kill' else [command, '--all', self.identity, *options]
        result = subprocess.run(['unshare', '--user', '--map-root-user', '--mount', '--fork', '--kill-child=KILL', str(RUNSC),
                               '--root=' + record['state_root'], *args],
                              capture_output=True, text=True, timeout=15)
        if command == 'delete' and getattr(self, 'gateway', None):
            self.gateway.close(); self.gateway = None
        return result

    def stop(self, force=False):
        self._write('cancel.json', {'force': force})
        return self.control('kill', 'KILL' if force else 'TERM')

    def memory_usage(self):
        try:
            result = self.control('events', '--stats')
            return json.loads(result.stdout)['data']['memory']['usage']['usage'] if result.returncode == 0 else None
        except (subprocess.TimeoutExpired, OSError, ValueError, KeyError) as exc:
            try:
                self._write('telemetry_error.json', {'error': str(exc), 'at': time.time()})
            except OSError:
                pass
            return None  # Missing telemetry does not establish a computation failure.

    def run(self, **kwargs):
        """subprocess.run with cancellation of all guest descendants on timeout."""
        data, timeout = kwargs.pop('input', None), kwargs.pop('timeout', None)
        if data is not None:
            kwargs['stdin'] = subprocess.PIPE
        kwargs.setdefault('stdin', subprocess.DEVNULL)
        if kwargs.pop('capture_output', False):
            kwargs.update(stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check = kwargs.pop('check', False)
        child = subprocess.Popen(self.command(), **kwargs)
        try:
            out, err = child.communicate(data, timeout=timeout)
            result = subprocess.CompletedProcess(self.command(), child.returncode, out, err)
            if check:
                result.check_returncode()
            return result
        except BaseException:
            self.stop(force=True)
            child.wait(timeout=20)
            raise
        finally:
            self.control('delete', '--force')


def main(directory):
    sandbox = Sandbox.load(directory)
    launch = json.loads((sandbox.directory / 'launch.json').read_text())
    STATE.mkdir(mode=0o700, exist_ok=True)
    stopped = False
    def stop(signum, frame):
        nonlocal stopped
        stopped = True
        sandbox.stop()
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    prefix = ['unshare', '--user', '--map-root-user', '--mount', '--fork']
    local_network = sandbox.compute or not launch.get('internet', False)
    network = 'sandbox' if local_network else 'host'
    runtime = [str(RUNSC), '--root=' + launch['state_root'], '--platform=systrap',
               '--network=' + network, '--host-uds=' + ('open' if launch.get('gateway') else 'none'), '--ignore-cgroups=true',
               'run', '--bundle=' + str(sandbox.directory), sandbox.identity]
    if local_network:
        setup = 'set -e\nip link set lo up\nip link add csb0 type dummy\nip addr add 192.0.2.1/24 dev csb0\nip link set csb0 up\nexec "$@"'
        prefix += ['--net', '/bin/sh', '-c', setup, 'csb']
    host_env = {k: os.environ[k] for k in BASE_ENV if k in os.environ}
    host_env.update({k: os.environ[k] for k in ('CSB_JOB_LAUNCH_TOKEN', 'CSB_AGENT_RUN_TOKEN') if k in os.environ})
    host_env['PATH'] = '/usr/sbin:/usr/bin:/bin'
    child = subprocess.Popen(['taskset', '-c', ','.join(map(str, launch['cpu_ids'])), *prefix, *runtime], env=host_env)
    try:
        registered = False
        stopping_at = None
        while child.poll() is None:
            if not registered:
                state = sandbox.control('state')
                if state.returncode == 0:
                    sandbox._write('state.json', json.loads(state.stdout))
                    registered = True
            cancel_path = sandbox.directory / 'cancel.json'
            if stopped or cancel_path.exists():
                stopping_at = stopping_at or time.monotonic()
                force = json.loads(cancel_path.read_text()).get('force') if cancel_path.exists() else False
                sandbox.control('kill', 'KILL' if force or time.monotonic() - stopping_at > 5 else 'TERM')
            time.sleep(.1)
        return child.returncode
    finally:
        sandbox.control('delete', '--force')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
