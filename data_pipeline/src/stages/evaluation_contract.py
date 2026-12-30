"""Scientific checks on the Builder's private draft, before task packaging."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from decimal import Decimal
from math import isfinite

EVALUATION_FILES = ("reference_key_points.json", "reference_conclusions.json", "scoring_rules.json", "evidence_map.json")
RULE_TYPES = {"semantic", "condition", "ordering", "numeric"}


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _number(value):
    return type(value) in (int, float) and isfinite(value)


def _ids(values):
    return (isinstance(values, list) and bool(values) and all(map(_text, values))
            and len(set(values)) == len(values))


def _condition_ids(rows, fields):
    """Check named conditions/components and return their unique IDs."""
    if not isinstance(rows, list) or not rows:
        raise ValueError("Missing conditions or components")
    ids = set()
    for row in rows:
        if (not isinstance(row, dict) or set(row) != fields or not _text(row["id"])
                or row["id"] in ids or not _text(row["description"])):
            raise ValueError("Expected distinct IDs and explicit descriptions")
        if "max_score" in fields and (not _number(row["max_score"]) or row["max_score"] <= 0):
            raise ValueError("Invalid component weight")
        ids.add(row["id"])
    return ids


def _check_credit(rule, weight):
    conditions = _condition_ids(rule.get("required_conditions"), {"id", "description"})
    partial = rule.get("partial_credit")
    if rule["type"] == "numeric":
        if (not _number(rule.get("target")) or not _number(rule.get("tolerance"))
                or rule["tolerance"] < 0 or not _text(rule.get("unit")) or partial is not None):
            raise ValueError("Numeric outcomes require a target, unit and nonnegative tolerance without partial credit")
    if partial is None:
        return
    if not isinstance(partial, dict) or not _text(partial.get("description")):
        raise ValueError("Explain the scientific basis for partial credit")
    if partial.get("mode") == "judged":
        if set(partial) - {"mode", "description", "components"}:
            raise ValueError("Unexpected judged credit fields")
        if "components" in partial:
            parts = partial["components"]
            ids = _condition_ids(parts, {"id", "description", "max_score"})
            if not ids <= conditions or sum(Decimal(str(part["max_score"])) for part in parts) != weight:
                raise ValueError("Components must refer to named conditions and partition the outcome weight")
    elif (set(partial) != {"description", "score", "required_conditions"}
          or not _number(partial["score"]) or not 0 < partial["score"] < weight
          or not _ids(partial["required_conditions"]) or not set(partial["required_conditions"]) <= conditions):
        raise ValueError("Invalid fixed partial credit")


def validate_rubric(scoring: dict) -> list[dict]:
    """Check the published rubric format, also inside the offline Builder and Judge."""
    if not isinstance(scoring.get("scientific_requirements", ""), str):
        raise ValueError("scientific_requirements must be a string")
    rules = scoring.get("rules")
    outcomes = scoring.get("scientific_rubric")
    if not isinstance(rules, list) or not isinstance(outcomes, list) or not outcomes:
        raise ValueError("Missing rules or scientific_rubric")
    pending = {}
    for rule in rules:
        if (not isinstance(rule, dict) or not _text(rule.get("rule_id")) or rule["rule_id"] in pending
                or rule.get("type") not in RULE_TYPES or not _text(rule.get("expected"))):
            raise ValueError("Each rule needs a unique rule_id, supported type and explicit expected result")
        pending[rule["rule_id"]] = rule
    fields = {"id", "kind", "max_score", "description", "rule_ids", "evidence_ids", "required_for_success"}
    seen = set()
    total = Decimal(0)
    for item in outcomes:
        if (not isinstance(item, dict) or set(item) != fields or item["kind"] != "conclusion"
                or not _text(item["id"]) or item["id"] in seen or not _text(item["description"])
                or not _ids(item["evidence_ids"]) or not isinstance(item["required_for_success"], bool)
                or not _number(item["max_score"]) or item["max_score"] <= 0):
            raise ValueError("Invalid or duplicate scientific outcome")
        links = item["rule_ids"]
        if not _ids(links) or len(links) != 1 or links[0] not in pending:
            raise ValueError("Link each outcome to its own rule exactly once")
        weight = Decimal(str(item["max_score"]))
        _check_credit(pending.pop(links[0]), weight)
        total += weight
        seen.add(item["id"])
    if pending or not any(item["required_for_success"] for item in outcomes):
        raise ValueError("Unassigned rules or no required outcome")
    if total != 100:
        raise ValueError("Outcome weights must sum to 100")
    return outcomes


def _required_selector(schema: dict, selector: str) -> bool:
    """Resolve the shared submission template's required fields and array elements."""
    if not isinstance(selector, str) or not selector.startswith("$."):
        return False
    node = schema
    for token in selector[2:].split("."):
        match = re.fullmatch(r"(\w+)(\[(?:\*|\d+)\])?", token)
        if not match or match[1] not in node.get("required", []):
            return False
        node = node["properties"][match[1]]
        if match[2]:
            if node.get("type") != "array":
                return False
            node = node["items"]
    return True


def check_authored_scoring(directory: Path, paper_id: str, submission: dict) -> list[str]:
    """Check source alignment in addition to the shared release format."""
    documents = {}
    for name in EVALUATION_FILES:
        try:
            doc = json.loads((directory / name).read_text())
        except (OSError, ValueError):
            return [f"evaluation_json_missing_or_invalid:{name}"]
        if not isinstance(doc, dict) or doc.get("paper_id") != paper_id:
            return [f"evaluation_paper_id_mismatch:{name}"]
        documents[name] = doc
    scoring = documents["scoring_rules.json"]
    try:
        rubric = validate_rubric(scoring)
    except (ValueError, TypeError, KeyError) as exc:
        return [f"scientific_rubric_invalid:{exc}"]

    findings = []
    policy = scoring.get("credit_policy")
    policy = policy if isinstance(policy, dict) else {}
    if policy.get("scoring_basis") != "paper_final_conclusions":
        findings.append("final_conclusion_scoring_basis_required")
    for key in (
        "agreement_alone_sufficient", "unresolved_counts_as_resolved",
        "conditional_references_scored", "research_process_scored",
        "contradictory_conclusions_receive_credit",
        "author_method_required_in_autonomous",
    ):
        if policy.get(key) is not False:
            findings.append(f"final_conclusion_policy_must_be_false:{key}")

    def rows(name: str, field: str) -> list[dict[str, Any]]:
        value = documents.get(name, {}).get(field)
        return [r for r in value if isinstance(r, dict)] if isinstance(value, list) else []

    for note in rows("reference_key_points.json", "items"):
        if note.get("key_point_type") != "source_support" or note.get("scored") is not False:
            findings.append(f"key_point_must_be_unscored_source_support:{note.get('key_point_id')}")
    goal = re.compile(r"^(?:determine|explain|establish|assess|provide|investigate|compare|evaluate|how|what|which|whether)\b", re.I)

    def answer(value: Any) -> bool:
        return (isinstance(value, str) and bool(value.strip())
                and not goal.match(value.strip()) and not value.rstrip().endswith(("?", "？")))

    conclusions = rows("reference_conclusions.json", "items")
    for row in conclusions:
        if row.get("claim_role") != "final":
            findings.append(f"scored_conclusion_must_be_final:{row.get('conclusion_id')}")
        if not answer(row.get("statement")) or not answer(row.get("expected")):
            findings.append(f"concrete_final_answer_required:{row.get('conclusion_id')}")

    def numeric_target_fields(value: Any) -> bool:
        if isinstance(value, dict):
            return any(k in {"target", "tolerance", "absolute_tolerance", "relative_tolerance",
                             "numeric_threshold", "numeric_range", "error_threshold"}
                       or numeric_target_fields(v) for k, v in value.items())
        return isinstance(value, list) and any(numeric_target_fields(v) for v in value)

    rules = rows("scoring_rules.json", "rules")
    if policy.get("numeric_tolerances_scored") is not any(r.get("type") == "numeric" for r in rules):
        findings.append("numeric_policy_must_match_conclusion_rules")
    by_rule = {item["rule_ids"][0]: item for item in rubric}
    by_id = {str(item.get("conclusion_id")): item for item in conclusions}
    if len(by_id) != len(conclusions) or set(by_id) != {r["id"] for r in rubric}:
        findings.append("final_conclusion_rubric_coverage_mismatch")
    for row in rules:
        identifier = row["rule_id"]
        item = by_rule[identifier]
        conclusion = by_id.get(item["id"], {})
        if (row.get("reference_id") != item["id"] or item["description"] != conclusion.get("statement")
                or item["evidence_ids"] != conclusion.get("evidence_ids") or not item["required_for_success"]):
            findings.append(f"final_conclusion_rubric_binding_mismatch:{identifier}")
        if not answer(row.get("expected")):
            findings.append(f"concrete_final_rule_answer_required:{identifier}")
        binding = row.get("binding")
        if not isinstance(binding, dict) or not binding.get("comparison"):
            findings.append(f"scoring_rule_binding_incomplete:{identifier}")
            continue
        paths = binding.get("artifact_paths")
        fields = binding.get("fields")
        if (not isinstance(paths, list) or "report/results.json" not in paths
                or any(path not in submission.get("required_files", []) for path in paths)):
            findings.append(f"scoring_rule_artifact_binding_invalid:{identifier}")
        if not isinstance(fields, list) or not fields or not all(
            _required_selector(submission.get("result_schema", {}), field) for field in fields
        ):
            findings.append(f"binding_field_not_in_required_schema:{identifier}")
            continue
        if not any(field == "$.conclusions" or field.startswith("$.conclusions[") for field in fields):
            findings.append(f"final_conclusion_binding_required:{identifier}")
        if row["type"] == "numeric":
            if "$.evidence[*].quantities[*].value" not in fields:
                findings.append(f"numeric_evidence_binding_required:{identifier}")
            for key in ("quantity", "reference_state", "conditions", "comparison_scope",
                        "tolerance_rationale", "method_difference_policy"):
                if not isinstance(row.get(key), str) or not row[key].strip():
                    findings.append(f"numeric_comparison_missing:{identifier}:{key}")
        elif numeric_target_fields(row) or not row.get("partial_credit"):
            findings.append(f"qualitative_conclusion_rule_invalid:{identifier}")
    if scoring.get("total_points") != 100:
        findings.append("final_conclusion_total_must_be_100")
    aggregation = scoring.get("aggregation")
    if (not isinstance(aggregation, dict) or aggregation.get("research_quality_points") != 0
            or aggregation.get("final_conclusion_points") != 100):
        findings.append("final_conclusion_only_aggregation_required")
    return findings
