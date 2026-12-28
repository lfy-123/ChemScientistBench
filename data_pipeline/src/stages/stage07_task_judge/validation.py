"""Stage07 receipt and mechanical validation for task instructions."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from src.stages.phase_gate import run as run_phase_gate
from src.stages.phase_gate import snapshot_sha256
from src.stages.phase_gate import supplemental_reference_findings

APPROVED_AUDIT_DECISIONS = {"approved", "approved_with_repairs"}
AUDIT_DECISIONS = APPROVED_AUDIT_DECISIONS | {
    "rejected_scientific_unrepairable",
    "technical_blocked",
}
from src.stages.author_computation import AUDIT_DIMENSIONS
from src.contracts import TASK_MODES
from src.stages.task_definition import COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION


def validate_audit_receipt(response: dict[str, Any], *, paper_id: str, workspace: Path, mode: str = "autonomous_research") -> Path:
    if not isinstance(response, dict):
        raise ValueError("Stage07 receipt must be an object")
    if response.get("paper_id") != paper_id:
        raise ValueError("Stage07 receipt paper_id mismatch")
    if response.get("pipeline_mode") != "autonomous_research":
        raise ValueError("Stage07 receipt pipeline_mode mismatch")
    if mode not in TASK_MODES or response.get("task_type") != mode:
        raise ValueError("Stage07 receipt task_type mismatch")
    if response.get("task_archetype") != "author_computation_grounded_research":
        raise ValueError("Stage07 receipt task_archetype mismatch")
    decision = response.get("audit_decision")
    if decision not in AUDIT_DECISIONS:
        raise ValueError("Stage07 receipt has invalid audit_decision")
    release_modes = response.get("release_modes")
    if release_modes not in ([mode], []):
        raise ValueError("Stage07 receipt release_modes must be the single task mode or empty")
    if decision in APPROVED_AUDIT_DECISIONS and release_modes != [mode]:
        raise ValueError("approved Stage07 receipt must release the requested mode")
    if decision not in APPROVED_AUDIT_DECISIONS and release_modes != []:
        raise ValueError("non-approved Stage07 receipt cannot declare a release mode")
    if response.get("self_check_status") != "passed":
        raise ValueError("Stage07 receipt requires self_check_status=passed")
    if response.get("external_gate_status") != "pending":
        raise ValueError("Stage07 Agent receipt must leave external_gate_status=pending")
    if not isinstance(response.get("changed_files"), list) or not all(
        isinstance(value, str) and value and ".." not in Path(value).parts
        for value in response["changed_files"]
    ):
        raise ValueError("Stage07 receipt changed_files is invalid")
    if not isinstance(response.get("repairs"), list):
        raise ValueError("Stage07 receipt repairs must be a list")
    if not isinstance(response.get("remaining_issues"), list):
        raise ValueError("Stage07 receipt remaining_issues must be a list")
    if not isinstance(response.get("audit_evidence"), list) or not response.get("audit_evidence"):
        raise ValueError("Stage07 receipt requires non-empty audit_evidence")
    if not isinstance(response.get("task_instruction_preserved"), bool):
        raise ValueError("Stage07 receipt task_instruction_preserved must be boolean")
    scientific_audit = response.get("scientific_audit")
    if not isinstance(scientific_audit, dict):
        raise ValueError("Stage07 receipt scientific_audit must be an object")
    if set(scientific_audit) != set(AUDIT_DIMENSIONS):
        raise ValueError("Stage07 receipt scientific_audit dimensions are invalid")
    for name in AUDIT_DIMENSIONS:
        item = scientific_audit[name]
        if not isinstance(item, dict):
            raise ValueError(f"Stage07 receipt scientific_audit item invalid: {name}")
        if item.get("status") not in {"passed", "failed", "repaired"}:
            raise ValueError(f"Stage07 receipt scientific_audit status invalid: {name}")
        if not isinstance(item.get("finding"), str) or not item["finding"].strip():
            raise ValueError(f"Stage07 receipt scientific_audit finding missing: {name}")
        if not isinstance(item.get("evidence"), list) or not item["evidence"]:
            raise ValueError(f"Stage07 receipt scientific_audit evidence missing: {name}")
        if not isinstance(item.get("repairs"), list):
            raise ValueError(f"Stage07 receipt scientific_audit repairs missing: {name}")
    if decision in APPROVED_AUDIT_DECISIONS:
        unresolved = [
            name
            for name in AUDIT_DIMENSIONS
            if scientific_audit[name].get("status") not in {"passed", "repaired"}
        ]
        if unresolved:
            raise ValueError(
                "approved Stage07 receipt has unresolved scientific findings: "
                + ", ".join(unresolved)
            )
        before = workspace / "inputs" / "candidate" / mode / "task.md"
        after = workspace / "outputs" / "audited_task" / mode / "task.md"
        preserved = before.is_file() and after.is_file() and before.read_bytes() == after.read_bytes()
        if response.get("task_instruction_preserved") is not preserved:
            raise ValueError("task_instruction_preserved must describe the actual instruction diff")
    path = response.get("artifact_path")
    if path != "outputs/audited_task":
        raise ValueError("Stage07 receipt must point to outputs/audited_task")
    artifact = (workspace / path).resolve()
    try:
        artifact.relative_to(workspace.resolve())
    except ValueError as exc:
        raise ValueError("Stage07 artifact path escapes workspace") from exc
    if not artifact.is_dir():
        raise FileNotFoundError("Stage07 audited artifact directory is missing")
    source_root = workspace / "inputs" / "source"
    expected_source_hash = snapshot_sha256(source_root) if source_root.is_dir() else ""
    if expected_source_hash and response.get("snapshot_hash") != expected_source_hash:
        raise ValueError("Stage07 receipt snapshot_hash does not match immutable source")
    if expected_source_hash and response.get("source_snapshot_hash") != expected_source_hash:
        raise ValueError("Stage07 receipt source_snapshot_hash does not match immutable source")
    if decision in APPROVED_AUDIT_DECISIONS:
        if not (artifact / "workflow_review.json").is_file():
            raise ValueError("audited candidate is missing workflow_review.json")
        if not (artifact / mode).is_dir():
            raise ValueError("audited candidate is missing the requested task mode")
    if response.get("output_manifest_sha256") != snapshot_sha256(artifact):
        raise ValueError("Stage07 receipt output_manifest_sha256 does not match audited artifact")
    if decision in APPROVED_AUDIT_DECISIONS:
        _validate_source_checks(response, artifact, source_root)
        _validate_repair_record(response, workspace / "inputs" / "candidate", artifact)
        blind_path = workspace / "final_blind_review.json"
        if not blind_path.is_file():
            blind_path = workspace / "inputs" / "blind_review.json"
        blind = json.loads(blind_path.read_text())
        from src.stages.stage07_task_judge.blind import public_tree_hash
        if blind.get("status") != "passed" or blind.get("task_mode", "autonomous_research") != mode or blind.get("public_tree_hash") != public_tree_hash(artifact / mode):
            raise ValueError("approved task lacks a passing blind review of this exact public tree")
        payload = source_root / "builder_payload.json"
        if payload.is_file() and len(json.loads(payload.read_text()).get("task_modes", [])) == 2:
            from src.stages.task_pair import reproduction_public_hash
            peer = json.loads((workspace / "final_paired_blind_review.json").read_text())
            if (peer.get("status") != "passed" or peer.get("task_mode") != "paper_reproduction"
                    or peer.get("public_tree_hash") != reproduction_public_hash(artifact)):
                raise ValueError("paired approval lacks passing review of the final reproduction task")
    return artifact


def _validate_source_checks(response: dict[str, Any], artifact: Path, source_root: Path) -> None:
    """Require complete, source-bound audit coverage, without scoring chemistry."""
    contract = json.loads((artifact / "evaluation/research_contract.json").read_text())
    subjects = {"domain": contract["domain"], "author_computation": contract["author_computation"]}
    for field, id_key in (("computational_references", "reference_id"), ("public_inputs", "input_id")):
        for row in contract[field]:
            if row[id_key] in subjects:
                raise ValueError("Stage07 audit subject IDs must be globally unique")
            subjects[row[id_key]] = row
    conclusions = json.loads((artifact / "evaluation/reference_conclusions.json").read_text())
    for row in conclusions["items"]:
        key = "conclusion:" + str(row["conclusion_id"])
        if key in subjects:
            raise ValueError("duplicate final-conclusion audit subject")
        subjects[key] = row
    definition_path = artifact / "evaluation/task_definition.json"
    if definition_path.is_file():
        from src.stages.task_definition import load_task_definition
        _, findings = load_task_definition(artifact / "evaluation", contract)
        if findings:
            raise ValueError("; ".join(findings))
        for row in json.loads(definition_path.read_text())["changes"]:
            key = "definition:" + row["subject_id"]
            if key in subjects:
                raise ValueError("duplicate task-definition audit subject")
            subjects[key] = row
    if response.get("task_type") == "paper_reproduction" or (artifact / "evaluation/reproduction_protocol.json").is_file():
        protocol = json.loads((artifact / "evaluation/reproduction_protocol.json").read_text())
        for row in protocol["statements"]:
            key = "protocol:" + str(row["protocol_id"])
            if key in subjects:
                raise ValueError("duplicate reproduction protocol subject")
            subjects[key] = row
    source_path = source_root / "evidence_index.json"
    if not source_path.is_file():
        raise ValueError("Stage07 source verification requires frozen evidence index")
    raw = source_path.read_text()
    try:
        index = json.loads(raw)
    except json.JSONDecodeError:
        index = [json.loads(line) for line in raw.splitlines() if line.strip()]
    if isinstance(index, dict):
        index = [index]
    source_ids = {row["evidence_id"] for row in index}
    embedded = json.loads((artifact / "evaluation/evidence_map.json").read_text())
    supplemental, findings = supplemental_reference_findings(
        conclusions,
        frozen_ids={row["reference_id"] for row in contract["computational_references"]},
        source_ids=source_ids,
        embedded_ids={row["evidence_id"] for row in embedded["evidence"]},
    )
    if findings:
        raise ValueError("; ".join(findings))
    for identifier, row in supplemental.items():
        key = "supplemental:" + identifier
        if key in subjects:
            raise ValueError("duplicate supplemental-reference audit subject")
        subjects[key] = row
    payload = source_root / "builder_payload.json"
    payload_data = json.loads(payload.read_text()) if payload.is_file() else {}
    if "task_scope_policy" in payload_data:
        _validate_chemistry_scope_review(
            response, policy=payload_data["task_scope_policy"], source_ids=source_ids,
            reference_ids={row["reference_id"] for row in contract["computational_references"]} | set(supplemental),
            conclusion_ids={row["conclusion_id"] for row in conclusions["items"]},
        )
    if len(payload_data.get("task_modes", [])) == 2:
        paired = [row for row in response["audit_evidence"] if row.get("type") == "paired_mode_review"]
        if (len(paired) != 1 or paired[0].get("status") != "verified"
                or not paired[0].get("finding") or paired[0].get("shared_evaluation_valid") is not True):
            raise ValueError("paired tasks require explicit source-aware approval of both public views and shared evaluation")
    scoring = json.loads((artifact / "evaluation/scoring_rules.json").read_text())
    numeric_subjects = {"conclusion:" + rule["reference_id"] for rule in scoring["rules"]
                        if rule.get("type") == "numeric"}
    seen = set()
    for check in response["audit_evidence"]:
        if not isinstance(check, dict) or check.get("type") != "source_verification":
            continue
        subject = check.get("subject_id")
        if not isinstance(subject, str) or not subject.strip() or subject in seen:
            raise ValueError(f"Stage07 source verification subject invalid: {subject}")
        seen.add(subject)
        ids = check.get("evidence_ids")
        if not isinstance(ids, list) or not ids or not all(isinstance(i, str) for i in ids):
            raise ValueError(f"Stage07 source verification evidence missing: {subject}")
        if not set(ids) <= source_ids:
            raise ValueError(f"Stage07 source verification evidence mismatch: {subject}")
        if check.get("status") not in {"verified", "qualified", "repaired"} or not str(check.get("finding") or "").strip():
            raise ValueError(f"Stage07 source verification finding missing: {subject}")
        # The audit prompt permits extra provenance/cross-check rows. Validate
        # their evidence too, but never count them as required-subject coverage.
        if subject not in subjects:
            continue
        if not set(ids) & set(subjects[subject]["evidence_ids"]):
            raise ValueError(f"Stage07 source verification evidence mismatch: {subject}")
        if subject.startswith("conclusion:"):
            if not set(subjects[subject]["evidence_ids"]) <= set(ids):
                raise ValueError(f"Stage07 final-conclusion evidence coverage missing: {subject}")
            numeric = subject in numeric_subjects
            if (check.get("paper_conclusion_consistent") is not True
                    or check.get("qualitative_only") is not (not numeric)
                    or (numeric and check.get("numerical_comparison_verified") is not True)):
                raise ValueError(f"Stage07 final-conclusion scientific review missing: {subject}")
        if subject.startswith("supplemental:"):
            if not set(subjects[subject]["evidence_ids"]) <= set(ids):
                raise ValueError(f"Stage07 supplemental-reference evidence coverage missing: {subject}")
            if any(check.get(key) is not True for key in (
                "same_scientific_system", "author_computation_grounded"
            )):
                raise ValueError(f"Stage07 supplemental-reference scope verification missing: {subject}")
        if subject.startswith("definition:") and any(check.get(key) is not True for key in (
                "same_scientific_system", "author_computation_grounded")):
            raise ValueError(f"Stage07 task-definition scope verification missing: {subject}")
        if subject.startswith("definition:") and not set(subjects[subject]["evidence_ids"]) <= set(ids):
            raise ValueError(f"Stage07 task-definition evidence coverage missing: {subject}")
        if subjects[subject].get("kind") == "identity":
            identity_ids = check.get("identity_evidence_ids") or []
            if (check.get("identity_consistency") != "consistent"
                    or not check.get("identity_basis") or not identity_ids
                    or not set(identity_ids) <= source_ids):
                raise ValueError(f"Stage07 molecular graph verification missing or unresolved: {subject}")
    if set(subjects) - seen:
        raise ValueError(f"Stage07 source verification coverage missing: {sorted(set(subjects) - seen)}")


def _validate_chemistry_scope_review(
    response: dict[str, Any], *, policy: str, source_ids: set[str],
    reference_ids: set[str], conclusion_ids: set[str],
) -> None:
    """Require an explicit, evidence-bound domain judgment; do not classify by keywords."""
    prefix = "Stage07 computational chemistry scope review"
    if policy != COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION:
        raise ValueError(f"{prefix}: unsupported source policy")
    rows = [row for row in response["audit_evidence"] if isinstance(row, dict)
            and row.get("type") == "computational_chemistry_scope_review"]
    if len(rows) != 1:
        raise ValueError(f"{prefix}: exactly one review required")
    review = rows[0]
    if (review.get("policy_version") != policy or review.get("status") != "verified"
            or not isinstance(review.get("finding"), str) or not review["finding"].strip()):
        raise ValueError(f"{prefix}: verified source-specific finding required")
    for flag in ("all_targets_within_scope", "complete_connected_chemistry", "no_ancillary_reproduction_required"):
        if review.get(flag) is not True:
            raise ValueError(f"{prefix}: {flag} must be verified")
    targets = {"scientific_question", "public_objectives", "deliverables", "scored_conclusions", "reproduction_baseline"}
    checked = review.get("reviewed_targets")
    if not isinstance(checked, dict) or set(checked) != targets or any(v is not True for v in checked.values()):
        raise ValueError(f"{prefix}: all public and private targets must be reviewed")
    for field, expected in (("covered_reference_ids", reference_ids), ("covered_conclusion_ids", conclusion_ids)):
        ids = review.get(field)
        if (not isinstance(ids, list) or not all(isinstance(i, str) for i in ids)
                or len(ids) != len(set(ids)) or set(ids) != expected):
            raise ValueError(f"{prefix}: incomplete or duplicate {field}")
    for field, text_fields in (("included_computations", ("scientific_purpose",)),
                               ("excluded_ancillary", ("analysis", "exclusion_reason"))):
        items = review.get(field)
        if not isinstance(items, list) or (field == "included_computations" and not items):
            raise ValueError(f"{prefix}: missing {field}")
        for item in items:
            if (not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip()
                                                for k in text_fields)):
                raise ValueError(f"{prefix}: source-specific {field} explanation required")
            ids = item.get("evidence_ids")
            if (not isinstance(ids, list) or not ids or not all(isinstance(i, str) for i in ids)
                    or not set(ids) <= source_ids):
                raise ValueError(f"{prefix}: invalid {field} evidence")


def _validate_comparison_check(check: Any, subject: str, source_ids: set[str]) -> None:
    if not isinstance(check, dict) or check.get("scope") not in {
        "within_condition", "across_conditions", "author_design_hypothesis"
    } or not str(check.get("conclusion") or "").strip():
        raise ValueError(f"Stage07 comparison scope check missing: {subject}")
    contexts = check.get("contexts")
    minimum = 2 if check["scope"] == "across_conditions" else 1
    if not isinstance(contexts, list) or len(contexts) < minimum:
        raise ValueError(f"Stage07 comparison contexts missing: {subject}")
    for row in contexts:
        if not isinstance(row, dict) or not row.get("condition") or not row.get("observation_summary"):
            raise ValueError(f"Stage07 comparison context invalid: {subject}")
        ids = row.get("evidence_ids")
        if not isinstance(ids, list) or not ids or not all(isinstance(i, str) and i in source_ids for i in ids):
            raise ValueError(f"Stage07 comparison context evidence invalid: {subject}")


def _validate_repair_record(response: dict[str, Any], candidate: Path, artifact: Path) -> None:
    def files(root: Path) -> dict[str, str]:
        return {
            path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in root.rglob("*") if path.is_file() and path.name != "agent_self_check_report.json"
        }

    before, after = files(candidate), files(artifact)
    changed = {path for path in before.keys() | after.keys() if before.get(path) != after.get(path)}
    declared = [p.removeprefix("outputs/audited_task/") for p in response["changed_files"]]
    if set(declared) != changed or len(declared) != len(changed):
        raise ValueError("Stage07 changed_files does not match actual content changes")
    expected = "approved_with_repairs" if changed else "approved"
    if response["audit_decision"] != expected:
        raise ValueError(f"Stage07 audit decision must be {expected} for actual content changes")
    repairs = response["repairs"]
    if any(not isinstance(row, dict) or not row.get("reason") for row in repairs):
        raise ValueError("Stage07 repairs require path and reason")
    if {str(row.get("path", "")).removeprefix("outputs/audited_task/") for row in repairs} != changed:
        raise ValueError("Stage07 repairs must explain every changed file")
    if response["remaining_issues"]:
        raise ValueError("Stage07 approved audit cannot have remaining issues")


def external_audit_gate(
    artifact: Path, *, source_root: Path | None = None, mode: str = "autonomous_research"
) -> dict[str, Any]:
    report = run_phase_gate(
        "audit",
        artifact,
        mode=mode,
        require_self_check=True,
        require_receipt=False,
        source_evidence_index_path=(source_root / "evidence_index.json")
        if source_root is not None
        else None,
    )
    report["authority"] = "orchestrator_external_read_only"
    return report


__all__ = [
    "APPROVED_AUDIT_DECISIONS",
    "AUDIT_DECISIONS",
    "AUDIT_DIMENSIONS",
    "external_audit_gate",
    "validate_audit_receipt",
]
