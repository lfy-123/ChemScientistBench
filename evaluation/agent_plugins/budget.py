"""One admission counter for all roles and endpoints in an isolated run."""
import threading

from chemistry_toolbox.src.research_time import TimingUnavailable, reporting_due, snapshot
from ..execution.recovery import runner_store


class ExternalBudget:
    def __init__(self, runner):
        self.store = runner_store(runner)
        self.limit, self.reserve_size = runner.max_turns, runner.report_reserve
        self.lock = threading.Lock()
        self.pending = self.used = 0

    def reserve(self, path, payload):
        if not isinstance(payload, dict):
            return 400
        with self.lock:
            try:
                timing = snapshot(self.store, cached=True)
            except TimingUnavailable:
                return 503
            if timing["remaining_seconds"] == 0 or self.used + self.pending >= self.limit:
                return 429
            remaining = self.limit - self.used - self.pending
            if remaining <= self.reserve_size or reporting_due(timing):
                note = (f"Budget reminder: at most {remaining} responses left including this one, "
                        f"{timing['remaining_seconds']:.0f} effective seconds left. Finish report/report.md "
                        "and report/results.json with available evidence. Do not start new calculations.")
                if path.endswith("/chat/completions") and isinstance(payload.get("messages"), list):
                    payload["messages"].insert(0, {"role": "system", "content": note})
                elif path.endswith("/responses"):
                    payload["instructions"] = note + "\n" + (payload.get("instructions") or "")
                elif path.endswith("/messages"):
                    system = payload.get("system", "")
                    payload["system"] = ([{"type": "text", "text": note}, *system] if isinstance(system, list)
                                         else note + "\n" + system)
                elif path.endswith((":generateContent", ":streamGenerateContent")):
                    payload.setdefault("systemInstruction", {}).setdefault("parts", []).append({"text": note})
            self.pending += 1

    def finish(self, request_id, meter):
        with self.lock:
            self.pending -= 1
            if meter is None or meter.error or not (meter.completed or (not meter.streaming and meter.useful)):
                return
            self.used += 1
            usage = meter.usage
            inputs = usage.get("prompt_tokens", usage.get("input_tokens", usage.get("promptTokenCount")))
            outputs = usage.get("completion_tokens", usage.get("output_tokens", usage.get("candidatesTokenCount")))
            if isinstance(inputs, int) and "cache_read_input_tokens" in usage:
                inputs += usage["cache_read_input_tokens"] + usage.get("cache_creation_input_tokens", 0)
            if isinstance(outputs, int):
                outputs += usage.get("thoughtsTokenCount", 0)
            fields = {key: value for key, value in (("input_tokens", inputs), ("output_tokens", outputs))
                      if type(value) is int and value >= 0}
            self.store.put_record("usage", request_id, {"session_id": "gateway", "turns": 1,
                                  "reported_fields": fields, **fields}, immutable=True)
