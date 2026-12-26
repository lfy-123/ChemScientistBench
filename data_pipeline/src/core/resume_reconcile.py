"""Dependency reconciliation for native proposed-mechanism resume state.

This module operates only on work items already recorded by the current
pipeline contract.  It intentionally does not import historical JSON/JSONL
runs or project old checkpoint schemas into the new mechanism pipeline.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.config import load_config
from src.contracts import assert_pipeline_contract, write_json
from src.core.io import read_jsonl
from src.core.resume import (
    FINAL_STATUSES,
    ResumeStateStore,
    document_input_fingerprint,
    paper_input_fingerprint,
    scientific_stage_fingerprints,
)


def reconcile_dependencies(
    run_root: str | Path,
    store: ResumeStateStore,
    *,
    stop_stage: str = "stage05",
) -> dict[str, Any]:
    """Create missing pending work from current-contract recorded results."""

    root = Path(run_root).expanduser().resolve()
    stop_index = int(stop_stage.removeprefix("stage"))
    for batch_dir in sorted((root / "batches").glob("batch-[0-9][0-9][0-9][0-9]")):
        config_path = root / "configs" / f"{batch_dir.name}.json"
        if not config_path.is_file():
            continue
        frozen = store.root / "config_snapshots" / f"{batch_dir.name}.json"
        if frozen.is_file():
            config = json.loads(frozen.read_text(encoding="utf-8"))
            assert_pipeline_contract(config, stage=f"resume snapshot {batch_dir.name}")
        else:
            config = load_config(config_path)
        fingerprints = scientific_stage_fingerprints(config)
        package_papers = _read_optional_jsonl(
            batch_dir / "stage_01_document_preparation" / "package" / "papers.jsonl"
        )
        package_documents = _read_optional_jsonl(
            batch_dir / "stage_01_document_preparation" / "package" / "documents.jsonl"
        )
        normalized_documents = (
            _read_optional_jsonl(batch_dir / "stage_01_document_preparation" / "documents.jsonl")
            or package_documents
        )
        package_by_id = {str(row["paper_id"]): row for row in package_papers}
        documents_by_paper: dict[str, list[dict[str, Any]]] = {}
        for document in package_documents:
            documents_by_paper.setdefault(str(document["paper_id"]), []).append(document)

        current_cache: dict[str, dict[tuple[str, str], dict[str, Any]]] = {}

        def current_item(
            stage: str,
            paper_id: str,
            document_id: str | None = None,
            *,
            _cache=current_cache,
            _batch_name=batch_dir.name,
        ):
            if stage not in _cache:
                _cache[stage] = {
                    (str(item["paper_id"]), str(item.get("document_id") or "")): item
                    for item in store.current_work_items(outer_batch_id=_batch_name, stage=stage)
                }
            return _cache[stage].get((paper_id, document_id or ""))

        for paper_id in package_by_id:
            package_item = current_item("stage01_package", paper_id)
            if not package_item or package_item["status"] != "forwarded":
                continue
            for document in documents_by_paper.get(paper_id, []):
                _ensure_pending(
                    store,
                    batch_dir.name,
                    "stage01",
                    paper_id,
                    str(document["document_id"]),
                    fingerprints["stage01"],
                    document_input_fingerprint(document),
                    existing=current_item("stage01", paper_id, str(document["document_id"])),
                )

        if stop_index < 2:
            continue
        stage01_papers = _paper_work_results(store, batch_dir.name, "stage01")
        for paper_id, row in stage01_papers.items():
            if not row.get("passed"):
                continue
            docs = [item for item in normalized_documents if str(item.get("paper_id")) == paper_id]
            _ensure_pending(
                store,
                batch_dir.name,
                "stage02",
                paper_id,
                None,
                fingerprints["stage02"],
                paper_input_fingerprint(row, docs),
                existing=current_item("stage02", paper_id),
            )

        if stop_index < 3:
            continue
        stage02 = _paper_work_results(store, batch_dir.name, "stage02")
        for paper_id, row in stage02.items():
            if row.get("passed"):
                _ensure_pending(
                    store,
                    batch_dir.name,
                    "stage03",
                    paper_id,
                    None,
                    fingerprints["stage03"],
                    paper_input_fingerprint(row, []),
                    existing=current_item("stage03", paper_id),
                )

        if stop_index < 4:
            continue
        stage03 = _paper_work_results(store, batch_dir.name, "stage03")
        normalized_by_paper: dict[str, list[dict[str, Any]]] = {}
        for document in normalized_documents:
            if document.get("decision") == "pass":
                normalized_by_paper.setdefault(str(document["paper_id"]), []).append(document)
        for paper_id, row in stage03.items():
            if not row.get("passed"):
                continue
            for document in normalized_by_paper.get(paper_id, []):
                _ensure_pending(
                    store,
                    batch_dir.name,
                    "stage04",
                    paper_id,
                    str(document["document_id"]),
                    fingerprints["stage04"],
                    document_input_fingerprint(document),
                    existing=current_item("stage04", paper_id, str(document["document_id"])),
                )

        if stop_index < 5:
            continue
        stage04 = _paper_work_results(store, batch_dir.name, "stage04")
        deep_documents_by_paper: dict[str, list[dict[str, Any]]] = {}
        for document in store.current_results(outer_batch_id=batch_dir.name, stage="stage04"):
            if document.get("document_id"):
                deep_documents_by_paper.setdefault(str(document.get("paper_id")), []).append(
                    document
                )
        for paper_id, row in stage04.items():
            if not row.get("passed") or row.get("document_id"):
                continue
            deep_docs = deep_documents_by_paper.get(paper_id, [])
            fingerprint = paper_input_fingerprint(row, deep_docs)
            for stage in ("stage05_boundary_reviewer", "stage05_feasibility_judge", "stage05"):
                _ensure_pending(
                    store,
                    batch_dir.name,
                    stage,
                    paper_id,
                    None,
                    fingerprints[stage],
                    fingerprint,
                    existing=current_item(stage, paper_id),
                )

    store.mark_blocked_by_missing_upstream(through_stage=stop_stage)
    summary = store.export_audit_files()
    write_json(store.root / "resume_plan.json", summary)
    return summary


def _ensure_pending(
    store: ResumeStateStore,
    batch: str,
    stage: str,
    paper_id: str,
    document_id: str | None,
    config_hash: str,
    input_hash: str,
    *,
    existing: dict[str, Any] | None = None,
) -> None:
    if existing and str(existing.get("status")) in FINAL_STATUSES:
        if (
            str(existing.get("config_fingerprint") or "") == config_hash
            and str(existing.get("input_fingerprint") or "") == input_hash
        ):
            return
    store.plan_work(
        outer_batch_id=batch,
        stage=stage,
        paper_id=paper_id,
        document_id=document_id,
        config_fingerprint=config_hash,
        input_fingerprint=input_hash,
        allow_pending=False,
        upstream_ready=True,
    )


def _paper_work_results(
    store: ResumeStateStore, batch: str, stage: str
) -> dict[str, dict[str, Any]]:
    output: dict[str, dict[str, Any]] = {}
    for item in store.current_work_items(outer_batch_id=batch, stage=stage):
        if item.get("document_id"):
            continue
        row = json.loads(item["result_json"]) if item.get("result_json") else {}
        output[str(item["paper_id"])] = row
    return output


def _read_optional_jsonl(path: Path) -> list[dict[str, Any]]:
    return read_jsonl(path) if path.is_file() else []


__all__ = ["reconcile_dependencies"]
