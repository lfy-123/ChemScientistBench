"""Load the task-authored rubric used by the benchmark's judge."""
import re
from dataclasses import dataclass
from typing import Any

from ..contracts.scoring_rubric import validate_rubric
from ..repository import load_private_reference, load_submission_schema, load_task_package


class EvaluatorAdapterError(RuntimeError):
    pass


class EvaluatorReferenceInvalid(EvaluatorAdapterError):
    pass


@dataclass(frozen=True)
class RuntimeEvaluation:
    ground_truth: dict[str, Any]
    task_type: str
    package_content_sha256: str


def _judge_reference(value, field=None):
    """Normalize response instructions only, never scientific answers or evidence."""
    if isinstance(value, dict):
        return {key: _judge_reference(v, key) for key, v in value.items()}
    if isinstance(value, list):
        return [_judge_reference(v, field) for v in value]
    if not isinstance(value, str) or field not in {
        "scientific_requirements", "semantic_review_policy", "comparison", "description", "partial_credit_basis"
    }:
        return value
    value = re.sub(r"(?:Judger)?逐(?:固定科学)?份额返回component_credits[^，；。\n]*", "逐份额说明依据", value)
    value = re.sub(r"[，；]整项credit_fraction(?:填写|为)null", "", value)
    return (value
            .replace("给出credit_fraction及依据", "给出fraction及依据")
            .replace("如填写整项比例，必须与份额和一致。", "")
            .replace("使用现有claim_checks、conditions和component_credits记录，不增加阶段、字段或全题封顶", "不设全题封顶")
            .replace("not_met", "必要条件未满足")
            .replace("item's credit_fraction", "item's overall credit fraction")
            .replace("credit_fraction", "整项得分比例")
            .replace("In both the initial judgment and its review, check", "Check")
            .replace("in the existing rationale fields", "in its reason"))


def _runtime_contract(reference, submission):
    reference = _judge_reference(reference)
    document = reference["scoring_rules.json"]
    rubric = validate_rubric(document)
    return {
        "score_max": 100,
        "scientific_conclusion_rubric": rubric,
        "reference_evidence": reference,
        "rule_table": [{"rule_id": rule["rule_id"], "rule": rule, "conclusion_ids": [rule["reference_id"]]}
                       for rule in document["rules"]],
        "expected_structured_output": submission["required_files"],
        "judge_instructions": "Assess final outcomes only. Use judge_schema.json for the response format. "
                              + document.get("scientific_requirements", ""),
    }


def load_runtime_evaluation(*, paper_id: str, task_type: str, repository=None) -> RuntimeEvaluation:
    package = load_task_package(paper_id=paper_id, task_type=task_type, repository=repository)
    reference = load_private_reference(
        paper_id=paper_id, task_type=task_type, evaluator_context=True, repository=repository
    )
    submission = load_submission_schema(paper_id=paper_id, task_type=task_type, repository=repository)
    try:
        ground_truth = _runtime_contract(reference, submission)
    except (KeyError, TypeError, ValueError) as exc:
        raise EvaluatorReferenceInvalid(
            f"evaluator files cannot be adapted: {type(exc).__name__}: {exc}"
        ) from exc
    return RuntimeEvaluation(ground_truth, task_type, package.package_content_sha256)


__all__ = ["EvaluatorAdapterError", "EvaluatorReferenceInvalid", "RuntimeEvaluation", "load_runtime_evaluation"]
