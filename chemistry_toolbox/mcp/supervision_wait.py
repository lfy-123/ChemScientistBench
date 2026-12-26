"""Drive identical supervision steps synchronously or without blocking MCP."""
from __future__ import annotations

import time
import threading
from datetime import datetime

import anyio


_CHECK_LIMITER = anyio.CapacityLimiter(4)


def due_reviews(running, now, deadlines, interval):
    """A new wait after a reminder means the agent chose to keep computing."""
    from .execution_store import execution_store

    due = []
    updates = []
    for identity, started_at in running:
        if not started_at:
            continue
        start = datetime.fromisoformat(started_at.replace("Z", "+00:00")).timestamp()
        if now - start < interval:
            continue
        key = ":".join((*identity.values(), started_at))
        if key not in deadlines:
            last = execution_store().get_record("job_review", key, start)
            if last is None:  # Pending reminder, acknowledged by this wait.
                last = now
                updates.append(("job_review", key, last))
            deadlines[key] = last + interval
        if now >= deadlines[key]:
            due.append({**identity, "elapsed_seconds": int(now - start)})
            updates.append(("job_review", key, None))
    if updates:
        execution_store().put_records(updates)
    return due


def add_review_notice(result, reviews, interval):
    if reviews:
        result.update(
            review_required=reviews,
            review_interval_seconds=interval,
            recommended_action="check_progress_and_decide_whether_to_continue",
            review_instruction=(
                "Check whether each listed job is running normally and making progress. "
                "The jobs are still running. Based on the research goal and remaining budget, "
                "decide whether to continue, adjust the plan, or stop the job. "
                "Continue the research and resume waiting for any jobs you keep running."
            ),
        )


def reporting_wait_store():
    from .managed_execution import recovery_enabled
    from .execution_store import execution_store
    from chemistry_toolbox.src.research_time import NATIVE_BUDGET_AGENTS, POLICY
    if recovery_enabled():
        store = execution_store()
        run = store.get_record('run', 'manifest', {})
        if run.get('time_accounting') == POLICY and run.get('agent_kind') in NATIVE_BUDGET_AGENTS:
            return store


def reporting_required(store):
    from chemistry_toolbox.src.research_time import snapshot, reporting_due
    return (store is not None and reporting_due(snapshot(store, cached=True))
            and not store.get_record('reporting', 'active'))


def _advance(steps):
    try:
        return False, next(steps)
    except StopIteration as done:
        return True, done.value


def run_wait(steps, *, sleep_fn=time.sleep):
    try:
        while True:
            finished, value = _advance(steps)
            if finished:
                return value
            sleep_fn(value)
    finally:
        steps.close()


class _AsyncSteps:
    """Close safely even if native Task.cancel interrupts a worker step."""

    def __init__(self, steps):
        self.steps = steps
        self.lock = threading.Lock()
        self.closed = threading.Event()

    def advance(self):
        with self.lock:
            try:
                if self.closed.is_set():
                    return True, None
                return _advance(self.steps)
            finally:
                if self.closed.is_set():
                    self.steps.close()

    def close(self):
        self.closed.set()
        if self.lock.acquire(blocking=False):
            try:
                self.steps.close()
            finally:
                self.lock.release()


async def run_wait_async(steps):
    driver = _AsyncSteps(steps)
    try:
        while True:
            # A step can read/hash files. Bound that work independently of the
            # server loop. The worker never sleeps or owns a calculation.
            # Shield only this finite step so cancellation cannot race close().
            with anyio.CancelScope(shield=True):
                finished, value = await anyio.to_thread.run_sync(
                    driver.advance, limiter=_CHECK_LIMITER
                )
            await anyio.lowlevel.checkpoint()
            if finished:
                return value
            await anyio.sleep(value)
    finally:
        driver.close()
