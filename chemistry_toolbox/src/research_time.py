"""Union of confirmed computation and inference, checkpointed every 60 seconds.

Each process owns one atomic JSON file.
"""
import atexit
import json
import os
import sys
import threading
import time
import uuid

from chemistry_toolbox.src.recovery_io import atomic_json, file_lock

POLICY = 'compute_and_inference'
NATIVE_BUDGET_AGENTS = frozenset({'codex', 'claude', 'antigravity'})
CHECKPOINT_SECONDS = 60
REPORTING_RESERVE_SECONDS = 2 * 3600
_LEDGERS = {}
_LEDGERS_LOCK = threading.Lock()


class TimingUnavailable(RuntimeError):
    """Accounting is not trustworthy enough to admit new work."""


def union_seconds(intervals):
    total, right = 0.0, float('-inf')
    for start, end in sorted(intervals):
        total += max(0.0, end - max(start, right))
        right = max(right, end)
    return total


def initialize(store, manifest=None):
    """Set or extend the budget without changing recorded activity."""
    directory = store.directory / 'research_time'
    path = directory / 'budget.json'
    if path.exists() and manifest is None:
        return directory
    with file_lock(directory / 'initialize.lock'):
        manifest = manifest if manifest is not None else store.get_record('run', 'manifest', {})
        if manifest and manifest.get('time_accounting') != POLICY:
            raise ValueError('Run has no effective-time ledger; use its saved runtime, not a reset budget')
        saved = json.loads(path.read_text()) if path.exists() else None
        value = {'policy': POLICY, 'limit_seconds': manifest.get('config', {}).get('timeout_seconds'),
                 'reporting_reserve_seconds': REPORTING_RESERVE_SECONDS}
        if saved != value:
            atomic_json(path, value)
            current = _LEDGERS.get((os.getpid(), str(store.directory)))
            if current is not None:
                with current.condition:
                    limit = value['limit_seconds']
                    current.cached.update(limit_seconds=limit, remaining_seconds=(
                        max(0, limit - current.cached['used_seconds']) if limit is not None else None))
    return directory


def _summary(rows, limit, until=None):
    intervals = {'compute': [], 'inference': []}
    for row in rows:
        end = row['end'] if until is None else min(row['end'], until)
        if end > row['start']:
            intervals[row['kind']].append((row['start'], end))
    used = union_seconds(intervals['compute'] + intervals['inference'])
    compute, inference = (union_seconds(intervals[k]) for k in ('compute', 'inference'))
    return {'policy': POLICY, 'used_seconds': used, 'compute_seconds': compute,
            'inference_seconds': inference, 'overlap_seconds': compute + inference - used,
            'limit_seconds': limit, 'remaining_seconds': max(0.0, limit - used) if limit is not None else None}


def _read(directory, until=None):
    budget = json.loads((directory / 'budget.json').read_text())
    if budget['policy'] != POLICY:
        raise ValueError('Unknown research timing policy')
    rows = [row for path in (directory / 'producers').glob('*.json')
            for row in json.loads(path.read_text()).values()]
    summary = _summary(rows, budget['limit_seconds'], until)
    summary['reporting_reserve_seconds'] = budget['reporting_reserve_seconds']
    return summary


class _Ledger:
    def __init__(self, store):
        self.directory = initialize(store)
        self.path = self.directory / 'producers' / (uuid.uuid4().hex + '.json')
        self.rows, self.revision, self.saved = {}, 0, 0
        self.condition = threading.Condition()
        self.wake = threading.Event()
        self.closing = self.stopped = False
        self.error = None
        self.refreshes = 0
        self.io_stage = 'idle'
        self.cached = _read(self.directory)
        self.checked_at = time.monotonic()
        self.thread = threading.Thread(target=self._work, daemon=True, name='research-time-checkpoint')
        self.thread.start()

    def record(self, key, row, *, final=False):
        with self.condition:
            self.rows[key] = row
            self.revision += 1
            if self.stopped:
                # A request can finish after its workspace's writer retired.
                atomic_json(self.path, self.rows)
                self.saved = self.revision
            elif final or self.closing:
                self.wake.set()

    def _work(self):
        while True:
            self.wake.wait(CHECKPOINT_SECONDS)
            self.wake.clear()
            with self.condition:
                rows, revision = dict(self.rows), self.revision
            try:
                if revision != self.saved:
                    self.io_stage = 'write'
                    atomic_json(self.path, rows)
                self.io_stage = 'read'
                value = _read(self.directory)
            except (OSError, ValueError, KeyError, TypeError) as exc:
                with self.condition:
                    self.error = f'{type(exc).__name__}: {exc}'
                    self.condition.notify_all()
                print(f'research_time_unavailable: {self.directory}: {self.error}', file=sys.stderr, flush=True)
            else:
                with self.condition:
                    self.saved, self.cached = revision, value
                    self.error, self.checked_at = None, time.monotonic()
                    self.refreshes += 1
                    self.io_stage = 'idle'
                    self.stopped = self.closing and self.saved == self.revision
                    self.condition.notify_all()
                if self.stopped:
                    with _LEDGERS_LOCK:
                        del _LEDGERS[os.getpid(), str(self.directory.parent)]
                    return

    def flush(self):
        # Called at reporting/shutdown, never in a streaming or supervision loop.
        with self.condition:
            target = self.revision
            if target == self.saved and not self.error:
                return
            self.wake.set()
            if not self.condition.wait_for(lambda: self.saved >= target or self.error, timeout=5):
                raise TimingUnavailable('Timing checkpoint did not finish within 5 seconds')
            if self.error:
                raise TimingUnavailable(self.error)

    def status(self):
        with self.condition:
            if self.error or time.monotonic() - self.checked_at > 2 * CHECKPOINT_SECONDS:
                raise TimingUnavailable(self.error or 'Timing snapshot is stale')
            return dict(self.cached)

    def checkpoint(self, timeout=5):
        """Wait for one fresh background read, never perform filesystem I/O here."""
        with self.condition:
            generation, target = self.refreshes, self.revision
            self.wake.set()
            if not self.condition.wait_for(
                    lambda: self.refreshes > generation and self.saved >= target,
                    timeout=timeout):
                raise TimingUnavailable(self.error or 'Timing checkpoint did not finish within 5 seconds')
            return self.status()

    def diagnostic(self):
        with self.condition:
            return {'cache_age_seconds': max(0, time.monotonic() - self.checked_at),
                    'io_stage': self.io_stage, 'last_confirmed': dict(self.cached)}


def ledger(store):
    key = (os.getpid(), str(store.directory))
    with _LEDGERS_LOCK:
        if key not in _LEDGERS:
            _LEDGERS[key] = _Ledger(store)
        return _LEDGERS[key]


def record(store, key, row, *, final=True):
    ledger(store).record(key, row, final=final)


def flush(store):
    value = _LEDGERS.get((os.getpid(), str(store.directory)))
    if value is not None:
        value.flush()


def close(store):
    """Retire this process's writer once the workspace is done."""
    key = (os.getpid(), str(store.directory))
    value = _LEDGERS.get(key)
    if value is None:
        return
    with value.condition:
        value.closing = True
        value.wake.set()
        value.condition.wait_for(lambda: value.stopped or value.error, timeout=5)
        if not value.stopped:
            # The writer will retire after its next successful checkpoint.
            return
    value.thread.join(timeout=5)


def snapshot(store, *, until=None, cached=False):
    if cached:
        return ledger(store).status()
    flush(store)
    return _read(store.directory / 'research_time', until)


def exhausted(store):
    return snapshot(store, cached=True)['remaining_seconds'] == 0


def reporting_due(timing):
    """Reserve the last two hours, at most half of a short run."""
    remaining = timing['remaining_seconds']
    if remaining is None or remaining <= 0:
        return False
    reserve = timing.get('reporting_reserve_seconds', REPORTING_RESERVE_SECONDS)
    return remaining <= min(reserve, timing['limit_seconds'] / 2)


class Activity:
    """Only observed progress updates the end; failure/idle time never does."""
    def __init__(self, store, key, kind):
        self.writer = ledger(store)
        self.key, self.kind = key, kind
        self.started, self.origin = time.time(), time.monotonic()
        self.last_saved, self.closed = None, False

    def confirm(self, *, force=False):
        if self.closed:
            return False
        now = time.monotonic()
        self.writer.record(self.key, {'kind': self.kind, 'start': self.started,
            'end': self.started + max(0, now - self.origin)}, final=force)
        due = self.last_saved is None or now - self.last_saved >= CHECKPOINT_SECONDS
        if due or force:
            self.last_saved = now
        return due or force

    def finish(self):
        self.confirm(force=True)
        self.closed = True


def _flush_at_exit():
    for (pid, _), value in list(_LEDGERS.items()):
        if pid == os.getpid():
            try:
                value.flush()
            except TimingUnavailable as exc:
                print(f'research_time_unsaved: {value.directory}: {exc}', file=sys.stderr, flush=True)


atexit.register(_flush_at_exit)
