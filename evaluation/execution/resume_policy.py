"""Small persistent controller policy, separate from frozen scientific configuration."""
import math
import random
import time
import uuid
from datetime import datetime, timezone

DEFAULT_POLICY = {"max_attempts": 12, "max_wait_seconds": 7200,
                  "initial_delay_seconds": 60, "max_delay_seconds": 600, "max_outage_seconds": 1800,
                  "max_idle_seconds": 300}


def track_outage(store, error=None, *, started_at=None, recovered=False, recovered_at=None, key="state"):
    """Persist one continuous provider outage across CLI attempts and cooldowns."""
    state = store.get_record('resume', key, {})
    updated = dict(state)
    if recovered or (recovered_at and updated.get('outage_started_at', float('inf')) < recovered_at):
        updated.pop('outage_started_at', None)
        updated.pop('outage_error', None)
    if not recovered and error and error.get('retryable'):
        updated.setdefault('outage_started_at', started_at or error.get('outage_started_at') or time.time())
        updated['outage_error'] = error
    if updated != state:
        store.put_record('resume', key, updated)
    return updated


def outage_expired(state, policy, *, delay=0):
    started = state.get('outage_started_at')
    return started is not None and time.time() + delay - started >= policy['limits']['max_outage_seconds']


def add_resume_arguments(parser):
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--resume", dest="resume_enabled", action="store_true", default=None,
                       help="Enable bounded recovery of the original session, including one plaintext-history fallback if Codex rejects encrypted reasoning.")
    group.add_argument("--no-resume", dest="resume_enabled", action="store_false",
                       help="Save checkpoints but stop after an infrastructure failure.")
    parser.add_argument("--resume-max-attempts", type=int, default=None,
                        help="Override the saved automatic recovery limit without resetting used attempts.")
    parser.add_argument("--resume-max-wait-seconds", type=int, default=None,
                        help="Override the saved cumulative recovery cooldown budget.")


def policy_overrides(args):
    return {key: getattr(args, attr) for key, attr in (
        ("max_attempts", "resume_max_attempts"), ("max_wait_seconds", "resume_max_wait_seconds"))
        if getattr(args, attr, None) is not None}


def add_repair_arguments(parser):
    parser.add_argument("--repair-history", action="store_true",
                        help="With --resume, repair a rejected encrypted history into an audited copy; permit further copies within the saved retry budget.")
    parser.add_argument("--resume-cancelled", action="store_true",
                        help="With --resume, explicitly reopen a cancelled run after verifying the original Agent and all computation jobs have stopped.")


def validate_policy(value=None):
    if value is not None and (not isinstance(value, dict) or set(value) - set(DEFAULT_POLICY)):
        raise ValueError("invalid resume_policy keys")
    policy = {**DEFAULT_POLICY, **(value or {})}
    for key, number in policy.items():
        if isinstance(number, bool) or not isinstance(number, (int, float)) or not math.isfinite(number) or number <= 0:
            raise ValueError("resume_policy requires positive finite values: " + key)
    if not isinstance(policy["max_attempts"], int) or policy["max_delay_seconds"] < policy["initial_delay_seconds"]:
        raise ValueError("invalid resume_policy attempt count or delay range")
    return policy


def configure(store, enabled=None, policy=None):
    if policy is not None and not isinstance(policy, dict):
        raise ValueError("invalid resume_policy keys")
    old = store.get_record("resume", "policy", {})
    value = {"enabled": old.get("enabled", False) if enabled is None else enabled,
             "limits": validate_policy({**old.get("limits", {}), **(policy or {})})}
    if not isinstance(value["enabled"], bool):
        raise ValueError("resume must be a boolean")
    if old != value:
        store.put_record("resume_policy_change", uuid.uuid4().hex,
                         {"at": datetime.now(timezone.utc).isoformat(), "before": old, "after": value})
        store.put_record("resume", "policy", value)
    return value


def retry_delay(error, policy, state):
    if not policy["enabled"]:
        return None, "automatic_resume_disabled"
    if not error or not error.get("retryable"):
        return None, "failure_not_retryable"
    if error.get('category') == 'timing_unavailable' and error.get('outage_started_at'):
        state = {**state, 'outage_started_at': error['outage_started_at']}
    if outage_expired(state, policy):
        return None, "continuous_provider_outage_limit"
    limits = policy["limits"]
    count = state.get("automatic_attempts", 0)
    if count >= limits["max_attempts"]:
        return None, "automatic_attempt_limit"
    base = min(limits["max_delay_seconds"], limits["initial_delay_seconds"] * 2 ** min(count, 30))
    delay = min(limits["max_delay_seconds"], base * random.uniform(1, 1.1))
    delay = max(delay, error.get("retry_after_seconds", 0))
    if outage_expired(state, policy, delay=delay):
        return None, "continuous_provider_outage_limit"
    if not math.isfinite(delay) or state.get("wait_budget_used_seconds", 0) + delay > limits["max_wait_seconds"]:
        return None, "automatic_wait_limit"
    return delay, None


def execution_exit_code(status, evaluation_status=None):
    if status in {"preflight_failed", "recovery_blocked"}:
        return 2
    if status in {"suspended_infrastructure"}:
        return 3
    if status != "completed":
        return 1
    if evaluation_status and evaluation_status not in {"scored", "disabled", "not_started"}:
        return 4
    return 0
