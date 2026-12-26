"""Stage03 entry point for author-computation paper screening."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
)

from src.stages.paper_screening import STAGE03_VERSION as STAGE03_MECHANISM_VERSION

STAGE03_FORWARD_DECISIONS = {
    "pass_computational_question_candidate",
    "needs_deep_parse",
}


def run_stage03(
    *,
    stage02_records: list[dict[str, Any]],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    model: Any,
    workspace: Path,
    run_id: str,
    on_result: Any | None = None,
) -> dict[str, Any]:
    """Run the presence-only Stage03 contract."""
    assert_pipeline_contract(config, stage="Stage03")
    from src.stages.research_screening import run_research_stage03
    return run_research_stage03(
        stage02_records=stage02_records,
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
    "STAGE03_MECHANISM_VERSION",
    "STAGE03_FORWARD_DECISIONS",
    "run_stage03",
]
