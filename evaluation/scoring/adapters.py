"""Load the task-authored rubric used by the benchmark's judge."""
from dataclasses import dataclass
from typing import Any

from ..contracts.scoring_rubric import validate_rubric
from ..repository import TaskRepository, load_private_reference, load_submission_schema, load_task_package


class EvaluatorAdapterError(RuntimeError):
    pass


class EvaluatorReferenceInvalid(EvaluatorAdapterError):
    pass


@dataclass(frozen=True)
class RuntimeEvaluation:
    ground_truth: dict[str, Any]
    task_type: str
    package_content_sha256: str


def load_runtime_evaluation(*, paper_id: str, task_type: str, repository=None) -> RuntimeEvaluation:
    if repository is None:
        repository = TaskRepository(selected={(task_type, paper_id)})
    package = load_task_package(paper_id=paper_id, task_type=task_type, repository=repository)
    reference = load_private_reference(
        paper_id=paper_id, task_type=task_type, evaluator_context=True, repository=repository
    )
    submission = load_submission_schema(paper_id=paper_id, task_type=task_type, repository=repository)
    try:
        validate_rubric(reference["scoring_rules.json"])
        ground_truth = {
            "score_max": 100,
            "reference_evidence": reference,
            "expected_structured_output": submission["required_files"],
        }
    except (KeyError, TypeError, ValueError) as exc:
        raise EvaluatorReferenceInvalid(
            f"evaluator files cannot be adapted: {type(exc).__name__}: {exc}"
        ) from exc
    return RuntimeEvaluation(ground_truth, task_type, package.package_content_sha256)


__all__ = ["EvaluatorAdapterError", "EvaluatorReferenceInvalid", "RuntimeEvaluation", "load_runtime_evaluation"]
