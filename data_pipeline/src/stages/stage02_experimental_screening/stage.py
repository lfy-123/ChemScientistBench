"""Stage02: classify original experimental papers for mechanism routing.

Stage02 does not construct a mechanism, workflow, task, schema, or evaluator.
It only supplies the low-cost experimental/originality gate and advisory
mechanism cues consumed by Stage03.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
)
from src.stages.stage02_experimental_screening.experiment import (
    STAGE02_MECHANISM_VERSION,
    run_experimental_stage02,
)

STAGE02_IMPLEMENTATION_VERSION = "author-computation-stage02/v1-20261013"
CONTENT_CONFIRMATION_DECISIONS = {"experiment_led_hybrid", "non_experimental_article"}
DECISIONS = {
    "experimental_only",
    "experiment_led_hybrid",
    "non_experimental_article",
    "uncertain",
}


def run_stage02(
    *,
    papers: list[dict[str, Any]],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    model: Any,
    workspace: Path,
    run_id: str,
    on_result: Any | None = None,
) -> dict[str, Any]:
    assert_pipeline_contract(config, stage="Stage02")
    return run_experimental_stage02(
        papers=papers,
        documents=documents,
        config=config,
        model=model,
        workspace=workspace,
        run_id=run_id,
        on_result=on_result,
    )


__all__ = [
    "PIPELINE_MODE",
    "TASK_TYPE",
    "TASK_ARCHETYPE",
    "STAGE02_IMPLEMENTATION_VERSION",
    "STAGE02_MECHANISM_VERSION",
    "CONTENT_CONFIRMATION_DECISIONS",
    "DECISIONS",
    "run_stage02",
]
