"""Map model and MCP services according to the agent's network policy."""
from urllib.parse import urlsplit

from chemistry_toolbox.src.network_gateway import Gateway
from chemistry_toolbox.src.research_time import NATIVE_BUDGET_AGENTS
from .recovery import runner_store


def prepare(runner):
    runner._network_gateway = None
    runner._network_env = {}
    kind = runner.agent['kind']
    env = runner._agent_environment()
    if runner.agent_allow_internet and kind not in {'codex', 'claude', 'antigravity', 'opencode', 'external'}:
        return
    gateway = runner._network_gateway = Gateway(internet=runner.agent_allow_internet, research_store=runner_store(runner))
    event_log = runner_store(runner).directory / 'model_requests.jsonl'
    initial_responses = runner_store(runner).usage()['turns']
    def request_allowed():
        from .usage_accounting import refresh_usage
        from .report_budget import due
        refresh_usage(runner, force=True)
        store = runner_store(runner)
        # The CLI may issue its next request before flushing the native log.
        completed = initial_responses + len(gateway.completed_responses)
        used = max(store.usage()['turns'], completed)
        from chemistry_toolbox.src.research_time import snapshot, TimingUnavailable
        try:
            timing = snapshot(store, cached=True)
            if timing['remaining_seconds'] == 0:
                return False
        except TimingUnavailable:
            return 'timing_unavailable'
        if used >= runner.max_turns:
            return False
        # Native logs may already include a block from an in-flight response.
        if completed + len(gateway.pending_responses) >= runner.max_turns:
            return 'pending'
        if due(runner, used, timing=timing) and not store.get_record('reporting', 'active'):
            return 'reporting'
        return True

    # Only a recoverable session has a controller to resume it for reporting.
    budget = {}
    if kind in NATIVE_BUDGET_AGENTS and runner.recovery_enabled:
        budget = {'request_allowed': request_allowed}
    elif kind in NATIVE_BUDGET_AGENTS or (
            kind == 'external' and runner.agent['model_budget_enforcement'] == 'gateway'):
        from ..agent_plugins.budget import ExternalBudget
        budget = {'external_budget': ExternalBudget(runner)}

    if kind == 'codex':
        transport = getattr(runner, '_codex_history_transport', None)
        runner._network_model_url = gateway.model(transport.base_url if transport else runner.codex_base_url,
            codex_request_log=runner_store(runner).directory / 'codex_namespace_requests.jsonl', event_log=event_log,
            **budget)
    elif kind == 'claude':
        runner._network_env['ANTHROPIC_BASE_URL'] = gateway.model(env.get('ANTHROPIC_BASE_URL', 'https://api.anthropic.com'), event_log=event_log,
            **budget)
    elif kind == 'antigravity':
        from .antigravity_adapter import request_policy
        runner._network_env['GOOGLE_GEMINI_BASE_URL'] = gateway.model(env['GOOGLE_GEMINI_BASE_URL'], event_log=event_log,
            request_transform=lambda path, body: request_policy(runner, path, body), **budget)
    elif kind == 'external':
        for key, value in env.items():
            if key.endswith('_BASE_URL') and value.startswith(('http://', 'https://')):
                runner._network_env[key] = gateway.model(value, event_log=event_log, **budget)
    elif kind == 'opencode':
        from evaluation.settings import OPENCODE_BASE_URL
        runner._network_model_url = gateway.model(OPENCODE_BASE_URL, event_log=event_log)
    if runner.agent_allow_internet:
        bypass = ','.join(filter(None, [env.get('no_proxy') or env.get('NO_PROXY'), 'localhost', '127.0.0.1']))
        runner._network_env.update(NO_PROXY=bypass, no_proxy=bypass)
        return
    for connection in runner._mcp_connections.values():
        if 'url' in connection:
            original = urlsplit(connection['url'])
            connection['url'] = gateway.tcp((original.hostname, original.port)) + original.path
        else:
            host, port = connection['endpoint'].rsplit(':', 1)
            connection['endpoint'] = gateway.tcp((host, int(port))).removeprefix('http://')
    runner._network_env.update(NO_PROXY='localhost,127.0.0.1', no_proxy='localhost,127.0.0.1')
