"""Canonical Stage05-to-Stage06 handoff for autonomous research tasks.

Stage05 owns paper eligibility and source provenance only. Stage06 independently
reads original papers and owns all task design. This adapter binds a Stage05 candidate to the authoritative
``paper_id`` in the final decision row without guessing identity from a title,
DOI, path order, or a paper allowlist.
"""

from __future__ import annotations

import copy
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    canonical_hash,
    read_json,
)
from src.core.io import sha256_file
from src.stages.author_computation import VERSION as RESEARCH_CONTRACT_VERSION
from src.stages.paper_screening import VERSION as SCREENING_VERSION, BINDING_FIELDS

STAGE05_HANDOFF_VERSION = "author-computation-stage05-handoff/v1-20261013"
STAGE05_ADAPTER_ALGORITHM = "author-computation-decision-binding-v1"
LEGACY_TASK_ARCHETYPE = "proposed_mechanism_validation"

ELIGIBLE_DECISIONS = frozenset({"pass_to_stage06"})
FAILED_PROCESSING_STATES = frozenset(
    {"failed", "processing_failed", "error", "technical_blocked", "running"}
)

# These are Stage06-authored task artifacts. A Stage05 candidate containing any
# of them is invalid; Stage01-05 only screen and prepare evidence.
STAGE06_OWNED_FIELDS = frozenset(
    {
        "task",
        "task_info",
        "task_markdown",
    }
)


class Stage05HandoffError(ValueError):
    """Fail-closed Stage05 source or identity error."""


def discover_canonical_stage05_candidates(
    source_run: str | Path,
) -> list[dict[str, Any]]:
    """Return all eligible canonical candidates, sorted by ``paper_id``.

    Every decisions shard is required to have a completed, error-free
    ``stage_summary.json`` in the same Stage05 directory.  An eligible decision
    must contain exactly one logical embedded candidate, and that candidate is
    cross-checked against the sibling standalone candidate records when they
    exist.
    """

    source_root = Path(source_run).expanduser().resolve()
    if not source_root.is_dir():
        raise FileNotFoundError(f"Stage05 source run does not exist: {source_root}")

    decision_paths = _stage05_paths(source_root, "decisions.jsonl")
    if not decision_paths:
        raise FileNotFoundError(f"no Stage05 decisions.jsonl found below {source_root}")

    standalone = _standalone_candidates(source_root)
    decisions: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for decision_path in decision_paths:
        rows = _validated_decision_rows(decision_path)
        file_hash = sha256_file(decision_path)
        for line_number, row, raw_hash in rows:
            paper_id = str(row.get("paper_id") or "").strip()
            if not paper_id:
                raise Stage05HandoffError(
                    f"Stage05 decision lacks authoritative paper_id: {decision_path}:{line_number}"
                )
            decisions[paper_id].append(
                {
                    "row": row,
                    "path": decision_path,
                    "line_number": line_number,
                    "raw_hash": raw_hash,
                    "file_hash": file_hash,
                }
            )

    canonical: list[dict[str, Any]] = []
    for paper_id in sorted(decisions):
        authority = _latest_decision(paper_id, decisions[paper_id])
        row = authority["row"]
        if not _is_completed(row):
            continue
        if not _is_eligible(row):
            continue
        candidate, candidate_hash = _embedded_candidate(row, paper_id=paper_id)
        binding = _cross_check_standalone_candidate(
            candidate,
            candidate_hash=candidate_hash,
            standalone=standalone,
            paper_id=paper_id,
        )
        canonical.append(
            _canonical_candidate(
                candidate,
                paper_id=paper_id,
                decision=row,
                authority=authority,
                candidate_hash=candidate_hash,
                binding=binding,
                source_root=source_root,
            )
        )
    return canonical


def load_canonical_stage05_candidate(
    source_run: str | Path,
    *,
    paper_id: str,
) -> dict[str, Any]:
    """Load one canonical candidate by authoritative ``paper_id`` only."""

    wanted = str(paper_id).strip()
    matches = [
        candidate
        for candidate in discover_canonical_stage05_candidates(source_run)
        if candidate.get("paper_id") == wanted
    ]
    if len(matches) != 1:
        raise Stage05HandoffError(
            f"expected exactly one eligible Stage05 candidate for {wanted}, got {len(matches)}"
        )
    return matches[0]


def load_bound_stage05_decision(candidate: dict[str, Any]) -> dict[str, Any]:
    """Re-read and verify the exact decision row bound by the adapter receipt."""

    handoff = candidate.get("canonical_stage05_handoff")
    if not isinstance(handoff, dict):
        raise Stage05HandoffError("canonical Stage05 handoff receipt is missing")
    path = Path(str(handoff.get("decision_source_path") or "")).expanduser()
    line_number = handoff.get("decision_source_line")
    if not path.is_file() or not isinstance(line_number, int) or line_number < 1:
        raise Stage05HandoffError("canonical Stage05 decision pointer is invalid")
    if sha256_file(path) != handoff.get("decision_source_file_sha256"):
        raise Stage05HandoffError("canonical Stage05 decision file changed after discovery")
    matches = [row for number, row, _ in _read_jsonl_with_hashes(path) if number == line_number]
    if len(matches) != 1:
        raise Stage05HandoffError("canonical Stage05 decision line is unavailable")
    decision = matches[0]
    if canonical_hash(decision) != handoff.get("decision_hash"):
        raise Stage05HandoffError("canonical Stage05 decision hash changed after discovery")
    if str(decision.get("paper_id") or "") != str(candidate.get("paper_id") or ""):
        raise Stage05HandoffError("canonical Stage05 decision identity changed after discovery")
    return decision


def _stage05_paths(source_root: Path, filename: str) -> list[Path]:
    # Candidate discovery is scoped to the explicitly supplied run.  Recursive
    # scanning of nested historical runs can silently merge different cohorts
    # and is therefore forbidden.
    if source_root.name == "stage_05_mechanism_feasibility":
        candidate = source_root / filename
    else:
        candidate = source_root / "stage_05_mechanism_feasibility" / filename
    return [candidate.resolve()] if candidate.is_file() else []


def _validated_decision_rows(
    decision_path: Path,
) -> list[tuple[int, dict[str, Any], str]]:
    summary_path = decision_path.parent / "stage_summary.json"
    if not summary_path.is_file():
        raise Stage05HandoffError(
            f"Stage05 source is incomplete; missing summary beside {decision_path}"
        )
    try:
        summary = read_json(summary_path)
    except (OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        raise Stage05HandoffError(f"Stage05 summary is unreadable: {summary_path}") from exc
    if not isinstance(summary, dict):
        raise Stage05HandoffError(f"Stage05 summary must be an object: {summary_path}")
    legacy_summary = (
        not summary.get("pipeline_mode")
        and not summary.get("task_type")
        and not summary.get("task_archetype")
        and str(summary.get("stage") or "") == "stage05"
        and str(summary.get("run_status") or summary.get("state") or "").casefold()
        in {"completed", "complete"}
    )
    if (
        not legacy_summary
        and (
            summary.get("pipeline_mode") != PIPELINE_MODE
            or summary.get("task_type") != TASK_TYPE
            or summary.get("task_archetype") != TASK_ARCHETYPE
        )
    ):
        raise Stage05HandoffError(f"Stage05 summary has a non-mechanism contract: {summary_path}")
    if int(summary.get("processing_errors") or 0) != 0:
        raise Stage05HandoffError(f"Stage05 source has processing errors: {summary_path}")
    summary_state = str(summary.get("state") or summary.get("status") or "").casefold()
    if summary_state in {"running", "pending", "failed", "processing_failed"}:
        raise Stage05HandoffError(f"Stage05 source is not in a completed state: {summary_path}")
    errors_path = decision_path.parent / "processing_errors.jsonl"
    if errors_path.is_file() and errors_path.read_text(encoding="utf-8").strip():
        raise Stage05HandoffError(f"Stage05 processing_errors.jsonl is not empty: {errors_path}")

    rows = list(_read_jsonl_with_hashes(decision_path))
    if not rows:
        raise Stage05HandoffError(f"Stage05 decisions are empty: {decision_path}")
    unique_papers = {str(row.get("paper_id") or "").strip() for _, row, _ in rows} - {""}
    declared = summary.get("papers")
    if isinstance(declared, int) and declared > 0 and declared != len(unique_papers):
        raise Stage05HandoffError(f"Stage05 summary/decision paper count mismatch: {summary_path}")
    return rows


def _read_jsonl_with_hashes(
    path: Path,
) -> Iterable[tuple[int, dict[str, Any], str]]:
    with path.open(encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            if not raw_line.strip():
                continue
            try:
                value = json.loads(raw_line)
            except json.JSONDecodeError as exc:
                raise Stage05HandoffError(f"invalid JSONL row: {path}:{line_number}") from exc
            if not isinstance(value, dict):
                raise Stage05HandoffError(
                    f"Stage05 JSONL row must be an object: {path}:{line_number}"
                )
            raw_hash = hashlib.sha256(raw_line.rstrip("\r\n").encode("utf-8")).hexdigest()
            yield line_number, value, raw_hash


def _standalone_candidates(source_root: Path) -> dict[str, Any]:
    records: list[dict[str, Any]] = []
    for path in _stage05_paths(source_root, "candidates.jsonl"):
        file_hash = sha256_file(path)
        for line_number, row, raw_hash in _read_jsonl_with_hashes(path):
            if row.get("task_archetype") == LEGACY_TASK_ARCHETYPE:
                row = _normalize_legacy_candidate(row)
            records.append(
                {
                    "row": row,
                    "hash": canonical_hash(row),
                    "path": path,
                    "line_number": line_number,
                    "raw_hash": raw_hash,
                    "file_hash": file_hash,
                }
            )
    by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_hash: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        candidate_id = str(record["row"].get("candidate_id") or "").strip()
        if candidate_id:
            by_id[candidate_id].append(record)
        by_hash[record["hash"]].append(record)
    return {"records": records, "by_id": by_id, "by_hash": by_hash}


def _latest_decision(
    paper_id: str,
    records: list[dict[str, Any]],
) -> dict[str, Any]:
    timestamps = [str(record["row"].get("created_at") or "") for record in records]
    latest_timestamp = max(timestamps)
    latest = [
        record
        for record, timestamp in zip(records, timestamps, strict=True)
        if timestamp == latest_timestamp
    ]
    hashes = {canonical_hash(record["row"]) for record in latest}
    if len(hashes) != 1:
        locations = ", ".join(f"{record['path']}:{record['line_number']}" for record in latest)
        raise Stage05HandoffError(
            f"conflicting latest Stage05 decisions for {paper_id}: {locations}"
        )
    return sorted(latest, key=lambda value: (str(value["path"]), value["line_number"]))[0]


def _is_completed(row: dict[str, Any]) -> bool:
    state = str(row.get("processing_status") or "completed").strip().casefold()
    return state not in FAILED_PROCESSING_STATES


def _is_eligible(row: dict[str, Any]) -> bool:
    decision = str(row.get("decision") or "").strip().casefold()
    return (
        decision in ELIGIBLE_DECISIONS
        and row.get("passed") is True
        and row.get("pipeline_mode") == PIPELINE_MODE
        and row.get("task_type") == TASK_TYPE
        and row.get("task_archetype") == TASK_ARCHETYPE
        and (row.get("stage05_contract_version") == SCREENING_VERSION
             or str(row.get("stage05_contract_version") or "").startswith("author-computation-research/"))
    )


def _embedded_candidate(
    decision: dict[str, Any],
    *,
    paper_id: str,
) -> tuple[dict[str, Any], str]:
    candidates: list[dict[str, Any]] = []
    if isinstance(decision.get("candidate"), dict):
        candidates.append(decision["candidate"])
    if isinstance(decision.get("candidates"), list):
        candidates.extend(value for value in decision["candidates"] if isinstance(value, dict))
    unique = {canonical_hash(value): value for value in candidates}
    if len(unique) != 1:
        raise Stage05HandoffError(
            f"eligible Stage05 decision for {paper_id} must bind exactly one candidate; "
            f"found {len(unique)}"
        )
    candidate_hash, candidate = next(iter(unique.items()))
    source_archetype = candidate.get("task_archetype")
    if source_archetype == LEGACY_TASK_ARCHETYPE:
        candidate = _normalize_legacy_candidate(candidate)
        candidate_hash = canonical_hash(candidate)
    embedded_paper_id = str(candidate.get("paper_id") or "").strip()
    if not embedded_paper_id:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} must declare paper_id explicitly"
        )
    if embedded_paper_id != paper_id:
        raise Stage05HandoffError(
            f"embedded candidate paper_id conflicts with decision authority for {paper_id}"
        )
    candidate_id = str(candidate.get("candidate_id") or "").strip()
    if not candidate_id:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} must declare candidate_id"
        )
    if candidate.get("task_archetype") != TASK_ARCHETYPE:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has wrong task_archetype"
        )
    if candidate.get("pipeline_mode") != PIPELINE_MODE or candidate.get("task_type") != TASK_TYPE:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has wrong mode/task type"
        )
    source_only = candidate.get("handoff_kind") == "paper_sources_only"
    if source_only:
        if candidate.get("screening_contract_version") != SCREENING_VERSION:
            raise Stage05HandoffError("unknown paper screening schema")
        if any(k in candidate for k in ("research_contract", "scientific_question", "public_inputs", "toolbox_routes")):
            raise Stage05HandoffError("paper-only handoff contains task design")
    else:
        contract = candidate.get("research_contract")
        if (
            not isinstance(contract, dict)
            or contract.get("task_archetype") != TASK_ARCHETYPE
            or contract.get("schema_version") != RESEARCH_CONTRACT_VERSION
        ):
            raise Stage05HandoffError(
                f"eligible Stage05 candidate for {paper_id} lacks current research contract; rerun Stage05"
            )
        contract_hash = str(candidate.get("contract_hash") or "")
        if not contract_hash or contract_hash != canonical_hash(contract):
            raise Stage05HandoffError(
                f"eligible Stage05 candidate for {paper_id} has an invalid contract_hash"
            )
    stage03_binding = candidate.get("stage03_binding")
    stage03_binding_hash = str(candidate.get("stage03_binding_hash") or "")
    upstream_stage03_version = str(
        candidate.get("upstream_stage03_contract_version") or ""
    ).strip()
    if (
        not isinstance(stage03_binding, dict)
        or not stage03_binding_hash
        or stage03_binding_hash != canonical_hash(stage03_binding)
        or stage03_binding.get("paper_id") != paper_id
        or stage03_binding.get("task_archetype") != TASK_ARCHETYPE
        or not upstream_stage03_version.startswith("author-computation-stage03/")
        or stage03_binding.get("stage03_contract_version") != upstream_stage03_version
    ):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid stage03 binding"
        )
    if source_only and set(stage03_binding) != set(BINDING_FIELDS):
        raise Stage05HandoffError("paper-only Stage03 binding contains non-provenance fields")
    packet = candidate.get("mechanism_asset_packet")
    if not isinstance(packet, dict):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} lacks mechanism asset packet"
        )
    packet_hash = str(packet.get("packet_hash") or "")
    if str(packet.get("paper_id") or "").strip() != paper_id:
        raise Stage05HandoffError(
            f"eligible Stage05 asset packet paper_id conflicts with decision authority for {paper_id}"
        )
    if not str(packet.get("schema_version") or "").startswith(
        "proposed-mechanism-asset-packet/"
    ):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid asset packet schema"
        )
    packet_without_hash = {
        key: copy.deepcopy(value) for key, value in packet.items() if key != "packet_hash"
    }
    if not packet_hash or packet_hash != canonical_hash(packet_without_hash):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid asset packet hash"
        )
    asset_hash = str(candidate.get("stage04_asset_manifest_hash") or "")
    assets = packet.get("machine_readable_structure_assets") or []
    packet_asset_hash = str(packet.get("asset_manifest_hash") or "")
    if not packet_asset_hash or packet_asset_hash != canonical_hash(assets):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid packet asset manifest hash"
        )
    if not asset_hash or asset_hash != packet_asset_hash:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid asset manifest hash"
        )
    if str(candidate.get("stage04_packet_hash") or "") != packet_hash:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} has an invalid stage04 packet binding"
        )
    upstream_stage04_version = str(
        candidate.get("upstream_stage04_contract_version") or ""
    ).strip()
    if not upstream_stage04_version.startswith("author-computation-stage04/"):
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} lacks stage04 contract binding"
        )
    evidence_packet_hash = str(candidate.get("evidence_packet_hash") or "").strip()
    if not evidence_packet_hash:
        raise Stage05HandoffError(
            f"eligible Stage05 candidate for {paper_id} lacks evidence packet binding"
        )
    return copy.deepcopy(candidate), candidate_hash


def _normalize_legacy_candidate(candidate: dict[str, Any]) -> dict[str, Any]:
    """Migrate a frozen Stage05 v5 record into the sole Stage06 archetype.

    This adapter is intentionally narrow and hash-aware.  It changes only the
    archetype marker and the two nested lineage bindings, then recomputes their
    declared hashes. No task instruction or scientific field is
    synthesized; the resulting Stage06 task must still pass the new Gate.
    """

    value = copy.deepcopy(candidate)
    if value.get("task_archetype") != LEGACY_TASK_ARCHETYPE:
        return value
    value["task_archetype"] = TASK_ARCHETYPE
    contract = value.get("mechanism_validation_contract")
    if isinstance(contract, dict) and contract.get("task_archetype") == LEGACY_TASK_ARCHETYPE:
        contract["task_archetype"] = TASK_ARCHETYPE
        value["contract_hash"] = canonical_hash(contract)
    binding = value.get("stage03_binding")
    if isinstance(binding, dict) and binding.get("task_archetype") == LEGACY_TASK_ARCHETYPE:
        binding["task_archetype"] = TASK_ARCHETYPE
        value["stage03_binding_hash"] = canonical_hash(binding)
    return value


def _cross_check_standalone_candidate(
    candidate: dict[str, Any],
    *,
    candidate_hash: str,
    standalone: dict[str, Any],
    paper_id: str,
) -> dict[str, Any]:
    records = standalone["records"]
    if not records:
        return {"status": "decision_embedded_only"}
    candidate_id = str(candidate.get("candidate_id") or "").strip()
    matches = list(standalone["by_id"].get(candidate_id, [])) if candidate_id else []
    if not matches:
        matches = list(standalone["by_hash"].get(candidate_hash, []))
    # A standalone JSONL row may carry ``paper_id`` while the embedded
    # candidate is identity-neutral. Identity is authoritative from the
    # decision row, so compare a deliberately narrow projection with that field
    # removed. Do not compare titles/DOIs or use row order as a fallback.
    if not matches:
        normalized_hash = _identity_neutral_candidate_hash(candidate)
        matches = [
            record
            for record in records
            if _identity_neutral_candidate_hash(record["row"]) == normalized_hash
            and _standalone_identity_matches(record["row"], paper_id)
        ]
    if not matches:
        raise Stage05HandoffError(
            f"embedded candidate has no exact standalone binding for {paper_id}"
        )
    conflicting = [
        record
        for record in matches
        if not _candidate_binding_equivalent(candidate, record["row"], paper_id=paper_id)
    ]
    if conflicting:
        raise Stage05HandoffError(
            f"standalone candidate conflicts with embedded authority for {paper_id}"
        )
    selected = sorted(
        matches,
        key=lambda value: (str(value["path"]), value["line_number"]),
    )[0]
    return {
        "status": (
            "exact_id_and_hash"
            if candidate_id and selected["hash"] == candidate_hash
            else "exact_hash"
            if selected["hash"] == candidate_hash
            else "exact_hash_ignoring_identity_field"
        ),
        "candidate_id": candidate_id or None,
        "source_path": str(selected["path"]),
        "source_line": selected["line_number"],
        "source_file_sha256": selected["file_hash"],
        "source_line_sha256": selected["raw_hash"],
        "candidate_hash": selected["hash"],
    }


def _identity_neutral_candidate_hash(value: dict[str, Any]) -> str:
    """Hash candidate content without the authoritative outer paper identity."""

    projected = {key: copy.deepcopy(item) for key, item in value.items() if key != "paper_id"}
    return canonical_hash(projected)


def _standalone_identity_matches(value: dict[str, Any], paper_id: str) -> bool:
    standalone_paper_id = str(value.get("paper_id") or "").strip()
    return not standalone_paper_id or standalone_paper_id == paper_id


def _candidate_binding_equivalent(
    candidate: dict[str, Any], standalone: dict[str, Any], *, paper_id: str
) -> bool:
    """Check exact candidate content while allowing only outer identity drift."""

    return _standalone_identity_matches(standalone, paper_id) and (
        _identity_neutral_candidate_hash(candidate) == _identity_neutral_candidate_hash(standalone)
    )


def _canonical_candidate(
    candidate: dict[str, Any],
    *,
    paper_id: str,
    decision: dict[str, Any],
    authority: dict[str, Any],
    candidate_hash: str,
    binding: dict[str, Any],
    source_root: Path,
) -> dict[str, Any]:
    forbidden_fields = sorted(field for field in STAGE06_OWNED_FIELDS if field in candidate)
    if forbidden_fields:
        raise Stage05HandoffError(
            f"Stage05 candidate contains Stage06-owned fields: {', '.join(forbidden_fields)}"
        )
    value = {
        key: copy.deepcopy(item)
        for key, item in candidate.items()
        if key != "paper_id"
    }
    value.update(
        {
            "paper_id": paper_id,
            "pipeline_mode": PIPELINE_MODE,
            "task_type": TASK_TYPE,
            "task_archetype": TASK_ARCHETYPE,
            "numeric_resource_estimate_status": "unknown",
                "canonical_stage05_handoff": {
                "schema_version": STAGE05_HANDOFF_VERSION,
                "algorithm": STAGE05_ADAPTER_ALGORITHM,
                "source_run": str(source_root),
                "paper_id_authority": "stage05_decision",
                "terminal_decision": str(decision.get("decision") or ""),
                "processing_status": str(decision.get("processing_status") or "completed"),
                "decision_source_path": str(authority["path"]),
                "decision_source_line": authority["line_number"],
                "decision_source_file_sha256": authority["file_hash"],
                "decision_source_line_sha256": authority["raw_hash"],
                "decision_hash": canonical_hash(decision),
                "embedded_candidate_hash": candidate_hash,
                "candidate_content_hash": canonical_hash(
                    {key: item for key, item in value.items() if key != "canonical_stage05_handoff"}
                ),
                "standalone_candidate_binding": binding,
                    "numeric_resource_estimate_status": "unknown",
                    "source_task_archetype": (
                        LEGACY_TASK_ARCHETYPE
                        if str(candidate.get("task_archetype") or "") == LEGACY_TASK_ARCHETYPE
                        else TASK_ARCHETYPE
                    ),
                    "migration": (
                        "legacy_archetype_normalized"
                        if str(decision.get("task_archetype") or "") == LEGACY_TASK_ARCHETYPE
                        else "none"
                    ),
                },
        }
    )
    return value


__all__ = [
    "ELIGIBLE_DECISIONS",
    "LEGACY_TASK_ARCHETYPE",
    "PIPELINE_MODE",
    "STAGE05_ADAPTER_ALGORITHM",
    "STAGE05_HANDOFF_VERSION",
    "Stage05HandoffError",
    "TASK_TYPE",
    "TASK_ARCHETYPE",
    "discover_canonical_stage05_candidates",
    "load_bound_stage05_decision",
    "load_canonical_stage05_candidate",
]
