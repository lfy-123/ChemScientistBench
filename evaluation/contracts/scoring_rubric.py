"""Validate authored scoring rules, outcome weights and partial credit."""
from __future__ import annotations

from decimal import Decimal
import math

ITEM_FIELDS = {
    "id", "kind", "max_score", "description", "rule_ids", "evidence_ids",
    "required_for_success",
}
LEGACY_ITEM_FIELDS = ITEM_FIELDS | {"allow_need_review", "review_triggers"}


def finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def string_list(value):
    return (isinstance(value, list) and bool(value)
            and all(nonblank(v) for v in value) and len(set(value)) == len(value))


def required_conditions(rule):
    """An unsplit authored criterion remains one condition, never a weaker summary."""
    return rule.get("required_conditions", [{"id": rule["rule_id"], "description": rule["expected"]}])


def validate_rubric(document):
    """Validate the single authored outcome rubric used by the judge."""
    rules = document.get("rules")
    if not isinstance(rules, list) or not rules:
        raise ValueError("Expected nonempty rules")
    by_rule = {}
    for rule in rules:
        if not isinstance(rule, dict) or not nonblank(rule.get("rule_id")):
            raise ValueError("Each rule requires a rule_id")
        if rule["rule_id"] in by_rule:
            raise ValueError("Duplicate rule_id")
        if rule.get("type") not in {"numeric", "semantic", "ordering", "condition"}:
            raise ValueError("Unknown rule type")
        if not nonblank(rule.get("expected")):
            raise ValueError("Each rule requires an explicit outcome criterion")
        conditions = required_conditions(rule)
        if (not isinstance(conditions, list) or not conditions
            or any(not isinstance(c, dict) or set(c) != {"id", "description"}
                   or not nonblank(c["id"]) or not nonblank(c["description"]) for c in conditions)
            or len({c["id"] for c in conditions}) != len(conditions)):
            raise ValueError("Required conditions need unique IDs and explicit scientific statements")
        if rule["type"] == "numeric" and (
            not finite_number(rule.get("target")) or not finite_number(rule.get("tolerance"))
            or rule["tolerance"] < 0 or not nonblank(rule.get("unit"))
        ):
            raise ValueError("Numeric rules require a finite target, nonnegative tolerance and unit")
        by_rule[rule["rule_id"]] = rule
    items = document.get("scientific_rubric")
    if not isinstance(items, list) or not items:
        raise ValueError("Expected a nonempty final-outcome rubric")
    ids, used, total = set(), set(), Decimal(0)
    for item in items:
        if not isinstance(item, dict) or set(item) not in (ITEM_FIELDS, LEGACY_ITEM_FIELDS):
            raise ValueError("Unexpected or missing rubric fields")
        # Preserve the paired review annotations in archived rubrics without changing points.
        if "review_triggers" in item:
            triggers = item["review_triggers"]
            if item["allow_need_review"] is not bool(triggers) or (triggers != [] and not string_list(triggers)):
                raise ValueError("Invalid archived review annotations")
        if not nonblank(item["id"]) or item["id"] in ids:
            raise ValueError("Outcome IDs must be nonempty and unique")
        if item["kind"] != "conclusion":
            raise ValueError("The rubric scores final conclusions only")
        if not nonblank(item["description"]):
            raise ValueError("Outcome description is required")
        if not finite_number(item["max_score"]) or item["max_score"] <= 0:
            raise ValueError("Rubric weights must be finite and positive")
        if not string_list(item["evidence_ids"]):
            raise ValueError("Rubric items require unique source evidence_ids")
        links = item["rule_ids"]
        if not string_list(links) or len(links) != 1 or links[0] not in by_rule or links[0] in used:
            raise ValueError("Each final outcome must own exactly one distinct known rule")
        rule = by_rule[links[0]]
        partial = rule.get("partial_credit")
        if isinstance(partial, dict) and partial.get('mode') == 'judged':
            if set(partial) not in ({'mode', 'description'}, {'mode', 'description', 'components'}) or not nonblank(partial['description']) or rule['type'] == 'numeric':
                raise ValueError('Judged partial credit needs an explicit scientific basis on a nonnumeric rule')
            if 'components' in partial:
                components = partial['components']
                condition_ids = {c['id'] for c in required_conditions(rule)}
                if (not isinstance(components, list) or not components
                    or any(not isinstance(c, dict) or set(c) != {'id', 'max_score', 'description'}
                           or not nonblank(c['id']) or not nonblank(c['description'])
                           or not finite_number(c['max_score']) or c['max_score'] <= 0 for c in components)):
                    raise ValueError('Credit components need IDs, positive finite weights and scientific descriptions')
                component_ids = [c['id'] for c in components]
                if len(set(component_ids)) != len(component_ids) or set(component_ids) - condition_ids:
                    raise ValueError('Credit components must name distinct authored required conditions')
                if sum((Decimal(str(c['max_score'])) for c in components), Decimal(0)) != Decimal(str(item['max_score'])):
                    raise ValueError('Credit component weights must sum to the outcome weight')
        elif partial is not None and (
            not isinstance(partial, dict) or set(partial) != {"score", "required_conditions", "description"}
            or rule["type"] == "numeric" or not finite_number(partial.get("score"))
            or not 0 < partial["score"] < item["max_score"]
            or not nonblank(partial.get("description"))
            or not string_list(partial.get("required_conditions"))
            or set(partial["required_conditions"]) - {c["id"] for c in required_conditions(rule)}
        ):
            raise ValueError("Partial credit needs an authored score below full credit, known conditions and a scientific criterion")
        if type(item["required_for_success"]) is not bool:
            raise ValueError("Success flag must be boolean")
        ids.add(item["id"])
        used.add(links[0])
        total += Decimal(str(item["max_score"]))
    if used != set(by_rule):
        raise ValueError("Rubric contains unscored or orphan rules")
    if abs(total - Decimal(100)) > Decimal("1e-9"):
        raise ValueError("Final-outcome weights must sum to 100")
    if not any(i["required_for_success"] for i in items):
        raise ValueError("At least one core outcome must be required for whole-case success")
    return items
