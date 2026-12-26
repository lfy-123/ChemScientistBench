"""Enter reporting once, from response usage or confirmed effective research time."""
from chemistry_toolbox.src.research_time import NATIVE_BUDGET_AGENTS, snapshot, reporting_due


def due(runner, used, *, timing=None):
    return (runner.agent.get('kind') in NATIVE_BUDGET_AGENTS
            and ((runner.report_reserve > 0
                  and used >= max(0, runner.max_turns - runner.report_reserve))
                 or (timing is not None and reporting_due(timing))))


def prepare(runner, store, used, *, timing=None):
    timing = snapshot(store, cached=True) if timing is None else timing
    active = store.get_record('reporting', 'active')
    if not due(runner, used, timing=timing) and not active:
        return
    response_due = due(runner, used) or (active and active.get('reason', 'responses') == 'responses')
    notice = (
        f'RESPONSE BUDGET: {used} of {runner.max_turns} model responses used; '
        f'{runner.max_turns - used} remain, including this response. '
        'The research phase has ended. Stop further computational exploration and do not start new calculations. '
        'Using only existing results, complete and submit the final report/report.md and report/results.json now. '
        'State the supported conclusions and unresolved questions honestly. '
        'Do not continue research to fill scientific gaps or add unnecessary archiving, inventories, or repeated verification. '
        'Submit these deliverables and end the task within the remaining response budget. '
        'This budget instruction takes precedence over instructions to continue researching until all questions are solved.'
    ) if response_due else (
        'RESEARCH TIME REMINDER\n'
        f"You have used {timing['used_seconds'] / 3600:.2f} hours of the "
        f"{timing['limit_seconds'] / 3600:g}-hour effective research budget. "
        f"Approximately {timing['remaining_seconds'] / 3600:.2f} hours remain. Begin wrapping up now. "
        'Prioritize checking existing computational evidence and preparing report/report.md and report/results.json. '
        'Save a reviewable report now and update it with any additional validated results before the budget expires. '
        'Existing calculations may continue. Avoid starting long calculations or broad new investigations that are '
        'unlikely to finish within the remaining budget. Do not postpone reporting until every job finishes. '
        'Clearly distinguish verified conclusions, unresolved questions, and unfinished calculations. '
        'Do not present guesses or pending results as completed evidence. '
        f'{max(0, runner.max_turns - used)} model responses remain, including this response. '
        'The original time and response limits still apply.')
    if not active:
        store.put_record('reporting', 'active', {'reason': 'responses' if response_due else 'effective_time',
            'started_at_response': used, 'max_turns': runner.max_turns, 'research_time': timing})
    runner._recovery_notice = (runner._recovery_notice or '') + '\n' + notice
