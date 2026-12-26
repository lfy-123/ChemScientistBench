"""Stage05 entry point for paper eligibility and preliminary toolbox checks."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
)

STAGE05_MECHANISM_VERSION = "author-computation-stage05/v6-public-toolbox"


def run_stage05(
    *,
    stage04_records: list[dict[str, Any]],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    boundary_model: Any,
    feasibility_model: Any,
    workspace: Path,
    run_id: str,
    on_boundary_result: Any | None = None,
    on_feasibility_result: Any | None = None,
    on_result: Any | None = None,
) -> dict[str, Any]:
    """Run the paper-only Stage05 screening contract."""

    assert_pipeline_contract(config, stage="Stage05")
    from src.stages.research_screening import run_research_stage05
    return run_research_stage05(
        stage04_records=stage04_records,
        documents=documents,
        config=config,
        boundary_model=boundary_model,
        feasibility_model=feasibility_model,
        workspace=workspace,
        run_id=run_id,
        on_boundary_result=on_boundary_result,
        on_feasibility_result=on_feasibility_result,
        on_result=on_result,
    )


__all__ = [
    "PIPELINE_MODE",
    "TASK_TYPE",
    "TASK_ARCHETYPE",
    "STAGE05_MECHANISM_VERSION",
    "run_stage05",
]
