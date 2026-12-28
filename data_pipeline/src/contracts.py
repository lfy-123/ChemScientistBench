from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PIPELINE_CONTRACT = "researchchembench-data-pipeline/v2"
SCHEMA_VERSION = "2.0"

# Stage01--05 retain their scientific selection contract. Stage06--07 project
# that shared evidence into independently generated and audited task modes.
from src.core.io import read_json as read_json, write_json as write_json
from src.core.io import read_jsonl as _read_jsonl
from src.stages.submission_contract import TASK_MODES as TASK_MODES

PIPELINE_MODE = "autonomous_research"
TASK_TYPE = PIPELINE_MODE
TASK_ARCHETYPE = "author_computation_grounded_research"


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def canonical_hash(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )
    return hashlib.sha256(payload).hexdigest()


def record_header(
    *,
    run_id: str,
    stage: str,
    paper_id: str | None = None,
    document_id: str | None = None,
) -> dict[str, Any]:
    return {
        "pipeline_contract": PIPELINE_CONTRACT,
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "stage": stage,
        "paper_id": paper_id,
        "document_id": document_id,
        "created_at": now_utc(),
    }


def evidence_id(document_id: str, block_index: int, text: str) -> str:
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    return f"ev_{document_id}_{block_index:06d}_{digest}"


def safe_component(value: str) -> str:
    cleaned = "".join(
        character if character.isalnum() or character in "-_" else "_" for character in value
    )
    return cleaned[:180] or "record"


def write_jsonl(path: str | Path, rows: list[dict[str, Any]]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
    temporary.replace(target)


def read_jsonl(path: str | Path) -> list[dict[str, Any]]:
    return _read_jsonl(path) if Path(path).is_file() else []


def stage_run_status(records):
    if not records:
        return "not_applicable"
    failures = sum(row.get("processing_status") == "failed" for row in records)
    if failures == len(records):
        return "infrastructure_failed"
    if failures:
        return "completed_with_errors"
    return "completed"


def decision_counts(rows: list[dict[str, Any]], key: str = "decision") -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        decision = str(row.get(key) or "missing")
        counts[decision] = counts.get(decision, 0) + 1
    return dict(sorted(counts.items()))


def assert_pipeline_contract(
    value: dict[str, Any], *, stage: str | None = None
) -> None:
    """Fail closed unless a record carries the sole pipeline contract.

    Stage-local callers pass their own section dictionaries; records pass the
    same function directly.  Missing fields are errors rather than an
    invitation to infer a historical mode.
    """

    if not isinstance(value, dict):
        raise ValueError(f"{stage or 'record'} contract must be an object")
    mode = str(value.get("pipeline_mode") or "").strip()
    task_type = str(value.get("task_type") or "").strip()
    archetype = str(value.get("task_archetype") or "").strip()
    if mode != PIPELINE_MODE:
        raise ValueError(
            f"{stage or 'record'} requires pipeline_mode={PIPELINE_MODE!r}; "
            "legacy routing is disabled"
        )
    if task_type != TASK_TYPE:
        raise ValueError(f"{stage or 'record'} requires task_type={TASK_TYPE!r}")
    if archetype != TASK_ARCHETYPE:
        raise ValueError(f"{stage or 'record'} requires task_archetype={TASK_ARCHETYPE!r}")
