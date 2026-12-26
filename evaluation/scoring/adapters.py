"""Load the task-authored rubric used by the benchmark's judge."""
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


def _runtime_contract(reference, submission):
    document = reference["scoring_rules.json"]
    rubric = validate_rubric(document)
    return {
        "score_max": 100,
        "scientific_conclusion_rubric": rubric,
        "reference_evidence": reference,
        "rule_table": [{"rule_id": rule["rule_id"], "rule": rule, "conclusion_ids": [rule["reference_id"]],
                        "association": "direct", "key_point": None, "diagnostic": None}
                       for rule in document["rules"]],
        "expected_structured_output": submission["required_files"],
        "judge_instructions": "Final outcomes only; assess pass, partial or fail under the authored rules. "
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
