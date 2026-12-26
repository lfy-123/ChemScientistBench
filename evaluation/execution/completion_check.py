"""One evidence check after an early voluntary completion, in the same session."""
import shutil
import time

from chemistry_toolbox.src.research_time import snapshot
from .report_budget import due as reporting_due


NOTICE = """ONE-TIME PRE-SUBMISSION CHECK
You ended this research session before the effective research-time threshold of {threshold:g} hours. This is a continuation of the same task, not a new task. Your original time and response budgets still apply.
Re-read the scientific question and inspect your submitted report against the actual calculation files. Identify which required conclusions are supported by completed, valid computations and which remain untested, unconverged, or based only on assumptions. A successful tool status alone is not evidence that the intended calculation succeeded; check the raw outputs, structures, and physical meaning.
The benchmark tools and environment have passed basic availability tests. Do not treat a single failed Action as proof that the scientific task is impossible. Diagnose inputs and outputs and, where appropriate, use other available tools, native software, or your own scripts. If a genuine new environmental failure occurs, record the concrete evidence; do not assume it away.
If essential evidence is missing, continue the scientific investigation within the remaining budget, run the necessary calculations, inspect their results, and revise report/report.md and report/results.json. Do not substitute guesses, literature values, or planned work for calculations actually performed. Query existing jobs and reuse valid saved results before submitting more work.
If the scientific question is already adequately resolved by verified evidence, you may finalize now. Do not pad the runtime or repeat valid calculations merely to reach the threshold. This check is offered only once; when you next finish, the submission will be finalized even if the effective time is still below the threshold."""


def prepare(runner, store, *, timing=None):
    """Called under the controller lock, before cancelling jobs or scoring."""
    if (not runner.completion_check_enabled or store.get_record('completion_check', 'once')
            or runner._stop_requested
            or store.get_record('control', 'current', {}).get('command') in {'pause', 'cancel'}
            or store.get_record('reporting', 'active')):
        return False
    timing, usage = timing if timing is not None else snapshot(store), store.usage()
    if (timing['used_seconds'] >= runner.completion_check_threshold_hours * 3600
            or timing['remaining_seconds'] == 0
            or usage['turns'] >= runner.max_turns or reporting_due(runner, usage['turns'], timing=timing)
            or (runner.max_tokens and usage['input_tokens'] + usage['output_tokens'] >= runner.max_tokens)):
        return False
    # Keep the candidate outside the Agent workspace, before it is revised.
    candidate = store.directory / 'completion_check' / 'report'
    if (runner.workspace / 'report').is_dir():
        shutil.copytree(runner.workspace / 'report', candidate, dirs_exist_ok=True)
    store.put_record('completion_check', 'once', {
        'requested_at': time.time(), 'source_attempt': runner.attempt_id,
        'threshold_hours': runner.completion_check_threshold_hours,
        'research_time': timing, 'usage': usage, 'candidate_report': str(candidate),
    })
    return True


def append_notice(runner, store, *, timing=None):
    check = store.get_record('completion_check', 'once')
    if check and not store.get_record('reporting', 'active') and not reporting_due(
            runner, store.usage()['turns'], timing=timing if timing is not None else snapshot(store, cached=True)):
        runner._recovery_notice = (runner._recovery_notice or '') + '\n\n' + NOTICE.format(
            threshold=check['threshold_hours'])
