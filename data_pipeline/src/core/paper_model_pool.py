"""Paper-level model leases shared by screening stages and microbatches."""
from __future__ import annotations

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import json
import threading
import time

from src.contracts import canonical_hash, read_json, safe_component, write_json
from src.model_client import RoleModelClient

SCHEDULING_KEYS = {"id", "paper_slots", "failure_threshold", "failure_cooldown_seconds",
                   "cooldown_seconds", "shared_paper_slots"}


def validate_model_pool(members, *, stage="stage05"):
    if not isinstance(members, list) or not members:
        raise ValueError(f"{stage}.model_pool must be a nonempty list")
    ids, models = set(), set()
    for member in members:
        if not isinstance(member, dict):
            raise ValueError(f"{stage}.model_pool entries must be objects")
        mid, model = member.get("id"), member.get("model")
        if not isinstance(mid, str) or not mid.strip() or mid in ids:
            raise ValueError(f"{stage}.model_pool requires unique nonempty IDs")
        if not isinstance(model, str) or not model.strip() or model in models:
            raise ValueError(f"{stage}.model_pool requires distinct nonempty model names")
        if member.get("fallback_models") or member.get("workers", 1) != 1:
            raise ValueError("Each pool member has explicit paper slots and no model fallback")
        if any(k in member for k in ("api_key", "token", "password")):
            raise ValueError("Use api_key_env, never literal credentials in a model pool")
        if not isinstance(member.get("chat_template_kwargs", {}), dict):
            raise ValueError("Pool thinking controls must be an object")
        slots = member.get("paper_slots", 1)
        if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
            raise ValueError(f"{stage}.model_pool paper_slots must be a positive integer")
        shared_slots = member.get("shared_paper_slots")
        if shared_slots is not None and (not isinstance(shared_slots, int)
                or isinstance(shared_slots, bool) or shared_slots < slots):
            raise ValueError(f"{stage}.model_pool shared_paper_slots must be an integer >= paper_slots")
        for key, default in (("failure_threshold", 3), ("failure_cooldown_seconds", 900),
                             ("cooldown_seconds", 60)):
            value = member.get(key, default)
            if not isinstance(value, int) or isinstance(value, bool) or value < 1:
                raise ValueError(f"{stage}.model_pool {key} must be a positive integer")
        ids.add(mid)
        models.add(model)




class PoolRole:
    def __init__(self, pool, role, config):
        self.paper_model_pool, self.role, self.config = pool, role, config

    def call_json(self, **kwargs):
        raise RuntimeError("A pooled screening call requires a paper lease")


class SharedModelCapacity:
    """One process-wide ceiling per endpoint/model, across screening stages.

    Pools register before any work starts. Without an explicit shared ceiling,
    use the largest per-stage capacity. Explicit ceilings must agree across
    stages and accommodate each stage's capacity.
    """
    def __init__(self):
        self.condition = threading.Condition()
        self.limits, self.active = {}, {}
        self.explicit_limits, self.stage_capacities = {}, {}

    def register(self, configs, slots, shared_slots=None):
        keys = tuple(sorted({(str(c.get("base_url", "")).rstrip("/"), c["model"])
                             for c in configs.values()}))
        with self.condition:
            for key in keys:
                stage_capacity = max(self.stage_capacities.get(key, 0), slots)
                explicit = self.explicit_limits.get(key)
                if shared_slots is not None:
                    if explicit is not None and explicit != shared_slots:
                        raise ValueError("Conflicting shared_paper_slots for the same model channel")
                    explicit = shared_slots
                if explicit is not None and explicit < stage_capacity:
                    raise ValueError("shared_paper_slots cannot be smaller than a stage's paper_slots")
                self.stage_capacities[key] = stage_capacity
                if explicit is not None:
                    self.explicit_limits[key] = explicit
                self.limits[key] = explicit if explicit is not None else stage_capacity
        return keys

    def available(self, keys):
        return all(self.active.get(key, 0) < self.limits[key] for key in keys)

    def acquire(self, keys):
        for key in keys:
            self.active[key] = self.active.get(key, 0) + 1

    def release(self, keys):
        for key in keys:
            self.active[key] -= 1


class PaperModelPool:
    stage = "stage05"
    roles = ("stage05_boundary_reviewer", "stage05_feasibility_judge")
    version = "stage05-paper-model-pool/v1"
    completed_decisions = {"pass_to_stage06", "scientific_rejection", "defer_missing_evidence"}
    fail_when_unavailable = False
    def __init__(self, *, members, role_configs, workspace, callers=None, shared_capacity=None):
        validate_model_pool(members, stage=self.stage)
        self.workspace = Path(workspace)
        self.state_path = self.workspace / f"{self.stage}_model_assignments.json"
        self.status_path = self.workspace / f"{self.stage}_model_pool_status.json"
        self.attempts_path = self.workspace / f"{self.stage}_model_attempts.jsonl"
        self.checkpoint_root = self.workspace / f"{self.stage}_paper_checkpoints"
        self.capacity = shared_capacity or SharedModelCapacity()
        self._condition = self.capacity.condition
        self._cursor = 0
        self._active, self._cooldown, self._totals, self._errors = {}, {}, {}, {}
        self._active_papers = set()
        self._failure_streaks, self._circuit_until, self._failed_totals = {}, {}, {}
        self.members = {}
        for member in members:
            clients, signatures = {}, {}
            for role in self.roles:
                cfg = {**role_configs[role], **{k: v for k, v in member.items() if k not in SCHEDULING_KEYS},
                       "workers": member.get("paper_slots", 1), "fallback_models": []}
                clients[role] = RoleModelClient(role=role, config=cfg,
                    cache_root=self.workspace / "llm_cache",
                    **({"caller": callers[role]} if callers and role in callers else {}))
                signatures[role] = {k: cfg.get(k) for k in (
                    "model", "base_url", "thinking", "chat_template_kwargs", "max_tokens")}
            self.members[member["id"]] = {
                "model": member["model"], "clients": clients, "signature": canonical_hash(signatures),
                "paper_slots": member.get("paper_slots", 1),
                "channel_keys": self.capacity.register({r: c.config for r, c in clients.items()},
                    member.get("paper_slots", 1), member.get("shared_paper_slots")),
                "failure_threshold": member.get("failure_threshold", 3),
                "failure_cooldown_seconds": member.get("failure_cooldown_seconds", 900),
                "cooldown_seconds": member.get("cooldown_seconds", 60)}
        saved = read_json(self.state_path) if self.state_path.is_file() else {}
        self.assignments = saved.get("assignments") or {}
        prior_status = read_json(self.status_path) if self.status_path.is_file() else {}
        for previous in prior_status.get("members", []):
            mid = previous.get("id")
            if mid in self.members and previous.get("signature") == self.members[mid]["signature"]:
                self._failure_streaks[mid] = int(previous.get("consecutive_failures", 0))
                self._cooldown[mid] = float(previous.get("cooldown_until") or 0)
                self._circuit_until[mid] = float(previous.get("circuit_open_until") or 0)
                if previous.get("last_error"):
                    self._errors[mid] = previous["last_error"]
        self.views = {role: PoolRole(self, role, role_configs[role]) for role in self.roles}
        self._write_status()

    def _write_status(self):
        write_json(self.status_path, {
            "schema_version": self.version, "checked_at": datetime.now(timezone.utc).isoformat(),
            "maximum_active_papers": sum(m["paper_slots"] for m in self.members.values()),
            "active_papers": sum(len(papers) for papers in self._active.values()),
            "members": [{"id": mid, "model": member["model"],
                         "paper_slots": member["paper_slots"],
                         "shared_channel_limits": [self.capacity.limits[k] for k in member["channel_keys"]],
                         "active": next(iter(self._active.get(mid, {}).values()), None)
                                   if member["paper_slots"] == 1 else None,
                         "active_assignments": list(self._active.get(mid, {}).values()),
                         "cooldown_until": self._cooldown.get(mid),
                         "signature": member["signature"],
                         "consecutive_failures": self._failure_streaks.get(mid, 0),
                         "circuit_open_until": self._circuit_until.get(mid),
                         "failure_threshold": member["failure_threshold"],
                         "failed_this_process": self._failed_totals.get(mid, 0),
                         "last_error": self._errors.get(mid),
                         "completed_this_process": self._totals.get(mid, 0)}
                        for mid, member in self.members.items()],
        })

    @contextmanager
    def paper(self, paper_id, *, avoid_members=()):
        with self._condition:
            assigned = self.assignments.get(paper_id)
            excluded = set(avoid_members)
            # A failed checkpoint is not a scientific decision. On resume, give
            # its complete review chain to another model when one is available.
            checkpoint = self.checkpoint_root / (safe_component(paper_id) + ".json")
            if not excluded and len(self.members) > 1 and checkpoint.is_file():
                previous_result = read_json(checkpoint).get("result") or {}
                previous_mid = (previous_result.get("model_assignment") or {}).get("member_id")
                if self.retryable_failure(previous_result) and previous_mid in self.members:
                    excluded.add(previous_mid)
            previous_assignment = assigned
            if assigned and assigned["member_id"] in excluded:
                assigned = None
            if assigned and (assigned["member_id"] not in self.members or
                assigned["member_signature"] != self.members[assigned["member_id"]]["signature"]):
                raise ValueError(f"Saved model assignment changed for {paper_id}; explicit migration required")
            ids = [mid for mid in self.members if mid not in excluded]
            if not ids:
                raise ValueError(f"No untried {self.stage} model for {paper_id}")
            while True:
                now = time.time()
                available = [mid for mid in ids
                             if len(self._active.get(mid, {})) < self.members[mid]["paper_slots"]
                             and self._cooldown.get(mid, 0) <= now
                             and self.capacity.available(self.members[mid]["channel_keys"])]
                if paper_id in self._active_papers:
                    self._condition.wait(timeout=1)
                    continue
                if assigned:
                    mid = assigned["member_id"]
                    if mid in available and paper_id not in self._active.get(mid, {}):
                        break
                elif available:
                    mid = next(ids[(self._cursor + offset) % len(ids)] for offset in range(len(ids))
                               if ids[(self._cursor + offset) % len(ids)] in available)
                    self._cursor = (ids.index(mid) + 1) % len(ids)
                    assigned = {"member_id": mid, "model": self.members[mid]["model"],
                                "member_signature": self.members[mid]["signature"],
                                "assigned_at": datetime.now(timezone.utc).isoformat()}
                    if previous_assignment:
                        assigned["assignment_history"] = [*previous_assignment.get("assignment_history", []),
                            {k: previous_assignment[k] for k in
                             ("member_id", "model", "member_signature", "assigned_at")}]
                        assigned["reassignment_reason"] = "technical_failure_other_model"
                    self.assignments[paper_id] = assigned
                    write_json(self.state_path, {"schema_version": self.version, "assignments": self.assignments})
                    break
                if (self.fail_when_unavailable and not self._active_papers
                        and all(self._cooldown.get(mid, 0) > now for mid in ids)):
                    from src.core.errors import ModelInfrastructureError
                    raise ModelInfrastructureError(f"{self.stage} has no healthy untried model channel; checkpoints retained")
                self._condition.wait(timeout=1)
            self.capacity.acquire(self.members[mid]["channel_keys"])
            self._active.setdefault(mid, {})[paper_id] = {"paper_id": paper_id, "started_at": datetime.now(timezone.utc).isoformat()}
            self._active_papers.add(paper_id)
            self._write_status()
        try:
            yield self.members[mid]["clients"], {"schema_version": self.version, **assigned}
        finally:
            with self._condition:
                self.capacity.release(self.members[mid]["channel_keys"])
                self._active[mid].pop(paper_id, None)
                self._active_papers.discard(paper_id)
                if not self._active[mid]:
                    self._active.pop(mid, None)
                self._write_status()
                self._condition.notify_all()

    def finished(self, assignment, result):
        with self._condition:
            mid = assignment["member_id"]
            # Append-only attempt history survives checkpoint replacement/resume.
            with self.attempts_path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps({
                    "paper_id": result.get("paper_id"), "model_assignment": assignment,
                    "processing_status": result.get("processing_status"),
                    "decision": result.get("decision"), "error": result.get("error"),
                    "started_at": result.get("created_at"),
                    "finished_at": datetime.now(timezone.utc).isoformat(),
                }, ensure_ascii=False) + "\n")
            if result.get("processing_status") == "completed":
                self._totals[mid] = self._totals.get(mid, 0) + 1
                self._errors.pop(mid, None)
                self._failure_streaks[mid] = 0
                self._cooldown[mid] = 0
                self._circuit_until[mid] = 0
            elif result.get("processing_status") == "failed":
                # Include immediate HTTP 400/schema errors: otherwise a channel
                # rejecting a common request shape can consume the whole queue
                # faster than healthy models finish their first paper.
                self._errors[mid] = {"paper_id": result.get("paper_id"), **(result.get("error") or {})}
                self._failed_totals[mid] = self._failed_totals.get(mid, 0) + 1
                if self.retryable_failure(result):
                    member = self.members[mid]
                    self._failure_streaks[mid] = self._failure_streaks.get(mid, 0) + 1
                    delay = member["cooldown_seconds"]
                    if self._failure_streaks[mid] >= member["failure_threshold"]:
                        delay = member["failure_cooldown_seconds"]
                        self._circuit_until[mid] = time.time() + delay
                    self._cooldown[mid] = time.time() + delay
            self._write_status()
            self._condition.notify_all()

    @staticmethod
    def retryable_failure(result):
        if result.get("processing_status") != "failed":
            return False
        error = result.get("error") or {}
        # A different model cannot restore missing or corrupt local source files.
        if error.get("type") in {"FileNotFoundError", "PermissionError", "OSError"}:
            return False
        return not any(marker in str(error.get("message", "")).lower() for marker in
                       ("source evidence unavailable", "source image hash mismatch",
                        "stage04 evidence packet unavailable"))

    @property
    def max_paper_attempts(self):
        return min(2, len(self.members))

    def save_result(self, result, *, policy, input_fingerprint, provenance=None):
        write_json(self.checkpoint_root / (safe_component(result["paper_id"]) + ".json"), {
            "schema_version": self.version, "policy": policy, "input_fingerprint": input_fingerprint,
            "result_hash": canonical_hash(result), "result": result,
            "provenance": provenance or {"kind": "live_model_pool"},
        })

    def cached_result(self, paper_id, *, policy, input_fingerprint):
        p = self.checkpoint_root / (safe_component(paper_id) + ".json")
        if not p.is_file():
            return None
        saved = read_json(p)
        result = saved.get("result") or {}
        from src.core.screening_history import accepts_history
        policy_matches = saved.get("policy") == policy or accepts_history(
            self.checkpoint_root, receipt_name=p.stem + ".history.json",
            expected={"policy": policy, "input_fingerprint": input_fingerprint}, required_files=[p.name])
        if (policy_matches and saved.get("input_fingerprint") == input_fingerprint
                and result.get("paper_id") == paper_id and saved.get("result_hash") == canonical_hash(result)
                and result.get("processing_status") == "completed"
                and result.get("decision") in self.completed_decisions):
            return result
        return None
