#!/usr/bin/env python3
"""Standalone mechanical checks for source-grounded task instructions.

The same file runs in Builder/Judge workspaces and at release. It checks
identity, context files, provenance and integrity; it neither runs nor scores
an external Agent's scientific investigation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
from pathlib import Path, PurePosixPath
from typing import Any
try:
    from .author_computation import reference_findings, SOURCE_ONLY_VERSION
    from .evaluation_contract import _evaluation_findings
    from .submission_contract import TASK_MODES, submission_contract, SUBMISSION_GUIDE
    from .task_definition import load_task_definition
except ImportError:  # standalone installed Agent tool
    from author_computation import reference_findings, SOURCE_ONLY_VERSION
    from evaluation_contract import _evaluation_findings
    from submission_contract import TASK_MODES, submission_contract, SUBMISSION_GUIDE
    from task_definition import load_task_definition

PIPELINE_MODE = "autonomous_research"
TASK_TYPE = PIPELINE_MODE
TASK_ARCHETYPE = "author_computation_grounded_research"
GATE_VERSION = "dual-mode-author-computation-gate/v8-source-first-20261103"
REQUIRED_HEADINGS = (
    "Scientific objective",
    "Public inputs and scientific boundaries",
    "Required investigation",
    "Deliverables and stopping conditions",
)
REQUIRED_CLOSURES = (
    "problem_identity",
    "author_computational_reference",
    "evidence_traceability",
    "question_worthwhile",
    "input_sufficiency",
    "research_autonomy",
    "evaluation_constructibility",
)
_HANDOFF_CONTROL_PLANE_NAMES = frozenset({"paper_info.json", "source_manifest.json", "stage06_handoff.json"})
_PLACEHOLDERS = {"todo", "tbd", "placeholder", "fill me", "fill_me", "fill-me"}


def _json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _obj(path: Path) -> dict[str, Any]:
    value = _json(path)
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must be a JSON object")
    return value


def _safe(value: Any) -> str | None:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        return None
    p = PurePosixPath(value)
    if p.is_absolute() or any(part in {"", ".", ".."} for part in p.parts):
        return None
    return p.as_posix()


def _has_value(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip()) and value.strip().casefold() not in _PLACEHOLDERS
    if isinstance(value, (list, dict)):
        return bool(value)
    return True


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot_sha256(root: str | Path) -> str:
    root = Path(root)
    ignored_names = {
        # These files are control-plane reports written after the artifact
        # tree is complete.  Excluding them makes the declared artifact
        # hash computable before the terminal receipt is written and avoids
        # a receipt/hash cycle.
        "agent_self_check_report.json",
        "external_phase_gate_report.json",
        "construction_receipt.json",
        "audit_receipt.json",
        "package_manifest.json",
        "release_manifest.json",
        "candidate_manifest.json",
        "audit_manifest.json",
        "stage07_audit.json",
        "paired_blind_reviews.json",
        "canonical_validator_report.json",
        # Agents sometimes create and remove a short-lived stage marker while
        # preparing the terminal receipt.  It is not a scientific deliverable
        # and must not invalidate an otherwise stable self-check digest when
        # removed after the Gate invocation.
        ".stage06_started",
        ".stage07_started",
    }
    # Stage06's committed candidate and Stage07's audited copy contain a
    # stage06_handoff.json written after the Agent receipt.  Excluding the
    # accompanying provenance files keeps the Agent receipt digest stable
    # across the handoff while still hashing source_snapshot directories (which
    # do not contain a handoff marker) in full.
    if (root / "stage06_handoff.json").is_file():
        ignored_names.update(_HANDOFF_CONTROL_PLANE_NAMES)
    rows = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.name not in ignored_names:
            rows.append((path.relative_to(root).as_posix(), _hash(path)))
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def _scientific_rejection_reason_findings(receipt: dict[str, Any]) -> list[str]:
    """Require source-grounded reasons for a non-retryable scientific rejection."""

    findings: list[str] = []
    if not _has_value(receipt.get("failure_code")):
        findings.append("scientific_rejection_failure_code_missing")
    reasons = receipt.get("failure_reasons")
    if not isinstance(reasons, list) or not reasons:
        return [*findings, "scientific_rejection_failure_reasons_missing"]
    for index, reason in enumerate(reasons):
        if not isinstance(reason, dict):
            findings.append(f"scientific_rejection_failure_reason_invalid:{index}")
            continue
        for field in ("code", "details"):
            if not _has_value(reason.get(field)):
                findings.append(
                    f"scientific_rejection_failure_reason_field_missing:{index}:{field}"
                )
        for field in ("evidence_ids", "checked_sources"):
            values = reason.get(field)
            if (
                not isinstance(values, list)
                or not values
                or any(not isinstance(value, str) or not value.strip() for value in values)
            ):
                findings.append(
                    f"scientific_rejection_failure_reason_field_missing:{index}:{field}"
                )
    return findings


def public_input_findings(directory: Path) -> list[str]:
    """Mechanical public boundary. A separate blind/content review checks semantics."""
    findings = []
    if not directory.is_dir():
        return ["public_input_root_missing"]
    allowed_suffixes = {".md", ".json", ".csv", ".txt", ".smi", ".sdf", ".mol", ".xyz", ".png", ".jpg", ".jpeg"}
    forbidden_fields = re.compile(
        r"(?:^|_)(?:author_proposed_mechanism|mechanism_claims|source_evidence|evidence_ids|doi|"
        r"reference_(?:answer|value|interval)|expected|tolerance|winning_candidate|computed_(?:results?|barriers|energies)|transition_state|"
        r"author_route|source_path|source_quotes)(?:$|_)", re.I)

    def walk(value, path):
        if isinstance(value, dict):
            for key, child in value.items():
                if forbidden_fields.search(str(key)):
                    findings.append(f"public_answer_or_provenance_field:{path}:{key}")
                walk(child, path)
        elif isinstance(value, list):
            for child in value:
                walk(child, path)

    for path in directory.rglob("*"):
        rel = path.relative_to(directory).as_posix()
        if path.is_symlink():
            findings.append(f"public_symlink_forbidden:{rel}")
            continue
        if not path.is_file():
            continue
        if path.name == "task_info.json" and path.parent == directory:
            continue  # private metadata in a provisional tree; never copied to agent_input
        if rel not in {"task.md", "submission_schema.json", "submission_guide.md"} and not rel.startswith("data/inputs/"):
            findings.append(f"public_path_not_allowed:{rel}")
        if path.suffix.lower() not in allowed_suffixes:
            findings.append(f"public_file_type_forbidden:{rel}")
        with path.open("rb") as handle:
            if handle.read(5) == b"%PDF-":
                findings.append(f"public_source_pdf_forbidden:{rel}")
        if path.suffix.lower() in {".json", ".md", ".csv", ".txt", ".xyz", ".smi", ".mol", ".sdf"}:
            text = path.read_text(errors="replace")
            if re.search(r"10\.\d{4,9}/\S+|(?:/mnt/|/home/|file://)|(?:\.\./)+", text):
                findings.append(f"public_source_identifier_or_private_path:{rel}")
            if path.suffix.lower() == ".json":
                try:
                    value = json.loads(text)
                    # The fixed schema describes the solver's future evidence IDs;
                    # it contains no paper evidence. A modified schema is not exempt.
                    if rel != "submission_schema.json" or value != submission_contract():
                        walk(value, rel)
                except ValueError:
                    findings.append(f"public_json_invalid:{rel}")
    return findings


def _public_input_findings(root: Path, directory: Path) -> list[str]:
    return public_input_findings(directory)


def _public_json_answer_findings(directory: Path) -> list[str]:
    return [f for f in public_input_findings(directory) if "field:" in f]


def _instruction_task_findings(directory: Path, *, contract_root: Path, paper_id: str, mode: str = TASK_TYPE) -> list[str]:
    findings = public_input_findings(directory)
    evaluation = contract_root / "evaluation" if (contract_root / "agent_input").is_dir() else directory.parent / "evaluation"
    try:
        info = _obj(contract_root / "task_info.json")
        submission = _obj(directory / "submission_schema.json")
        contract = _obj(evaluation / "research_contract.json")
        system = _obj(directory / "data/inputs/system.json")
        task = (directory / "task.md").read_text()
    except (OSError, ValueError) as exc:
        return findings + [f"task_contract_missing_or_invalid:{type(exc).__name__}"]
    if info.get("paper_id") != paper_id or info.get("task_type") != mode:
        findings.append("task_info_identity_mismatch")
    if info.get("difficulty") not in {"easy", "medium", "hard"} or not info.get("difficulty_reasons"):
        findings.append("task_info_difficulty_missing")
    positions = [re.search(r"^#{1,6}\s+" + re.escape(h) + r"\s*$", task, re.M | re.I) for h in REQUIRED_HEADINGS]
    if any(p is None for p in positions) or [p.start() for p in positions if p] != sorted(p.start() for p in positions if p):
        findings.append("scientific_task_sections_missing_or_out_of_order")
    projection, definition_findings = load_task_definition(evaluation, contract)
    findings.extend(definition_findings)
    if system.get("scientific_question") != projection.get("scientific_question"):
        findings.append("public_question_contract_mismatch")
    if str(projection.get("scientific_question") or "") not in task:
        findings.append("task_instruction_frozen_question_missing")
    expected = projection["inputs"]
    if system.get("inputs") != expected:
        findings.append("public_input_allowlist_mismatch")
    if set(system) != {"scientific_question", "inputs"}:
        findings.append("public_system_fields_not_allowed")
    required = submission.get("required_files") or []
    if not isinstance(required, list) or not required or any(_safe(p) is None for p in required):
        findings.append("submission_required_files_invalid")
    deliverables = info.get("required_deliverables") or []
    if {r.get("path") for r in deliverables if isinstance(r, dict)} != set(required):
        findings.append("submission_deliverables_mismatch")
    primary = submission.get("primary_result_file")
    if primary not in required:
        findings.append("primary_result_file_not_required")
    if submission != submission_contract():
        findings.append("submission_contract_not_canonical")
    guide = directory / "submission_guide.md"
    if not guide.is_file() or guide.read_text() != SUBMISSION_GUIDE:
        findings.append("submission_guide_missing_or_changed")
    if "Resource limits:" in task:
        findings.append("fixed_scientific_resource_quota_forbidden")
    if mode == "paper_reproduction" and "Author-provided scientific guidance" not in task:
        findings.append("reproduction_guidance_missing")
    declared = set()
    for row in info.get("data") or []:
        path = _safe(row.get("path")) if isinstance(row, dict) else None
        if not path or not path.startswith("data/inputs/") or not (directory / path).is_file():
            findings.append("declared_public_data_invalid")
        else:
            declared.add(path)
    actual = {p.relative_to(directory).as_posix() for p in (directory / "data").rglob("*") if p.is_file()}
    if declared != actual:
        findings.append("public_data_manifest_mismatch")
    eval_findings, _ = _evaluation_findings(evaluation, paper_id=paper_id, submission=submission, mode=mode)
    findings += eval_findings
    return findings


def supplemental_reference_findings(
    document: dict[str, Any], *, frozen_ids: set[str], source_ids: set[str], embedded_ids: set[str]
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Validate extra source results without replacing the frozen Stage05 contract.

    These references can complete an already selected scientific question, not
    authorize a new one. The source-aware Judge separately verifies that scope
    and author-computation grounding for every supplemental reference.
    """
    rows = document.get("supplemental_computational_references", [])
    if not isinstance(rows, list):
        return {}, ["supplemental_computational_references_invalid"]
    references: dict[str, dict[str, Any]] = {}
    findings: list[str] = []
    seen: set[str] = set()

    def result_present(value: Any) -> bool:
        if isinstance(value, dict):
            return bool(value) and all(isinstance(k, str) and k.strip() and result_present(v)
                                       for k, v in value.items())
        if isinstance(value, list):
            return bool(value) and all(result_present(v) for v in value)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return math.isfinite(value)
        return isinstance(value, str) and _has_value(value)

    for row in rows:
        if not isinstance(row, dict):
            findings.append("supplemental_computational_reference_invalid")
            continue
        rid = row.get("reference_id")
        if not isinstance(rid, str) or not _has_value(rid) or rid != rid.strip():
            findings.append("supplemental_reference_id_invalid")
            continue
        if rid in seen or rid in frozen_ids:
            findings.append(f"supplemental_reference_id_collision:{rid}")
            continue
        seen.add(rid)
        start = len(findings)
        for field in ("model_system", "method", "conditions", "observable", "uncertainty"):
            if not isinstance(row.get(field), str) or not _has_value(row[field]):
                findings.append(f"supplemental_reference:{rid}:{field}_missing")
        if row.get("epistemic_status") not in {
            "author_computed", "author_reported_computational_prediction"
        }:
            findings.append(f"supplemental_reference:{rid}:author_computation_status_invalid")
        if not result_present(row.get("result")):
            findings.append(f"supplemental_reference:{rid}:result_missing_or_invalid")
        evidence_ids = row.get("evidence_ids")
        if (not isinstance(evidence_ids, list) or not evidence_ids
                or not all(isinstance(eid, str) and eid.strip() for eid in evidence_ids)
                or len(set(evidence_ids)) != len(evidence_ids)
                or not set(evidence_ids) <= (source_ids & embedded_ids)):
            findings.append(f"supplemental_reference:{rid}:evidence_missing_or_unknown")
        if len(findings) == start:
            references[rid] = row
    return references, findings


def _source_evidence_findings(task_root: Path, evidence_index_path: Path | None, mode: str = TASK_TYPE) -> list[str]:
    evaluation = task_root.parent / "evaluation"
    try:
        contract = _obj(evaluation / "research_contract.json")
        evidence = _obj(evaluation / "evidence_map.json")["evidence"]
        embedded = {r["evidence_id"]: {"text": r["source"]["excerpt"]} for r in evidence}
        if evidence_index_path:
            raw = _json(evidence_index_path)
            rows = raw if isinstance(raw, list) else raw.get("evidence", [raw])
            index = {r["evidence_id"]: r for r in rows}
        else:
            index = embedded
    except (OSError, ValueError, KeyError, TypeError):
        return ["private_reference_sources_invalid"]
    findings = reference_findings(contract, index, complete=True)
    for row in evidence:
        source = row["source"]
        excerpt = source["excerpt"]
        if not source.get("document_id") or source.get("excerpt_sha256") != hashlib.sha256(excerpt.encode()).hexdigest():
            findings.append(f"private_source_identity_or_hash_invalid:{row['evidence_id']}")
        if row["evidence_id"] not in index or excerpt != index[row["evidence_id"]].get("text"):
            findings.append(f"private_evidence_not_exact_source:{row['evidence_id']}")
        if evidence_index_path and row["evidence_id"] in index:
            original = index[row["evidence_id"]]
            for field in ("document_id", "page"):
                if original.get(field) is not None and source.get(field) != original[field]:
                    findings.append(f"private_source_location_mismatch:{row['evidence_id']}:{field}")
    if evidence_index_path:
        payload_path = evidence_index_path.parent / "builder_payload.json"
        if payload_path.is_file():
            payload = _obj(payload_path)
            if mode not in payload.get("task_modes", [payload.get("task_type")]):
                findings.append("source_task_mode_mismatch")
            if len(payload.get("task_modes", [])) == 2 and not (evaluation / "reproduction_protocol.json").is_file():
                findings.append("paired_author_guidance_missing")
        source_documents = evidence_index_path.parent / "documents"
        source_hashes = {_hash(p) for p in source_documents.rglob("*") if p.is_file() and p.suffix.lower() in {".md", ".txt", ".pdf", ".jsonl"}}
        for path in (task_root / "data").rglob("*"):
            if path.is_file() and _hash(path) in source_hashes:
                findings.append(f"public_source_copy_forbidden:{path.relative_to(task_root)}")
        frozen_path = evidence_index_path.parent / "frozen_upstream_contract.json"
        if not frozen_path.is_file():
            findings.append("frozen_research_contract_missing")
        else:
            frozen_document = _obj(frozen_path)
            frozen = frozen_document.get("candidates") or []
            if frozen_document.get("schema_version") == SOURCE_ONLY_VERSION:
                # Stage06 authors the task contract against immutable original evidence.
                # No Stage05 question/reference equality constraint exists in this schema.
                if (frozen_document.get("task_design_origin") != "stage06_original_sources"
                        or len(frozen) != 1 or frozen[0].get("paper_id") != frozen_document.get("paper_id")
                        or any(k in frozen[0] for k in ("research_contract", "scientific_question", "public_inputs"))):
                    findings.append("source_only_handoff_invalid")
            elif len(frozen) != 1 or frozen[0].get("research_contract") != contract:
                # Historical published snapshots retain their original integrity rules.
                findings.append("author_reference_changed_from_stage05")
    try:
        conclusion_document = _obj(evaluation / "reference_conclusions.json")
        conclusions = conclusion_document["items"]
        conditional = conclusion_document.get("conditional_references", [])
        if any(row.get("claim_role") != "final" for row in conclusions):
            findings.append("optional_reference_must_not_be_scored_conclusion")
        ids = {r["reference_id"] for r in contract["computational_references"]}
        supplemental, supplemental_findings = supplemental_reference_findings(
            conclusion_document, frozen_ids=ids, source_ids=set(index), embedded_ids=set(embedded)
        )
        findings.extend(supplemental_findings)
        allowed_ids = ids | set(supplemental)
        covered = set()
        for row in conclusions:
            references = row.get("computational_reference_ids") or []
            if not references or not set(references) <= allowed_ids:
                findings.append("conclusion_computational_reference_binding_invalid")
            covered.update(references)
            if not row.get("alternative_conclusions_policy") or not row.get("comparison_scope"):
                findings.append("conclusion_fair_comparison_policy_missing")
        conditional_ids = set()
        for row in conditional:
            identifier = row.get("reference_id")
            if not isinstance(identifier, str) or not identifier.strip() or identifier in conditional_ids:
                findings.append("conditional_reference_id_invalid")
            conditional_ids.add(identifier)
            refs = row.get("computational_reference_ids") or []
            if not refs or not set(refs) <= allowed_ids or not row.get("applicability") or not row.get("statement"):
                findings.append("conditional_reference_invalid")
            if not row.get("evidence_ids") or not set(row["evidence_ids"]) <= (set(index) & set(embedded)):
                findings.append("conditional_reference_evidence_invalid")
            covered.update(refs)
        if mode == "paper_reproduction" or (evaluation / "reproduction_protocol.json").is_file():
            protocol = _obj(evaluation / "reproduction_protocol.json")
            guidance = protocol.get("guidance_markdown") or ""
            statements = protocol.get("statements") or []
            task = (task_root / "task.md").read_text()
            if not guidance.strip() or not statements or (mode == "paper_reproduction" and guidance not in task):
                findings.append("reproduction_protocol_public_binding_missing")
            if mode == "autonomous_research" and guidance.strip() and guidance in task:
                findings.append("paired_author_guidance_exposed_to_autonomous_mode")
            seen = set()
            for row in statements:
                key, statement = row.get("protocol_id"), row.get("statement")
                if not key or key in seen or not statement or statement not in guidance:
                    findings.append("reproduction_protocol_statement_invalid")
                seen.add(key)
                if not row.get("evidence_ids") or not set(row["evidence_ids"]) <= (set(index) & set(embedded)):
                    findings.append("reproduction_protocol_source_missing")
        if covered & ids != ids:
            findings.append("author_reference_evaluation_coverage_missing")
        if set(supplemental) - covered:
            findings.append("supplemental_reference_evaluation_coverage_missing")
        scoring = _obj(evaluation / "scoring_rules.json")
        policy = scoring.get("credit_policy") or {}
        if any(policy.get(key) is not False for key in (
            "agreement_alone_sufficient", "unresolved_counts_as_resolved", "conditional_references_scored"
        )):
            findings.append("scientific_credit_policy_invalid")
        rules = scoring["rules"]
        if any(rule.get("reference_id") in conditional_ids for rule in rules):
            findings.append("conditional_reference_has_scoring_rule")
        for rule in rules:
            if rule.get("type") == "numeric" and any(not rule.get(k) for k in ("comparison_scope", "tolerance_rationale", "method_difference_policy")):
                findings.append("numeric_reference_comparability_missing")
        assets = _obj(evaluation / "evidence_map.json").get("public_assets") or []
        assets = {r.get("path"): r for r in assets if isinstance(r, dict)}
        for path in (task_root / "data").rglob("*"):
            if not path.is_file() or path.name == "system.json":
                continue
            rel = path.relative_to(task_root).as_posix()
            audit = assets.get(rel) or {}
            if audit.get("sha256") != _hash(path) or not audit.get("evidence_ids") or not set(audit["evidence_ids"]) <= set(index) or audit.get("answer_free") is not True:
                findings.append(f"public_asset_source_review_missing:{rel}")
            if path.suffix.lower() in {".png", ".jpg", ".jpeg"} and audit.get("visually_checked") is not True:
                findings.append(f"public_image_not_visually_checked:{rel}")
    except (OSError, ValueError, KeyError, TypeError):
        findings.append("private_evaluation_reference_binding_invalid")
    return findings


def _release_manifest_findings(root: Path, paper_id: str, mode: str = TASK_TYPE) -> list[str]:
    findings: list[str] = []
    manifest_path = root / "package_manifest.json"
    try:
        manifest = _obj(manifest_path)
    except (OSError, ValueError, json.JSONDecodeError):
        return ["release_package_manifest_missing_or_invalid"]
    if manifest.get("paper_id") != paper_id:
        findings.append("release_manifest_paper_id_mismatch")
    if manifest.get("task_type") != mode:
        findings.append("release_manifest_identity_mismatch")
    if manifest.get("package_format") != 1 or manifest.get("agent_input_root") != "agent_input":
        findings.append("release_manifest_format_mismatch")
    entries: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path == manifest_path:
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith(("agent_input/", "evaluation/")) or rel in {"task_info.json", "paper_route.md"}:
            entries.append({"path": rel, "size": path.stat().st_size, "sha256": _hash(path), "visibility": "agent" if rel.startswith("agent_input/") else "evaluator" if rel.startswith("evaluation/") else "metadata"})
        else:
            findings.append(f"release_file_outside_payload:{rel}")
    if manifest.get("entries") != entries:
        findings.append("release_manifest_file_set_or_hash_mismatch")
    expected = hashlib.sha256(json.dumps(entries, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if manifest.get("package_content_sha256") != expected:
        findings.append("release_manifest_content_hash_mismatch")
    return findings


def validate(
    root: str | Path,
    *,
    mode: str | None = None,
    phase: str = "synthesis",
    require_self_check: bool = False,
    require_receipt: bool = False,
    allow_pending_validator: bool = False,
    source_evidence_index_path: str | Path | None = None,
    inspect_receipt: bool = True,
) -> dict[str, Any]:
    """Check a task instruction tree without evaluating a future submission."""

    del allow_pending_validator
    root = Path(root).expanduser().resolve()
    findings: list[str] = []
    diagnostics: list[str] = []
    paper_id = ""
    if mode is None:
        identity = root / ("task_info.json" if (root / "agent_input").is_dir() else "workflow_review.json")
        try:
            mode = _obj(identity).get("task_type", TASK_TYPE)
        except (OSError, ValueError):
            mode = TASK_TYPE
    if mode not in TASK_MODES:
        findings.append("unsupported_mode")
        mode = TASK_TYPE
    if not root.is_dir():
        findings.append("artifact_root_missing")
    for path in root.rglob("*"):
        if path.is_symlink():
            findings.append(f"artifact_symlink_forbidden:{path.relative_to(root)}")
    if (root / "agent_input").is_dir():
        try:
            info = _obj(root / "task_info.json")
            paper_id = str(info.get("paper_id") or "")
        except (OSError, ValueError, json.JSONDecodeError):
            findings.append("release_task_info_invalid")
        if not (root / "paper_route.md").is_file():
            findings.append("paper_route_missing")
        findings.extend(_instruction_task_findings(root / "agent_input", contract_root=root, paper_id=paper_id, mode=mode))
        findings.extend(_source_evidence_findings(
            root / "agent_input", Path(source_evidence_index_path) if source_evidence_index_path else None, mode=mode
        ))
        findings.extend(_release_manifest_findings(root, paper_id, mode=mode))
    else:
        if require_self_check:
            try:
                self_check = _obj(root / "agent_self_check_report.json")
            except (OSError, ValueError, json.JSONDecodeError):
                self_check = {}
                findings.append("agent_self_check_report_missing_or_invalid")
            if self_check:
                if self_check.get("status") != "passed":
                    findings.append("agent_self_check_report_not_passed")
                if self_check.get("pipeline_mode") != PIPELINE_MODE:
                    findings.append("agent_self_check_report_mode_mismatch")
                if self_check.get("phase") != phase:
                    findings.append("agent_self_check_report_phase_mismatch")
                if self_check.get("snapshot_sha256") != snapshot_sha256(root):
                    findings.append("agent_self_check_report_stale")
        try:
            review = _obj(root / "workflow_review.json")
        except (OSError, ValueError, json.JSONDecodeError):
            review = {}
            findings.append("workflow_review_invalid")
        paper_id = str(review.get("paper_id") or "")
        if not paper_id:
            findings.append("workflow_review_paper_id_missing")
        if review.get("task_type") != mode:
            findings.append("workflow_review_task_type_mismatch")
        if review.get("task_archetype") != TASK_ARCHETYPE:
            findings.append("workflow_task_archetype_invalid")
        decision = review.get("decision")
        release_modes = [mode] if decision == "candidate_ready" else []
        if review.get("release_modes") != release_modes:
            findings.append("workflow_release_modes_invalid")
        if not isinstance(review.get("scientific_core"), (dict, str)) or not _has_value(review.get("scientific_core")):
            findings.append("workflow_scientific_core_missing")
        if not isinstance(review.get("allowed_outputs"), list) or not review.get("allowed_outputs"):
            findings.append("workflow_allowed_outputs_missing")
        if not isinstance(review.get("warnings"), list):
            findings.append("workflow_warnings_invalid")
        if decision == "candidate_ready":
            closures = review.get("closures")
            if not isinstance(closures, dict):
                findings.append("workflow_review_closures_missing")
            else:
                for name in REQUIRED_CLOSURES:
                    item = closures.get(name)
                    if not isinstance(item, dict) or item.get("status") != "passed":
                        findings.append(f"workflow_closure_not_passed:{name}")
                    elif not any(_has_value(item.get(field)) for field in ("finding", "evidence", "evidence_ids", "reasons", "details")):
                        findings.append(f"workflow_closure_evidence_missing:{name}")
            if not (root / "paper_route.md").is_file():
                findings.append("paper_route_missing")
            findings.extend(_instruction_task_findings(root / mode, contract_root=root / mode, paper_id=paper_id, mode=mode))
            findings.extend(
                _source_evidence_findings(
                    root / mode,
                    Path(source_evidence_index_path).expanduser().resolve()
                    if source_evidence_index_path
                    else None, mode=mode,
                )
            )
        elif decision in {"scientific_not_constructible", "technical_blocked"}:
            if (root / mode).exists():
                findings.append("scientific_rejection_contains_task" if decision == "scientific_not_constructible" else "technical_block_contains_task")
        else:
            findings.append("workflow_review_decision_invalid")
        receipt_path = root / "construction_receipt.json"
        if require_receipt and not receipt_path.is_file():
            findings.append("construction_receipt_missing")
        if inspect_receipt and receipt_path.is_file():
            try:
                receipt = _obj(receipt_path)
            except (OSError, ValueError, json.JSONDecodeError):
                receipt = {}
                findings.append("construction_receipt_invalid")
            if receipt:
                expected = {"candidate_ready": "constructed", "scientific_not_constructible": "scientific_rejection",
                            "technical_blocked": "technical_blocked"}.get(decision)
                if receipt.get("decision") != expected:
                    findings.append("construction_receipt_decision_mismatch")
                if receipt.get("paper_id") != paper_id or receipt.get("pipeline_mode") != PIPELINE_MODE or receipt.get("task_type") != mode or receipt.get("task_archetype") != TASK_ARCHETYPE:
                    findings.append("construction_receipt_identity_mismatch")
                if receipt.get("release_modes") != release_modes:
                    findings.append("construction_receipt_release_modes_invalid")
                if receipt.get("self_check_status") != "passed":
                    findings.append("construction_receipt_self_check_not_passed")
                if expected in {"scientific_rejection", "technical_blocked"}:
                    findings.extend(_scientific_rejection_reason_findings(receipt))
                if phase != "audit" and receipt.get("output_manifest_sha256") != snapshot_sha256(root):
                    findings.append("construction_receipt_manifest_mismatch")
    return {
        "schema_version": GATE_VERSION,
        "phase": phase,
        "mode": mode or TASK_TYPE,
        "pipeline_mode": PIPELINE_MODE,
        "task_type": mode,
        "paper_id": paper_id,
        "status": "passed" if not findings else "failed",
        "findings": sorted(set(findings)),
        "diagnostics": sorted(set(diagnostics)),
        "snapshot_sha256": snapshot_sha256(root) if root.is_dir() else "",
    }


def run(
    phase: str,
    root: str | Path,
    *,
    mode: str | None = None,
    require_self_check: bool = False,
    require_receipt: bool = False,
    allow_pending_validator: bool = False,
    source_evidence_index_path: str | Path | None = None,
    inspect_receipt: bool = True,
) -> dict[str, Any]:
    report = validate(
        root,
        mode=mode,
        phase=phase,
        require_self_check=require_self_check,
        require_receipt=require_receipt,
        allow_pending_validator=allow_pending_validator,
        source_evidence_index_path=source_evidence_index_path,
        inspect_receipt=inspect_receipt,
    )
    report["phase"] = phase
    return report





def install_phase_gate_tool(destination: str | Path) -> Path:
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "phase_gate.py"
    shutil.copy2(Path(__file__), target)
    for name in ("author_computation.py", "evaluation_contract.py", "submission_contract.py", "task_definition.py", "task_pair.py"):
        shutil.copy2(Path(__file__).with_name(name), destination / name)
        (destination / name).chmod(0o555)
    target.chmod(0o555)
    return target


def finalize_control_receipt(phase: str, root: Path, receipt_path: Path, index: Path, mode: str | None = None) -> dict[str, Any]:
    """Fill only deterministic control fields after checking the scientific files.

    The Agent owns its decision, summary and audit findings. The ordinary
    external Gate and receipt validator still recheck the completed package.
    """
    if phase not in {"synthesis", "audit"}:
        raise ValueError("Receipt finalization is only available for synthesis/audit")
    expected = root / "construction_receipt.json" if phase == "synthesis" else root.parent / "audit_receipt.json"
    if receipt_path.resolve() != expected.resolve():
        raise ValueError("Use the fixed phase receipt path")
    receipt = _obj(receipt_path)
    source = index.parent
    source_hash = (_obj(source / "snapshot_complete.json")["snapshot_hash"]
                   if phase == "synthesis" else snapshot_sha256(source))
    report = run(phase, root, mode=mode, source_evidence_index_path=index, inspect_receipt=False)
    if report["status"] == "passed":
        report["receipt_finalized"] = True
    (root / "agent_self_check_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    if report["status"] != "passed":
        return report
    receipt.update(
        paper_id=report["paper_id"], pipeline_mode=PIPELINE_MODE, task_type=report["mode"],
        task_archetype=TASK_ARCHETYPE, snapshot_hash=source_hash,
        output_manifest_sha256=report["snapshot_sha256"], self_check_status="passed",
        external_gate_status="pending",
        artifact_path="outputs/construction_receipt.json" if phase == "synthesis" else "outputs/audited_task",
    )
    if phase == "audit":
        receipt["source_snapshot_hash"] = source_hash
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("synthesis", "audit", "release"), default="synthesis")
    parser.add_argument("--root", type=Path, default=Path("outputs"))
    parser.add_argument("--mode", choices=TASK_MODES)
    parser.add_argument("--source-evidence-index", type=Path)
    parser.add_argument("--finalize-receipt", type=Path, help="Check task files and fill deterministic fields of an Agent-written draft receipt")
    args = parser.parse_args(argv)
    # Installed tools live under inputs/tools, with the Judge source one level deeper.
    inputs = Path(__file__).resolve().parents[1]
    index = args.source_evidence_index or next((p for p in (
        inputs / "evidence_index.json", inputs / "source" / "evidence_index.json"
    ) if p.is_file()), None)
    if args.finalize_receipt:
        if index is None:
            parser.error("Receipt finalization requires the frozen evidence index")
        report = finalize_control_receipt(args.phase, args.root, args.finalize_receipt, index, mode=args.mode)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["status"] == "passed" else 1
    report = run(args.phase, args.root, mode=args.mode, source_evidence_index_path=index)
    target = args.root / "agent_self_check_report.json"
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
