"""Observe execution liveness; never assess scientific completion."""
import json
from chemistry_toolbox.src.recovery_io import log_dir
import time
from datetime import datetime

from chemistry_toolbox.src.research_time import record as record_time
from chemistry_toolbox.src.execution_states import TERMINAL_STATES, BLOCKED_STATES
from ..provenance.progress_snapshot import JsonlCursor
from ..provenance.agent_events import normalize_agent_event

CHECK_INTERVAL_SECONDS = 5
WAIT_TOOLS = {'wait_execution_jobs', 'wait_execution_events'}
COMPUTE_TOOLS = {'shell', 'Bash', 'bash', 'exec_command', 'run_shell_command', 'shell_command'}


def _object(value):
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return {}
    return value if isinstance(value, dict) else {}


class AgentSupervision:
    def __init__(self, runner, store):
        self.runner, self.store = runner, store
        self.started = self.last_activity = time.time()
        self.next_check = 0
        self.calls, self.finished, self.readers = {}, set(), {}
        self.native_path = None
        self.terminal = False
        self.cpu = None
        self.infrastructure_recovered_at = 0
        self._follow(log_dir(runner.workspace) / '_tool_call_events.jsonl', skip_existing=True)
        self._native_path()
        if self.native_path:
            self._follow(self.native_path, skip_existing=True)

    def _follow(self, path, *, skip_existing=False):
        if path not in self.readers:
            cursor = self.readers[path] = JsonlCursor()
            if skip_existing and path.exists():
                stat = path.stat()
                cursor.identity, cursor.offset = (stat.st_dev, stat.st_ino), stat.st_size
        return self.readers[path]

    def _native_path(self):
        if self.native_path or not self.runner._resume_session_id:
            return
        if self.runner.agent['kind'] == 'codex':
            from .codex_history import session_home
            paths = list((session_home(self.store) / 'sessions').rglob('*' + self.runner._resume_session_id + '.jsonl'))
            if len(paths) == 1:
                self.native_path = paths[0]
        elif self.runner.agent['kind'] == 'claude':
            from .claude_adapter import session_path
            self.native_path = session_path(self.runner)

    def _call(self, key, name, arguments, phase, now):
        self.last_activity = max(self.last_activity, now)
        if phase in {'finished', 'completed', 'cancelled', 'failed'}:
            call = self.calls.pop(key, None)
            if call and call['tool'].split('__')[-1].split('.')[-1] in COMPUTE_TOOLS:
                record_time(self.store, self.runner.attempt_id + ':' + key,
                    {'kind': 'compute', 'start': call['started_at'], 'end': now}, final=True)
            self.finished.add(key)
        elif key not in self.finished:
            old = self.calls.get(key, {})
            arguments = _object(arguments)
            if 'request' in arguments and not isinstance(arguments['request'], dict):
                arguments = {**arguments, 'request': _object(arguments['request'])}
            self.calls[key] = {**old, 'tool': name, 'arguments': arguments or old.get('arguments', {}),
                               'started_at': old.get('started_at', now), 'progress_at': now}

    def observe(self, event, *, now=None, native=False):
        now = time.time() if now is None else now
        if native and event.get('timestamp'):
            now = datetime.fromisoformat(event['timestamp'].replace('Z', '+00:00')).timestamp()
            if now < self.started:
                return
        payload = event.get('payload', {})
        if native and event.get('type') == 'event_msg':
            if payload.get('type') == 'task_complete':
                self.terminal = True
            elif payload.get('type') == 'task_started':
                self.terminal = False
        if native and event.get('type') == 'response_item':
            kind = payload.get('type', '')
            if kind in {'function_call', 'custom_tool_call'}:
                self._call('native:' + payload['call_id'], payload.get('name', ''), payload.get('arguments'), 'started', now)
            elif kind in {'function_call_output', 'custom_tool_call_output'}:
                self._call('native:' + payload['call_id'], '', {}, 'finished', now)
            else:
                self.last_activity = max(self.last_activity, now)
            return
        # Claude's native and stdout records share tool-use IDs.
        if event.get('type') in {'assistant', 'user'}:
            content = (event.get('message') or {}).get('content', [])
            if isinstance(content, list):
                for block in content:
                    if block.get('type') == 'tool_use':
                        self._call('native:' + block['id'], block['name'], block.get('input'), 'started', now)
                    elif block.get('type') == 'tool_result':
                        self._call('native:' + block['tool_use_id'], '', {}, 'finished', now)
                    elif block.get('type') in {'text', 'thinking'}:
                        self.last_activity = max(self.last_activity, now)
            return
        value = normalize_agent_event(event, provider=self.runner.agent['kind'])
        if value['kind'] in {'mcp_tool', 'native_tool'}:
            prefix = 'stdout:' if self.runner.agent['kind'] == 'codex' else 'native:'
            self._call(prefix + str(value['call_id']), value.get('tool', ''), value.get('arguments'), value['phase'], now)
        elif value['kind'] in {'message', 'reasoning'}:
            self.last_activity = max(self.last_activity, now)

    def _read(self, path, *, native=False):
        cursor = self._follow(path)
        for line in cursor.read(path, max_bytes=8 * 1024 * 1024):
            event = json.loads(line)
            if native:
                self.observe(event, native=True)
            else:
                at = datetime.fromisoformat(event['at']).timestamp()
                if at >= self.started:
                    self._call('mcp:' + str(event['sequence']), event['tool'], event.get('arguments'), event['phase'], at)
        if cursor.skipped_records:
            raise ValueError('supervision event exceeds reader limit')
        return path.exists() and cursor.offset < path.stat().st_size

    def _wait_ready(self, call, jobs):
        request = call['arguments'].get('request', call['arguments'])
        ids = request.get('job_ids', request.get('batch_ids', []))
        if not ids or any(key not in jobs for key in ids):
            return True
        if any(jobs[key]['state'] in TERMINAL_STATES | BLOCKED_STATES for key in ids):
            return True
        for batch in request.get('batch_ids', []):
            after = request.get('after_sequences', {}).get(batch, 0)
            if any(e.get('sequence', 0) > after and e.get('type') in {'item_finished', 'result_updated', 'batch_finished'}
                   for e in self.store.get_record('batch_feedback_events', batch, [])):
                return True
        return False

    def check(self, *, now=None):
        now = time.time() if now is None else now
        if now < self.next_check:
            return None
        self.next_check = now + CHECK_INTERVAL_SECONDS
        policy = self.store.get_record('resume', 'policy')['limits']
        idle_limit = policy['max_idle_seconds']
        reason, phase = None, 'agent_running'
        try:
            backlog = self._read(log_dir(self.runner.workspace) / '_tool_call_events.jsonl')
            self._native_path()
            if self.native_path:
                backlog |= self._read(self.native_path, native=True)
            gateway = getattr(self.runner, '_network_gateway', None)
            activity = gateway.activity() if gateway else {'requests': [], 'last_activity_at': 0}
            self.last_activity = max(self.last_activity, activity['last_activity_at'])
            jobs = {j['entity_id']: j for j in self.store.list_jobs()}
            waits_by_request = {}
            # Native history and MCP tracing describe the same call. Prefer
            # server-side collection progress while that call is still live.
            for key, call in sorted(self.calls.items(), key=lambda item: item[0].startswith('mcp:')):
                name = call['tool'].split('__')[-1].split('.')[-1]
                if name in WAIT_TOOLS:
                    request = call['arguments'].get('request', call['arguments'])
                    signature = (name, tuple(sorted(request.get('job_ids', request.get('batch_ids', [])))))
                    waits_by_request[signature] = call
            waits = list(waits_by_request.values())
            for call in waits:
                if self._wait_ready(call, jobs):
                    call.setdefault('ready_since', now)
                    if now - max(call['ready_since'], call['progress_at'], self.infrastructure_recovered_at) > self.runner.job_event_max_batch_seconds + idle_limit:
                        reason = 'wait_result_not_returned'
                else:
                    call.pop('ready_since', None)
            if activity['requests']:
                phase = 'waiting_for_model'
                from chemistry_toolbox.src.network_gateway import MODEL_RESPONSE_TIMEOUT_SECONDS
                if any(now - max(r['last_progress_at'], self.infrastructure_recovered_at) > MODEL_RESPONSE_TIMEOUT_SECONDS + idle_limit for r in activity['requests']):
                    reason = reason or 'model_request_stalled'
            elif waits:
                phase = 'waiting_for_compute'
            elif self.calls:
                phase = 'executing_tool'
                # A long local command/collection may work without printing.
                from chemistry_toolbox.src.process_activity import process_tree_usage
                process = getattr(self.runner, 'process', None)
                usage = process_tree_usage(process.pid) if process else None
                cpu = usage['cpu_seconds'] if usage else None
                if cpu is not None and self.cpu is not None and cpu - self.cpu > 1:
                    self.last_activity = now
                    for key, call in self.calls.items():
                        if call['tool'].split('__')[-1].split('.')[-1] in COMPUTE_TOOLS:
                            record_time(self.store, self.runner.attempt_id + ':' + key,
                                {'kind': 'compute', 'start': call['started_at'], 'end': now}, final=False)
                self.cpu = cpu
                deadlines = [max(idle_limit, (c['arguments'].get('timeout_ms') or c['arguments'].get('timeout') or 0) / 1000)
                             for c in self.calls.values()]
                if now - max(self.last_activity, self.infrastructure_recovered_at) > max(deadlines):
                    reason = 'tool_without_progress'
            elif now - max(self.last_activity, self.infrastructure_recovered_at) > idle_limit:
                reason = ('supervision_unavailable' if gateway is None and self.runner.agent['kind'] != 'mock'
                          else 'agent_without_activity')
            if self.terminal:
                phase, reason = 'agent_completed', None
            if backlog:
                phase, reason = 'reading_activity', None
            snapshot = {'attempt_id': self.runner.attempt_id, 'observed_at': now, 'phase': phase,
                        'last_activity_at': self.last_activity, 'idle_seconds': max(0, now - self.last_activity),
                        'active_requests': activity['requests'], 'active_tools': [
                            {'tool': c['tool'], 'started_at': c['started_at']} for c in self.calls.values()],
                        'terminal_jobs': [key for key, job in jobs.items() if job['entity_type'] == 'job' and job['state'] in TERMINAL_STATES],
                        'model_requests_observable': gateway is not None, 'reason': reason}
        except (OSError, ValueError, KeyError) as exc:
            reason = 'supervision_unavailable'
            snapshot = {'attempt_id': self.runner.attempt_id, 'observed_at': now, 'reason': reason,
                        'diagnostic': type(exc).__name__ + ': ' + str(exc)}
        self.store.put_record('supervision', 'current', snapshot)
        if reason:
            self.store.put_record('supervision_failure', self.runner.attempt_id, snapshot)
            return {'category': 'execution_stalled', 'source': 'controller', 'retryable': reason != 'supervision_unavailable',
                    'code': reason, 'message': 'Execution supervision: ' + reason,
                    'event_ref': {'attempt_id': self.runner.attempt_id, 'record': 'supervision_failure'}}
        return None
