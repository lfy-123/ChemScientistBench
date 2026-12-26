"""Keep a native CLI's normal exit separate from completed task delivery."""
import hashlib
import json
import time

from chemistry_toolbox.src.execution_states import TERMINAL_STATES
from chemistry_toolbox.src.output_contract import public_path
from chemistry_toolbox.src.recovery_io import file_hash
from .recovery import RunRecoveryError
from .report_budget import due as reporting_due


def prepare(runner, store, validation, facts, timing):
    """Decide before finalizing or cancelling any calculation; never judge science."""
    control = store.get_record('control', 'current', {})
    if runner._stop_requested:
        return 'cancelled'
    if control.get('command') == 'pause':
        return 'pause'
    if control.get('command') == 'cancel':
        return 'budget_exhausted' if control.get('reason') in {'research_time', 'usage_budget'} else 'cancelled'
    if facts['summary']['needs_reconciliation']:
        return 'recovery_blocked'
    jobs = store.list_jobs()
    active = [j['entity_id'] for j in jobs if j['state'] not in TERMINAL_STATES]
    if validation['valid'] and not active:
        if store.get_record('completion_guard', 'pending'):
            store.put_record('completion_guard', 'pending', None)
        return None
    usage = store.usage()
    if (timing['remaining_seconds'] <= 0 or usage['turns'] >= runner.max_turns
            or (runner.max_tokens and usage['input_tokens'] + usage['output_tokens'] >= runner.max_tokens)):
        return 'budget_exhausted'
    files = {}
    for item in validation['checked_files']:
        try:
            path = public_path(runner.workspace, item['file'])
            files[item['file']] = file_hash(path) if path.is_file() else item['satisfied']
        except (OSError, ValueError):
            files[item['file']] = None
    signature = hashlib.sha256(json.dumps([files, sorted((j['entity_id'], j['state']) for j in jobs)],
                                         sort_keys=True).encode()).hexdigest()
    previous = store.get_record('completion_guard', 'pending') or {}
    unchanged = (runner._attempt_start_reason == 'completion_pending'
                 and previous.get('signature') == signature)
    stagnant = previous.get('stagnant_completions', 0) + 1 if unchanged else 0
    store.put_record('completion_guard', 'pending', {
        'source_attempt': runner.attempt_id, 'at': time.time(), 'active_jobs': active,
        'validation_errors': validation['errors'], 'signature': signature,
        'stagnant_completions': stagnant, 'research_time': timing, 'usage': usage,
    })
    # A repeated empty delivery is resumable, never a completed scientific result.
    return 'completion_stalled' if stagnant >= 2 and not active else 'completion_pending'


def wait_for_jobs(runner, store, manager, timing_recovery, facts):
    """The controller holds the original jobs without issuing model requests."""
    pending = store.get_record('completion_guard', 'pending') or {}
    waiting = set(pending.get('active_jobs', []))
    if not waiting:
        return facts
    from chemistry_toolbox.mcp.job_manager import ensure_manager
    from ..provenance.progress_snapshot import write_progress_snapshot
    ensure_manager(store)
    runner._persist_run_manifest(run_state='running', phase='waiting_for_compute')
    while True:
        write_progress_snapshot(runner)
        timing = timing_recovery.wait(runner)
        if timing is None:  # The caller rechecks pause/cancel before launching.
            return facts
        runner.remaining_run_timeout_seconds(timing=timing)
        usage = store.usage()
        if (usage['turns'] >= runner.max_turns
                or (runner.max_tokens and usage['input_tokens'] + usage['output_tokens'] >= runner.max_tokens)):
            raise RunRecoveryError('run_usage_budget_exhausted')
        facts = manager.reconcile()
        if facts['summary']['needs_reconciliation']:
            raise RunRecoveryError('job_identity_requires_reconciliation')
        active = {j['entity_id'] for j in store.list_jobs() if j['state'] not in TERMINAL_STATES}
        if (waiting - active or (reporting_due(runner, usage['turns'], timing=timing)
                                 and not store.get_record('reporting', 'active'))):
            return facts
        time.sleep(min(2, runner.job_internal_poll_interval_seconds))


def append_notice(runner, store, timing):
    pending = store.get_record('completion_guard', 'pending')
    if not pending:
        return
    runner._recovery_notice = (runner._recovery_notice or '') + (
        '\nDELIVERY NOT COMPLETE\nThe previous CLI response ended normally, but this task was not finalized. '
        'Continue the original research using saved evidence and jobs; do not repeat completed calculations. '
        f"The confirmed budget still has {timing['remaining_seconds'] / 3600:.2f} effective hours and "
        f"{max(0, runner.max_turns - store.usage()['turns'])} model responses remaining. "
        'A statement that you will wait or write a report does not perform that action. '
        'Inspect saved job results and use the waiting tools for unfinished work, or explicitly cancel work no longer needed. '
        'Complete the required files before ending. Format validation does not establish scientific completeness. '
        'Continue necessary research within the remaining budget; any explicit reporting-budget notice takes precedence. '
        '\nPublic submission errors: ' + json.dumps(pending['validation_errors'][:10], ensure_ascii=False))
