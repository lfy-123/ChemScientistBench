"""Submission/scoring bindings shared with the established autonomous package format."""
from __future__ import annotations
import json
import math
import re
from pathlib import Path, PurePosixPath
from typing import Any
EVALUATION_FILES = ("reference_key_points.json", "reference_conclusions.json", "scoring_rules.json", "evidence_map.json", "critical_failures.json")
RULE_TYPES = {"numeric", "ordering", "condition", "semantic"}
CONCLUSION_SCORING_VERSION = "paper-final-conclusions/v1-20261101"


def _conclusion_scoring_findings(documents: dict[str, dict[str, Any]]) -> list[str]:
    """Enforce scoring targets; source correctness remains the scientific Judge's job."""
    findings: list[str] = []
    scoring = documents.get("scoring_rules.json", {})
    if scoring.get("schema_version") != CONCLUSION_SCORING_VERSION:
        findings.append("final_conclusion_scoring_version_required")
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
    conclusion_ids = {str(row.get("conclusion_id") or "") for row in conclusions}
    for row in conclusions:
        if row.get("claim_role") != "final":
            findings.append(f"scored_conclusion_must_be_final:{row.get('conclusion_id')}")
        if not answer(row.get("statement")) or not answer(row.get("expected")):
            findings.append(f"concrete_final_answer_required:{row.get('conclusion_id')}")

    def points(value: Any) -> bool:
        return (not isinstance(value, bool) and isinstance(value, (int, float))
                and math.isfinite(value) and value > 0)

    def numeric_target_fields(value: Any) -> bool:
        if isinstance(value, dict):
            return any(k in {"target", "tolerance", "absolute_tolerance", "relative_tolerance",
                             "numeric_threshold", "numeric_range", "error_threshold"}
                       or numeric_target_fields(v) for k, v in value.items())
        return isinstance(value, list) and any(numeric_target_fields(v) for v in value)

    rules = rows("scoring_rules.json", "rules")
    if policy.get("numeric_tolerances_scored") is not any(r.get("type") == "numeric" for r in rules):
        findings.append("numeric_policy_must_match_conclusion_rules")
    seen: set[str] = set()
    for row in rules:
        identifier = row.get("rule_id")
        reference = str(row.get("reference_id") or "")
        if reference not in conclusion_ids:
            findings.append(f"only_final_conclusions_may_be_scored:{identifier}")
        if reference in seen:
            findings.append(f"duplicate_final_conclusion_rule:{reference}")
        seen.add(reference)
        if row.get("type") == "numeric":
            target = row.get("target")
            if (row.get("comparison_mode") != "quantitative" or isinstance(target, bool)
                    or not isinstance(target, (int, float)) or not math.isfinite(target)
                    or not points(row.get("tolerance"))):
                findings.append(f"invalid_quantitative_conclusion:{identifier}")
            for key in ("quantity", "unit", "reference_state", "conditions", "comparison_scope",
                        "tolerance_rationale", "method_difference_policy"):
                if not isinstance(row.get(key), str) or not row[key].strip():
                    findings.append(f"numeric_comparison_missing:{identifier}:{key}")
        elif (row.get("type") not in {"semantic", "ordering", "condition"}
                or row.get("comparison_mode") != "qualitative" or numeric_target_fields(row)):
            findings.append(f"qualitative_conclusion_rule_required:{identifier}")
        if row.get("credit_category") != "final_conclusion":
            findings.append(f"final_conclusion_credit_category_required:{identifier}")
        if not answer(row.get("expected")):
            findings.append(f"concrete_final_rule_answer_required:{identifier}")
        if not points(row.get("max_points")):
            findings.append(f"positive_final_conclusion_weight_required:{identifier}")
        if not isinstance(row.get("partial_credit_criteria"), str) or not row["partial_credit_criteria"].strip():
            findings.append(f"final_conclusion_partial_credit_required:{identifier}")
        binding = row.get("binding")
        fields = binding.get("fields") if isinstance(binding, dict) else []
        if row.get("type") == "numeric":
            paths = binding.get("artifact_paths") if isinstance(binding, dict) else []
            if (not isinstance(paths, list) or "report/results.json" not in paths
                    or not isinstance(fields, list) or "$.evidence[*].quantities[*].value" not in fields):
                findings.append(f"numeric_evidence_binding_required:{identifier}")
        if not isinstance(fields, list) or not any(
            isinstance(f, str) and (f == "$.conclusions" or f.startswith("$.conclusions[")
                                   or f.startswith("$.conclusions.")) for f in fields
        ):
            findings.append(f"final_conclusion_binding_required:{identifier}")
    if scoring.get("total_points") != 100 or isinstance(scoring.get("total_points"), bool):
        findings.append("final_conclusion_total_must_be_100")
    if rules and all(points(row.get("max_points")) for row in rules):
        if not math.isclose(sum(row["max_points"] for row in rules), 100, rel_tol=0, abs_tol=1e-8):
            findings.append("final_conclusion_weights_must_sum_to_100")
    aggregation = scoring.get("aggregation")
    if (not isinstance(aggregation, dict) or aggregation.get("research_quality_points") != 0
            or aggregation.get("final_conclusion_points") != 100):
        findings.append("final_conclusion_only_aggregation_required")
    return findings
def _read_object(path):
    value=json.loads(path.read_text())
    if not isinstance(value,dict): raise ValueError("expected object")
    return value
def _has_value(value):
    return value is not None and value != "" and value != [] and value != {}
def _safe_path(value):
    if not isinstance(value,str) or not value or "\\" in value or "\x00" in value: return None
    p=PurePosixPath(value)
    return p.as_posix() if not p.is_absolute() and ".." not in p.parts else None

def _merge_schema_nodes(base: dict[str, Any], branch: dict[str, Any]) -> dict[str, Any]:
    """Merge one local JSON-Schema choice with its surrounding constraints."""

    merged = dict(base)
    for key, value in branch.items():
        if key == "required" and isinstance(value, list):
            inherited = merged.get(key)
            values = [*(inherited if isinstance(inherited, list) else []), *value]
            merged[key] = list(dict.fromkeys(values))
        elif key == "properties" and isinstance(value, dict):
            properties = dict(merged.get(key) or {})
            for name, child in value.items():
                prior = properties.get(name)
                properties[name] = (
                    _merge_schema_nodes(prior, child)
                    if isinstance(prior, dict) and isinstance(child, dict)
                    else child
                )
            merged[key] = properties
        elif key == "items" and isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge_schema_nodes(merged[key], value)
        else:
            merged[key] = value
    return merged


def _schema_choice_variants(schema: Any) -> list[dict[str, Any]]:
    """Expand local ``oneOf``/``anyOf`` choices while retaining shared constraints."""

    if not isinstance(schema, dict):
        return []
    for keyword in ("oneOf", "anyOf"):
        branches = schema.get(keyword)
        if isinstance(branches, list) and branches:
            base = {key: value for key, value in schema.items() if key != keyword}
            variants: list[dict[str, Any]] = []
            for branch in branches:
                if isinstance(branch, dict):
                    variants.extend(_schema_choice_variants(_merge_schema_nodes(base, branch)))
            return variants
    return [schema]


def _schema_selector_target(schema: Any, selector: str) -> tuple[bool, dict[str, Any] | None, bool]:
    """Resolve a simple JSONPath across ordinary and branch-based schemas."""

    if selector == "$":
        return True, schema if isinstance(schema, dict) else None, True
    if not selector.startswith("$."):
        return False, None, False

    states: list[tuple[dict[str, Any], bool]] = [
        (schema, True) for schema in _schema_choice_variants(schema)
    ]
    for raw_token in selector[2:].split("."):
        token = raw_token.split("[", 1)[0]
        if not token:
            return False, None, False
        next_states: list[tuple[dict[str, Any], bool]] = []
        for current, required_chain in states:
            object_variants: list[dict[str, Any]] = []
            for variant in _schema_choice_variants(current):
                if variant.get("type") == "array":
                    object_variants.extend(_schema_choice_variants(variant.get("items")))
                else:
                    object_variants.append(variant)
            for object_schema in object_variants:
                properties = object_schema.get("properties")
                if not isinstance(properties, dict) or token not in properties:
                    continue
                required = object_schema.get("required")
                child_required = isinstance(required, list) and token in required
                child = properties[token]
                if not isinstance(child, dict):
                    continue
                if "[" in raw_token:
                    for array_schema in _schema_choice_variants(child):
                        if array_schema.get("type") != "array":
                            continue
                        next_states.extend(
                            (item, required_chain and child_required)
                            for item in _schema_choice_variants(array_schema.get("items"))
                        )
                else:
                    next_states.extend(
                        (variant, required_chain and child_required)
                        for variant in _schema_choice_variants(child)
                    )
        if not next_states:
            return False, None, False
        states = next_states

    targets = [target for target, _required in states]
    target = targets[0] if len(targets) == 1 else {"anyOf": targets}
    return True, target, any(required for _target, required in states)



def _numeric_target_usable(target: dict[str, Any] | None) -> bool | None:
    """Classify an explicitly resolved target for a numeric scoring binding."""

    if target is None:
        return None
    declared = target.get("type")
    types = set(declared) if isinstance(declared, list) else {declared}
    types.discard(None)
    if types & {"number", "integer"}:
        return True
    if types:
        return False
    alternatives = target.get("anyOf") or target.get("oneOf")
    if isinstance(alternatives, list):
        classified = [
            _numeric_target_usable(row if isinstance(row, dict) else None) for row in alternatives
        ]
        if True in classified:
            return True
        if classified and all(value is False for value in classified):
            return False
    return None


def _evaluation_findings(
    directory: Path,
    *,
    paper_id: str,
    submission: dict[str, Any],
    mode: str,
) -> tuple[list[str], list[str]]:
    findings: list[str] = []
    diagnostics: list[str] = []
    documents: dict[str, dict[str, Any]] = {}
    for name in EVALUATION_FILES:
        path = directory / name
        if not path.is_file():
            findings.append(f"{mode}:evaluation_file_missing:{name}")
            continue
        try:
            documents[name] = _read_object(path)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            findings.append(f"{mode}:evaluation_json_invalid:{name}:{type(exc).__name__}")
            continue
        if documents[name].get("paper_id") != paper_id:
            findings.append(f"{mode}:evaluation_paper_id_mismatch:{name}")

    key_points = documents.get("reference_key_points.json", {}).get("items")
    conclusions = documents.get("reference_conclusions.json", {}).get("items")
    rules = documents.get("scoring_rules.json", {}).get("rules")
    evidence = documents.get("evidence_map.json", {}).get("evidence")
    failures = documents.get("critical_failures.json", {}).get("items")
    for label, rows in (
        ("key_points", key_points),
        ("conclusions", conclusions),
        ("rules", rules),
        ("evidence", evidence),
        ("critical_failures", failures),
    ):
        if not isinstance(rows, list) or not rows:
            findings.append(f"{mode}:evaluation_{label}_empty")
    key_points = key_points if isinstance(key_points, list) else []
    conclusions = conclusions if isinstance(conclusions, list) else []
    rules = rules if isinstance(rules, list) else []
    evidence = evidence if isinstance(evidence, list) else []

    key_ids: set[str] = set()
    conclusion_ids: set[str] = set()
    used_evidence: set[str] = set()
    for label, id_field, rows in (
        ("key_point", "key_point_id", key_points),
        ("conclusion", "conclusion_id", conclusions),
    ):
        known = key_ids if label == "key_point" else conclusion_ids
        for row in rows:
            if not isinstance(row, dict):
                findings.append(f"{mode}:{label}_not_object")
                continue
            identifier = str(row.get(id_field) or "").strip()
            if not identifier or identifier in known:
                findings.append(f"{mode}:{label}_id_invalid")
            known.add(identifier)
            if not _has_value(row.get("statement")):
                findings.append(f"{mode}:{label}_statement_invalid:{identifier or 'missing'}")
            if not _has_value(row.get("expected")):
                findings.append(f"{mode}:{label}_expected_missing:{identifier or 'missing'}")
            evidence_ids = row.get("evidence_ids")
            if not isinstance(evidence_ids, list) or not evidence_ids:
                findings.append(f"{mode}:{label}_evidence_missing:{identifier or 'missing'}")
            else:
                used_evidence.update(str(item) for item in evidence_ids)
            if label == "conclusion":
                supports = row.get("supporting_key_point_ids")
                if not isinstance(supports, list) or not supports:
                    findings.append(f"{mode}:conclusion_support_missing:{identifier or 'missing'}")
                else:
                    for key_id in supports:
                        if key_id not in key_ids:
                            findings.append(
                                f"{mode}:conclusion_unknown_key_point:{identifier}:{key_id}"
                            )
    if conclusions and not any(
        isinstance(row, dict) and row.get("claim_role") == "final" for row in conclusions
    ):
        findings.append(f"{mode}:final_conclusion_missing")

    evidence_ids = {
        str(row.get("evidence_id"))
        for row in evidence
        if isinstance(row, dict) and row.get("evidence_id") and _has_value(row.get("source"))
    }
    for evidence_id in sorted(used_evidence - evidence_ids):
        findings.append(f"{mode}:evidence_reference_missing:{evidence_id}")

    required_files = submission.get("required_files")
    required = {
        path
        for value in (required_files if isinstance(required_files, list) else [])
        if (path := _safe_path(value))
    }
    result_schema = submission.get("result_schema")
    result_schema = result_schema if isinstance(result_schema, dict) else {}
    covered: set[str] = set()
    rule_ids: set[str] = set()
    valid_references = conclusion_ids
    for row in rules:
        if not isinstance(row, dict):
            findings.append(f"{mode}:scoring_rule_not_object")
            continue
        rule_id = str(row.get("rule_id") or "").strip()
        reference_id = str(row.get("reference_id") or "").strip()
        rule_type = str(row.get("type") or "").strip()
        if not rule_id or rule_id in rule_ids:
            findings.append(f"{mode}:scoring_rule_id_invalid")
        rule_ids.add(rule_id)
        if reference_id not in valid_references:
            findings.append(f"{mode}:scoring_rule_reference_invalid:{rule_id or 'missing'}")
        else:
            covered.add(reference_id)
        if rule_type not in RULE_TYPES:
            findings.append(f"{mode}:scoring_rule_type_invalid:{rule_id or 'missing'}")
        elif rule_type == "numeric":
            target = row.get("target")
            if isinstance(target, bool) or not isinstance(target, (int, float)):
                findings.append(f"{mode}:numeric_rule_target_not_number:{rule_id or 'missing'}")
            for field_name in ("unit", "tolerance"):
                if not _has_value(row.get(field_name)):
                    findings.append(
                        f"{mode}:numeric_rule_{field_name}_missing:{rule_id or 'missing'}"
                    )
            diagnostics.append(
                f"{mode}:tolerance_requires_scientific_review:{rule_id or 'missing'}"
            )
        elif not _has_value(row.get("expected")):
            findings.append(f"{mode}:scoring_rule_expected_missing:{rule_id or 'missing'}")
        binding = row.get("binding")
        if not isinstance(binding, dict):
            findings.append(f"{mode}:scoring_rule_binding_missing:{rule_id or 'missing'}")
            continue
        paths = binding.get("artifact_paths")
        fields = binding.get("fields")
        comparison = str(binding.get("comparison") or "").strip()
        if (
            not isinstance(paths, list)
            or not paths
            or not isinstance(fields, list)
            or not fields
            or not comparison
        ):
            findings.append(f"{mode}:scoring_rule_binding_incomplete:{rule_id or 'missing'}")
            continue
        for value in paths:
            path = _safe_path(value)
            if path is None or path not in required:
                findings.append(
                    f"{mode}:binding_artifact_undeclared:{rule_id or 'missing'}:{value}"
                )
        primary = str(submission.get("primary_result_file") or "")
        if primary in paths:
            numeric_targets: list[bool | None] = []
            for selector in fields:
                if not isinstance(selector, str):
                    findings.append(
                        f"{mode}:binding_field_not_in_schema:{rule_id or 'missing'}:{selector}"
                    )
                    continue
                represented, target, required_chain = _schema_selector_target(
                    result_schema, selector
                )
                if not represented:
                    findings.append(
                        f"{mode}:binding_field_not_in_schema:{rule_id or 'missing'}:{selector}"
                    )
                    continue
                if not required_chain:
                    findings.append(
                        f"{mode}:binding_field_not_required:{rule_id or 'missing'}:{selector}"
                    )
                if rule_type == "numeric":
                    numeric_targets.append(_numeric_target_usable(target))
            if (
                rule_type == "numeric"
                and numeric_targets
                and True not in numeric_targets
                and None not in numeric_targets
            ):
                findings.append(
                    f"{mode}:numeric_rule_binding_not_numeric_leaf:{rule_id or 'missing'}"
                )
    for reference_id in sorted(valid_references - covered):
        findings.append(f"{mode}:reference_without_scoring_rule:{reference_id}")
    findings.extend(f"{mode}:{finding}" for finding in _conclusion_scoring_findings(documents))
    return findings, diagnostics


