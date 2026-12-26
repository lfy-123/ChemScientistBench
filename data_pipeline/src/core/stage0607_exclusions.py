"""Mandatory previously-used-paper gate for this pipeline's Stage06/07.

Read the live document on every entry; there is intentionally no disable flag
or environment override. This is submission policy, not a scientific decision.
"""
from __future__ import annotations

import hashlib
import json
import re
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

DEFAULT_DOCUMENT = Path(__file__).resolve().parents[2] / ".local" / "stage0607_exclusions.md"
POLICY_VERSION = "previously-used-paper-exclusion/v1"


class ExclusionDocumentError(ValueError):
    """Fail closed when the mandatory exclusion document is unavailable/invalid."""


class PreviouslyUsedPaperError(ValueError):
    """A selected paper has already been used for task synthesis."""


@dataclass(frozen=True)
class ExclusionList:
    path: Path
    sha256: str
    paper_ids: frozenset[str]


def load_exclusions() -> ExclusionList:
    path = DEFAULT_DOCUMENT
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        raise ExclusionDocumentError(f"Required Stage06/07 exclusion document unreadable: {path}: {exc}") from exc
    headers = re.findall(r"去重后共\s*\*\*(\d+)\s*个\s*paper_id\*\*", text)
    rows = re.findall(r"^\|\s*(\d+)\s*\|\s*`?(paper_[0-9a-f]{16})`?\s*\|\s*$", text, re.M)
    ids = [paper for _, paper in rows]
    numbered_rows = re.findall(r"^\|\s*\d+\s*\|.*$", text, re.M)
    tokens = re.findall(r"\bpaper_[0-9a-f]{16}\b", text)
    if (len(headers) != 1 or not rows or int(headers[0]) != len(rows)
            or len(set(ids)) != len(ids) or len(numbered_rows) != len(rows)
            or [int(index) for index, _ in rows] != list(range(1, len(rows) + 1))
            or set(tokens) != set(ids)):
        raise ExclusionDocumentError(
            f"Invalid Stage06/07 exclusion document (count, numbering or paper_id table): {path}"
        )
    return ExclusionList(path.resolve(), hashlib.sha256(raw).hexdigest(), frozenset(ids))


def filter_paper_ids(paper_ids: Iterable[str], *, workspace: Path, entrypoint: str,
                     exclusions: ExclusionList | None = None) -> tuple[list[str], dict]:
    policy = exclusions if exclusions is not None else load_exclusions()
    ids = list(paper_ids)
    if any(not isinstance(paper, str) or not paper.strip() for paper in ids):
        raise ValueError("Stage06/07 input requires a nonempty paper_id")
    ids = sorted(set(ids))
    excluded = sorted(set(ids) & policy.paper_ids)
    eligible = sorted(set(ids) - policy.paper_ids)
    receipt = {
        "schema_version": POLICY_VERSION,
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "entrypoint": entrypoint, "match_key": "paper_id",
        "exclusion_document": str(policy.path),
        "exclusion_document_sha256": policy.sha256,
        "exclusion_document_count": len(policy.paper_ids),
        "input_count": len(ids), "eligible_count": len(eligible),
        "excluded_count": len(excluded),
        "eligible_paper_ids": eligible, "excluded_paper_ids": excluded,
    }
    directory = Path(workspace) / "_stage0607_exclusion_checks"
    directory.mkdir(parents=True, exist_ok=True)
    name = f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}-{uuid.uuid4().hex}.json"
    path = directory / name
    receipt["receipt_path"] = str(path.resolve())
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)
    return eligible, receipt


def require_unused(paper_ids: Iterable[str], *, workspace: Path, entrypoint: str) -> dict:
    _, receipt = filter_paper_ids(paper_ids, workspace=workspace, entrypoint=entrypoint)
    if receipt["excluded_count"]:
        raise PreviouslyUsedPaperError(
            "Stage06/07 blocked: previously used paper_id(s): "
            + ", ".join(receipt["excluded_paper_ids"])
            + f"; exclusion receipt: {receipt['receipt_path']}"
        )
    return receipt


def filter_stage_rows(rows: Iterable[dict], *, workspace: Path, stage: str) -> tuple[list[dict], dict]:
    rows = list(rows)
    eligible, receipt = filter_paper_ids(
        [row.get("paper_id") for row in rows], workspace=workspace, entrypoint=stage,
    )
    keep = set(eligible)
    return [row for row in rows if row["paper_id"] in keep], receipt


def excluded_stage_result(receipt: dict) -> dict:
    # Do not overwrite historical build/audit artifacts or call an agent when
    # the entire input was excluded. The separate receipt explains the skip.
    return {"records": [], "summary": {
        "papers": 0, "decisions": {}, "paper_ids": [],
        "provisional_constructed": 0, "approved": 0, "approved_with_repairs": 0,
        "publish_ready": 0, "technical_blocked": 0, "scientific_rejection": 0,
        "rejected_scientific_unrepairable": 0, "ready_tasks": 0, "all_modes_ready": 0,
        "models_returned": [], "fallback_used": False,
        "status": "no_eligible_papers", "previously_used_exclusion": receipt,
    }}
