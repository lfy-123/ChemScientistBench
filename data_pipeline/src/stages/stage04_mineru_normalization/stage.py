"""Stage 04: normalize Stage 03 passes with high-quality MinerU parsing."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import shutil
from pathlib import Path
from typing import Any

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
    canonical_hash,
    decision_counts,
    read_jsonl,
    record_header,
    write_json,
    write_jsonl,
)
from src.core.io import sha256_file
from src.core.role_boundaries import (
    ROLE_BOUNDARY_SCHEMA,
    STAGE04_CONTRACT_VERSION,
    build_stage04_completeness,
)
from src.integrations.mineru import run_mineru_queue
from src.stages.stage01_document_preparation.normalization import (
    STRUCTURED_NORMALIZATION_VERSION,
    assess_text_quality,
    materialize_document,
)
from src.stages.stage03_toolbox_resource_gate.stage import STAGE03_FORWARD_DECISIONS

STAGE04_MECHANISM_VERSION = "author-computation-stage04/v2-20261014"


def run_stage04(
    *,
    stage03_records: list[dict[str, Any]],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    workspace: Path,
    run_id: str,
    document_ids: set[str] | None = None,
    existing_deep_documents: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    assert_pipeline_contract(config, stage="Stage04")
    for index, row in enumerate(stage03_records):
        if not isinstance(row, dict):
            raise ValueError(f"Stage04 Stage03 record {index} is not an object")
        try:
            assert_pipeline_contract(row, stage=f"Stage04 Stage03 record {index}")
        except ValueError as exc:
            raise ValueError("Stage04 received a non-mechanism Stage03 record") from exc
    stale = [
        str(row.get("paper_id") or "")
        for row in stage03_records
        if row.get("passed")
        and (
            row.get("pipeline_mode") != PIPELINE_MODE
            or row.get("task_type") != TASK_TYPE
            or row.get("task_archetype") != TASK_ARCHETYPE
            or row.get("decision") not in STAGE03_FORWARD_DECISIONS
        )
    ]
    if stale:
        raise ValueError(
            "Stage04 received non-mechanism or legacy Stage03 records: " + ",".join(stale[:8])
        )
    stage_root = workspace / "stage_04_mineru_deep_normalization"
    records = copy.deepcopy(stage03_records)
    records, deep_documents, deep_attempts = _deep_normalize_passed_papers(
        records=records,
        documents=documents,
        config=config,
        stage_root=stage_root,
        run_id=run_id,
        document_ids=document_ids,
        existing_deep_documents=existing_deep_documents or [],
    )
    completeness_rows = [
        row.get("stage04_completeness")
        for row in records
        if isinstance(row.get("stage04_completeness"), dict)
    ]
    mineru_queue_manifest = read_jsonl(
        stage_root / "deep_normalization" / "mineru_queue_manifest.jsonl"
    )
    write_jsonl(stage_root / "decisions.jsonl", records)
    summary = {
        **record_header(run_id=run_id, stage="stage04"),
        "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE,
        "task_archetype": TASK_ARCHETYPE,
        "papers": len(records),
        "input_passed": sum(
            row.get("gate_decision", row.get("decision")) in STAGE03_FORWARD_DECISIONS
            for row in records
        ),
        "passed": sum(bool(row.get("passed")) for row in records),
        "decisions": decision_counts(records),
        "deep_normalized_documents": sum(
            row.get("selected_parser") == "mineru" and row.get("decision") == "pass"
            for row in deep_documents
        ),
        "deep_parse_failed_papers": sum(
            row.get("decision") == "deep_parse_failed" for row in records
        ),
        "mineru_queue_documents": len(mineru_queue_manifest),
        "mineru_queue_papers": len(
            {str(row.get("paper_id")) for row in mineru_queue_manifest if row.get("paper_id")}
        ),
        "mineru_queue_manifest_hash": canonical_hash(mineru_queue_manifest),
        "mineru_intermediate_bytes_removed": sum(
            int(
                ((row.get("deep_normalization") or {}).get("intermediate_cleanup") or {}).get(
                    "bytes_removed", 0
                )
            )
            for row in deep_documents
        ),
        "role_boundary_schema": ROLE_BOUNDARY_SCHEMA,
        "stage04_contract_version": STAGE04_CONTRACT_VERSION,
        "completeness_statuses": decision_counts(
            [{"decision": row.get("parse_status", "unknown")} for row in completeness_rows]
        ),
        "complete_parse_rate": (
            sum(row.get("parse_status") == "complete" for row in completeness_rows)
            / len(completeness_rows)
            if completeness_rows
            else 0.0
        ),
    }
    write_json(stage_root / "stage_summary.json", summary)
    return {
        "records": records,
        "documents": deep_documents,
        "deep_parse_attempts": deep_attempts,
        "summary": summary,
    }


def _deep_normalize_passed_papers(
    *,
    records,
    documents,
    config,
    stage_root,
    run_id,
    document_ids=None,
    existing_deep_documents=None,
):
    mineru = config.get("mineru") or {}
    passed_ids = {row["paper_id"] for row in records if row.get("passed")}
    selected = [
        row
        for row in documents
        if row.get("paper_id") in passed_ids and row.get("decision") == "pass"
    ]
    selected_by_id = {str(row["document_id"]): row for row in selected}
    reusable = [
        *(existing_deep_documents or []),
        *_load_reusable_deep_documents([stage_root / "deep_normalization/documents.jsonl"], selected_by_id),
        *_load_reusable_deep_documents(mineru.get("reuse_document_roots") or [], selected_by_id),
    ]
    reusable_by_id = {
        str(row.get("document_id")): row
        for row in reusable
        if _reusable_deep_document(row, selected_by_id)
    }
    selected_ids = set(selected_by_id)
    requested_ids = (
        selected_ids - set(reusable_by_id)
        if document_ids is None
        else selected_ids.intersection(map(str, document_ids))
    )
    existing_by_id = {
        document_id: row
        for document_id, row in reusable_by_id.items()
        if document_id not in requested_ids
    }
    unresolved_by_paper: dict[str, list[str]] = {}
    for document_id in sorted(selected_ids - requested_ids - set(existing_by_id)):
        document = selected_by_id[document_id]
        unresolved_by_paper.setdefault(str(document["paper_id"]), []).append(document_id)
    if not passed_ids:
        write_jsonl(
            stage_root / "deep_normalization" / "mineru_queue_manifest.jsonl",
            [],
        )
        _write_deep_normalization(stage_root, [], [])
        return records, [], []
    disabled_mode = not bool(mineru.get("enabled", False))
    if disabled_mode:
        write_jsonl(
            stage_root / "deep_normalization" / "mineru_queue_manifest.jsonl",
            [],
        )
        retained = [
            {
                **row,
                "deep_normalization": {
                    "status": "disabled",
                    "selected_parser": row.get("selected_parser"),
                },
            }
            for row in selected
        ]
        for record in records:
            if record.get("passed"):
                record["deep_normalization"] = {"status": "disabled"}
        _write_deep_normalization(stage_root, retained, [])
        # Continue through the common evidence-asset/completeness finalizer.
        # Disabled MinerU is an operational mode, not permission to omit the
        # Stage04 handoff that tells Stage05 what is and is not parsed.
        existing_by_id = {
            str(row.get("document_id")): row for row in retained if row.get("document_id")
        }
        process_documents = []
    else:
        process_documents = [row for row in selected if str(row["document_id"]) in requested_ids]
    pdf_documents = [
        row
        for row in process_documents
        if Path(str(row.get("source_path") or "")).suffix.casefold() == ".pdf"
    ]
    queue = [
        {
            "document_id": row["document_id"],
            "paper_id": row["paper_id"],
            "source_path": row["source_path"],
            "title": row.get("title"),
            "expected_pages": row.get("page_count"),
            "deep_parse_decision": "required_after_mechanism_presence_gate",
            "priority_score": 1.0,
            "reason": ["stage03_author_proposed_mechanism_detected"],
        }
        for row in pdf_documents
    ]
    write_jsonl(
        stage_root / "deep_normalization" / "mineru_queue_manifest.jsonl",
        queue,
    )
    results = (
        []
        if disabled_mode
        else run_mineru_queue(
            queue,
            stage_root / "deep_normalization" / "raw" / "mineru",
            execute=True,
            command=str(mineru.get("command", "mineru")),
            method=str(mineru.get("method", "auto")),
            timeout_seconds=int(mineru.get("timeout_seconds", 3000)),
            reuse_existing=bool(mineru.get("reuse_existing", True)),
            min_markdown_chars=int(mineru.get("min_markdown_chars", 100)),
            stage_name="stage_04_mineru_deep_normalization",
            max_workers=int(mineru.get("workers", 1)),
            request_batch_size=int(mineru.get("request_batch_size", 1)),
        )
    )
    by_id = {row["document_id"]: row for row in results}
    deep_root = stage_root / "deep_normalization"
    mineru_raw_root = deep_root / "raw" / "mineru"
    cleanup_intermediates = bool(mineru.get("cleanup_successful_intermediates", True))
    deep_documents = [refresh_deep_document(row, deep_root, run_id) for row in existing_by_id.values()]
    attempts: list[dict[str, Any]] = []
    failed_by_paper: dict[str, list[str]] = {}
    timed_out_by_paper: dict[str, list[str]] = {}
    quality_config = {
        "min_main_characters": int(mineru.get("min_main_characters", 1000)),
        "min_supplementary_characters": int(mineru.get("min_supplementary_characters", 100)),
        "min_readable_character_ratio": float(mineru.get("min_readable_character_ratio", 0.90)),
        "max_replacement_character_ratio": float(
            mineru.get("max_replacement_character_ratio", 0.01)
        ),
        "max_repeated_line_ratio": float(mineru.get("max_repeated_line_ratio", 0.50)),
        "min_page_coverage_ratio": float(mineru.get("min_page_coverage_ratio", 0.95)),
    }
    pdf_ids = {row["document_id"] for row in pdf_documents}
    for document in process_documents:
        if document["document_id"] not in pdf_ids:
            deep_documents.append(
                {
                    **document,
                    "parser_artifacts": {},
                    "deep_normalization": {
                        "status": "reused_stage01_non_pdf",
                        "selected_parser": document.get("selected_parser"),
                    },
                }
            )
            continue
        result = by_id.get(document["document_id"], {})
        text = _read_optional(result.get("markdown_path"))
        quality = assess_text_quality(
            text,
            document.get("page_count"),
            quality_config,
            document.get("document_role"),
            result,
        )
        status = str(result.get("status") or "missing")
        timed_out = status == "timeout"
        attempt = {
            "paper_id": document["paper_id"],
            "document_id": document["document_id"],
            "parser": "mineru",
            "status": status,
            "quality": quality,
            "error": result.get("error"),
            "output_path": result.get("markdown_path"),
            "duration_seconds": result.get("duration_seconds"),
        }
        attempts.append(attempt)
        if status in {"success", "reused"} and quality["passed"]:
            stable_result = _materialize_mineru_parser_outputs(
                result,
                deep_root=deep_root,
                document_id=str(document["document_id"]),
            )
            deep = materialize_document(
                document,
                text,
                "mineru",
                stable_result,
                quality,
                deep_root,
                run_id,
                stage_name="stage04",
            )
            cleanup = (
                _remove_successful_mineru_raw(
                    mineru_raw_root,
                    document_id=str(document["document_id"]),
                )
                if cleanup_intermediates
                else {"status": "retained_by_config", "bytes_removed": 0, "files_removed": 0}
            )
            deep["stage01_selected_parser"] = document.get("selected_parser")
            deep["parser_artifacts"] = {
                key: stable_result.get(key)
                for key in (
                    "content_list_v2_path",
                    "content_list_path",
                    "middle_json_path",
                    "model_json_path",
                    "images_path",
                    "output_dir",
                )
                if stable_result.get(key)
            }
            deep["deep_normalization"] = {
                "status": "completed",
                "selected_parser": "mineru",
                "intermediate_cleanup": cleanup,
            }
            attempt["output_path"] = deep["normalized_markdown_path"]
            attempt["intermediate_cleanup"] = cleanup
            deep_documents.append(deep)
            continue
        failed_by_paper.setdefault(document["paper_id"], []).append(document["document_id"])
        if timed_out:
            timed_out_by_paper.setdefault(document["paper_id"], []).append(document["document_id"])
        deep_documents.append(
            {
                **document,
                **record_header(
                    run_id=run_id,
                    stage="stage04",
                    paper_id=document["paper_id"],
                    document_id=document["document_id"],
                ),
                "processing_status": "failed",
                "decision": "deep_parse_failed",
                "passed": False,
                "failure_disposition": "terminal" if timed_out else "retryable",
                "failure_class": "mineru_timeout" if timed_out else "mineru_parse_failed",
                "error": result.get("error"),
                "selected_parser": None,
                "quality": quality,
                "deep_normalization": {
                    "status": "failed",
                    "attempted_parser": "mineru",
                    "error": result.get("error"),
                },
            }
        )

    successful_main = {
        row["paper_id"]
        for row in deep_documents
        if row.get("decision") == "pass"
        and (row.get("selected_parser") == "mineru" or disabled_mode)
        and row.get("document_role") != "supplementary"
    }
    for paper_id in passed_ids - successful_main - set(unresolved_by_paper):
        failed_by_paper.setdefault(paper_id, []).append("missing_successful_main_document")
    supplementary_ids = {str(d.get("document_id")) for d in documents if d.get("document_role") == "supplementary"}
    for record in records:
        if record.get("paper_id") not in passed_ids:
            continue
        failed_documents = sorted(set(failed_by_paper.get(record["paper_id"], [])))
        timed_out_documents = sorted(set(timed_out_by_paper.get(record["paper_id"], [])))
        pending_documents = sorted(set(unresolved_by_paper.get(record["paper_id"], [])))
        # Whether missing SI is essential is a scientific Stage05 decision.
        # Preserve parser failures for retry/review, but do not reject a usable main paper.
        optional_failures = [d for d in failed_documents if d in supplementary_ids]
        optional_pending = [d for d in pending_documents if d in supplementary_ids]
        failed_documents = [d for d in failed_documents if d not in supplementary_ids]
        pending_documents = [d for d in pending_documents if d not in supplementary_ids]
        record["gate_decision"] = record["decision"]
        record["deep_normalization"] = {
            "status": (
                "failed" if failed_documents else "pending" if pending_documents else "completed"
            ),
            "failed_document_ids": failed_documents,
            "timed_out_document_ids": timed_out_documents,
            "pending_document_ids": pending_documents,
            "supplementary_failed_document_ids": optional_failures,
            "supplementary_pending_document_ids": optional_pending,
            "document_count": sum(
                row.get("paper_id") == record["paper_id"] for row in deep_documents
            ),
        }
        if failed_documents:
            record["decision"] = "deep_parse_failed"
            record["passed"] = False
            record["processing_status"] = "failed"
            record["failure_disposition"] = "terminal" if timed_out_documents else "retryable"
            record["failure_class"] = (
                "mineru_timeout" if timed_out_documents else "mineru_parse_failed"
            )
            if timed_out_documents:
                record["error"] = {
                    "error_type": "MinerUTimeout",
                    "message": (
                        "MinerU exceeded the configured timeout for document(s): "
                        + ", ".join(timed_out_documents)
                    ),
                }
        elif pending_documents:
            record["decision"] = "processing_pending"
            record["passed"] = False
            record["processing_status"] = "pending"
            record["failure_disposition"] = "pending"

    if any(row.get("paper_screening") or row.get("scientific_question") or row.get("research_screening") for row in records):
        assets = _build_experiment_evidence_assets(
            records,
            source_documents=documents,
            deep_documents=deep_documents,
        )
        by_paper_assets = {str(item["paper_id"]): item for item in assets}
        for record in records:
            item = by_paper_assets.get(str(record.get("paper_id")))
            if item is not None:
                record["experiment_evidence_assets"] = item
                record["mechanism_asset_packet"] = _build_mechanism_asset_packet(
                    record,
                    item,
                    deep_documents=deep_documents,
                )
                machine_assets = (
                    record["mechanism_asset_packet"].get("machine_readable_structure_assets") or []
                )
                record["external_assets"] = [
                    {
                        "asset_id": f"structure-{index + 1:03d}",
                        "path": asset.get("path"),
                        "sha256": asset.get("sha256"),
                        "bytes": (
                            Path(str(asset.get("path"))).stat().st_size
                            if asset.get("path") and Path(str(asset.get("path"))).is_file()
                            else None
                        ),
                        "role": "representative_system_structure",
                        "task_defining": True,
                        "license_or_source": asset.get("document_id") or "stage04",
                    }
                    for index, asset in enumerate(machine_assets)
                    if isinstance(asset, dict) and asset.get("path")
                ]
                record["external_assets_status"] = (
                    "frozen" if record["external_assets"] else "unresolved"
                )
                # Completeness is a contract over the final mechanism asset
                # packet, not merely the parser crosswalk.  In particular,
                # machine-readable structures are discovered while building
                # that packet; passing the pre-packet evidence object here
                # would silently report ``machine_asset_count=0`` even when a
                # declared XYZ/SDF asset was valid.
                packet = record["mechanism_asset_packet"]
                completeness_assets = {
                    **item,
                    "machine_readable_structure_assets": packet.get(
                        "machine_readable_structure_assets"
                    )
                    or [],
                    "unresolved_fields": packet.get("unresolved_fields") or [],
                    "mechanism_asset_packet_status": packet.get("status"),
                    "mechanism_asset_packet_hash": packet.get("packet_hash"),
                }
                record["stage04_completeness"] = build_stage04_completeness(
                    paper_id=str(record.get("paper_id") or ""),
                    stage03_record=record,
                    documents=deep_documents,
                    evidence_assets=completeness_assets,
                )
                record["role_boundary_schema"] = ROLE_BOUNDARY_SCHEMA
                record["stage_owner"] = "stage04"
                record["stage04_contract_version"] = STAGE04_CONTRACT_VERSION
        _write_experiment_evidence_assets(stage_root, assets)
        write_jsonl(
            stage_root / "experimental_evidence" / "completeness_manifest.jsonl",
            [
                {
                    "paper_id": record.get("paper_id"),
                    **(record.get("stage04_completeness") or {}),
                }
                for record in records
                if record.get("stage04_completeness")
            ],
        )
    _write_deep_normalization(stage_root, deep_documents, attempts)
    return records, deep_documents, attempts


def _write_deep_normalization(stage_root, documents, attempts):
    root = stage_root / "deep_normalization"
    write_jsonl(root / "documents.jsonl", documents)
    write_jsonl(root / "parser_attempts.jsonl", attempts)
    write_jsonl(
        root / "failed.jsonl",
        [row for row in documents if row.get("decision") == "deep_parse_failed"],
    )


def refresh_deep_document(document, deep_root, run_id):
    """Rebuild evidence from retained parser output, without running MinerU again."""
    if document.get("evidence_normalization_version") == STRUCTURED_NORMALIZATION_VERSION:
        return document
    artifacts = document.get("parser_artifacts") or _infer_parser_artifacts(document)
    structured = artifacts.get("content_list_v2_path")
    if not structured or not Path(structured).is_file():
        return document
    refreshed = materialize_document(
        document, Path(document["normalized_markdown_path"]).read_text(encoding="utf-8"),
        document.get("selected_parser", "mineru"), artifacts, document.get("quality") or {},
        deep_root, run_id, stage_name="stage04")
    refreshed["parser_artifacts"] = artifacts
    return refreshed


def _load_reusable_deep_documents(roots, selected_by_id):
    """Load validated MinerU records from an earlier immutable run.

    MinerU is the dominant cost in the 500-paper experiment.  Its output is a
    pure function of the PDF hash and parser configuration, so a later screening
    round may reuse it while still rerunning Stage02/03/05.  Only records whose
    normalized markdown and source hash are still present are admitted.
    """

    found = []
    seen = set()
    for root in roots:
        path = Path(str(root)).expanduser()
        if not path.exists():
            continue
        candidates = (
            [path]
            if path.name == "documents.jsonl"
            else path.rglob("deep_normalization/documents.jsonl")
        )
        for manifest in candidates:
            if not manifest.is_file():
                continue
            try:
                rows = read_jsonl(manifest)
            except Exception:
                continue
            for row in rows:
                document_id = str(row.get("document_id") or "")
                if document_id in seen or document_id not in selected_by_id:
                    continue
                if _reusable_deep_document(row, selected_by_id):
                    seen.add(document_id)
                    found.append(row)
    return found


def _reusable_deep_document(row, selected_by_id):
    document_id = str(row.get("document_id") or "")
    source = selected_by_id.get(document_id)
    if source is None or row.get("decision") != "pass" or row.get("selected_parser") != "mineru":
        return False
    if str(row.get("sha256") or "") != str(source.get("sha256") or ""):
        return False
    markdown = row.get("normalized_markdown_path") or row.get("markdown_path")
    blocks = row.get("content_blocks_path")
    return bool(
        markdown and blocks and Path(str(markdown)).is_file() and Path(str(blocks)).is_file()
    )


def _build_experiment_evidence_assets(records, *, source_documents, deep_documents):
    """Create a deterministic crosswalk between pypdf and MinerU evidence IDs.

    Stage03 cards are intentionally made before MinerU runs.  The two parsers
    therefore cannot be expected to emit the same block boundaries or IDs.  A
    paper is not scientifically incomplete merely because the parser changed;
    this crosswalk lets later stages cite the deep block while retaining the
    original Stage03 citation and match quality.
    """

    source_by_paper = _blocks_by_paper(source_documents)
    deep_by_paper = _blocks_by_paper(deep_documents)
    output = []
    for record in records:
        if not (record.get("paper_screening") or record.get("scientific_question") or record.get("research_screening")):
            continue
        paper_id = str(record.get("paper_id"))
        source_blocks = source_by_paper.get(paper_id, [])
        deep_blocks = deep_by_paper.get(paper_id, [])
        source_lookup = {
            str(block.get("evidence_id")): block
            for block in source_blocks
            if block.get("evidence_id")
        }
        requested = set()
        presence = record.get("mechanism_presence") or {}
        requested.update(str(value) for value in record.get("evidence_ids") or [])
        requested.update(str(value) for value in presence.get("text_evidence_ids") or [])
        requested.update(str(value) for value in presence.get("caption_evidence_ids") or [])
        mappings = []
        deep_ids = set()
        source_ids = set()
        for source_id in sorted(requested):
            source = source_lookup.get(source_id)
            if source is None:
                continue
            matches = _match_deep_blocks(source, deep_blocks)
            matched_ids = [
                str(item.get("evidence_id")) for item, _score in matches if item.get("evidence_id")
            ]
            deep_ids.update(matched_ids)
            source_ids.add(source_id)
            mappings.append(
                {
                    "source_evidence_id": source_id,
                    "deep_evidence_ids": matched_ids[:5],
                    "match_scores": [round(score, 4) for _item, score in matches[:5]],
                    "source_document_id": source.get("document_id"),
                    "source_page": source.get("page"),
                }
            )
        selected_deep = [
            block for block in deep_blocks if str(block.get("evidence_id")) in deep_ids
        ]
        assets = {
            "paper_id": paper_id,
            "source_evidence_ids": sorted(source_ids),
            "deep_evidence_ids": sorted(deep_ids),
            "evidence_crosswalk": mappings,
            "source_evidence_blocks": [
                _compact_evidence(block)
                for block in source_blocks
                if str(block.get("evidence_id")) in source_ids
            ],
            "deep_evidence_blocks": [_compact_evidence(block) for block in selected_deep],
            "observation_seeds": [
                {
                    "observable": observable,
                    "source_evidence_ids": sorted(source_ids),
                    "status": "seed_only",
                }
                for observable in (
                    (record.get("mechanism_hypothesis") or {}).get("experimental_anchor_mentions")
                    or []
                )
            ],
            "unresolved_fields": [
                "numeric_observation_values",
                "condition_observable_binding",
                "structure_charge_spin_environment_closure",
            ],
            "implementation": "experiment-validation-stage04-evidence-crosswalk-v1",
        }
        output.append(assets)
    return output



def _write_experiment_evidence_assets(stage_root, assets):
    root = stage_root / "experimental_evidence"
    write_jsonl(
        root / "evidence_crosswalk.jsonl",
        [
            {
                "paper_id": item["paper_id"],
                **mapping,
            }
            for item in assets
            for mapping in item.get("evidence_crosswalk") or []
        ],
    )
    write_jsonl(
        root / "experimental_observations.jsonl",
        [
            {
                "paper_id": item["paper_id"],
                **seed,
            }
            for item in assets
            for seed in item.get("observation_seeds") or []
        ],
    )
    write_jsonl(
        root / "evidence_graph.jsonl",
        [
            {
                "paper_id": item["paper_id"],
                "source_evidence_id": mapping.get("source_evidence_id"),
                "deep_evidence_ids": mapping.get("deep_evidence_ids") or [],
                "relation": "parser_crosswalk",
            }
            for item in assets
            for mapping in item.get("evidence_crosswalk") or []
        ],
    )
    write_jsonl(
        root / "unresolved_fields.jsonl",
        [
            {
                "paper_id": item["paper_id"],
                "fields": item.get("unresolved_fields") or [],
            }
            for item in assets
        ],
    )


_MECHANISM_DEEP_RE = re.compile(
    r"\b(?:proposed|plausible|possible|putative|likely|mechanis(?:m|tic)|"
    r"catalytic cycle|reaction pathway|intermediate|transition state|"
    r"rate[- ]determining|control experiment|radical trap|kinetic isotope)\b",
    re.IGNORECASE,
)
_STRUCTURE_SUFFIXES = {".sdf", ".mol", ".mol2", ".xyz", ".cif", ".pdb"}


def _declared_structure_assets(
    document: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return valid declared structures and deterministic rejection findings.

    A document's PDF directory is not an asset root: batch directories often
    contain structures belonging to several papers.  Stage04 therefore never
    recursively scans ``source_path`` or a parser-output parent.  Assets must
    be named by Stage01/document metadata through one of the explicit manifest
    fields below and must remain inside the declared root (or be an explicitly
    named file).
    """

    declarations: list[Any] = []
    for key in (
        "machine_readable_assets",
        "declared_external_assets",
        "external_assets",
        "asset_paths",
    ):
        value = document.get(key)
        if isinstance(value, list):
            declarations.extend(value)
        elif isinstance(value, dict):
            declarations.extend(value.get("assets") or value.get("files") or [])
    manifest = document.get("asset_manifest") or document.get("declared_asset_manifest")
    if isinstance(manifest, list):
        declarations.extend(manifest)
    elif isinstance(manifest, dict):
        declarations.extend(manifest.get("assets") or manifest.get("files") or [])

    roots: list[Path] = []
    findings: list[dict[str, Any]] = []
    for key in ("asset_root", "declared_asset_root", "external_asset_root"):
        value = document.get(key)
        if value:
            root = Path(str(value)).expanduser().resolve()
            if root.is_dir():
                roots.append(root)
            else:
                findings.append(
                    {
                        "code": "declared_asset_root_missing",
                        "field": key,
                        "value": str(value),
                    }
                )
    output: list[dict[str, Any]] = []
    seen: set[str] = set()
    for declaration in declarations:
        if isinstance(declaration, str):
            raw_path = declaration
            metadata: dict[str, Any] = {}
        elif isinstance(declaration, dict):
            raw_path = (
                declaration.get("path")
                or declaration.get("asset_path")
                or declaration.get("file")
                or declaration.get("relative_path")
            )
            metadata = declaration
        else:
            findings.append({"code": "asset_declaration_not_path_or_object", "index": len(output)})
            continue
        if not raw_path:
            findings.append({"code": "asset_declaration_path_missing"})
            continue
        candidate = Path(str(raw_path)).expanduser()
        if not candidate.is_absolute():
            if not roots:
                findings.append(
                    {
                        "code": "relative_asset_without_declared_root",
                        "declared_path": str(raw_path),
                    }
                )
                continue
            candidate = roots[0] / candidate
        candidate = candidate.resolve()
        if roots and not any(candidate == root or root in candidate.parents for root in roots):
            findings.append(
                {
                    "code": "declared_asset_path_escape",
                    "declared_path": str(raw_path),
                }
            )
            continue
        if not candidate.is_file():
            findings.append(
                {
                    "code": "declared_asset_missing",
                    "declared_path": str(raw_path),
                }
            )
            continue
        suffix = candidate.suffix.casefold()
        if suffix not in _STRUCTURE_SUFFIXES:
            findings.append(
                {
                    "code": "declared_asset_unsupported_format",
                    "declared_path": str(raw_path),
                    "suffix": suffix,
                }
            )
            continue
        validation = _validate_structure_asset(candidate)
        if validation:
            findings.append(
                {
                    "code": "declared_structure_invalid",
                    "declared_path": str(raw_path),
                    "details": validation,
                }
            )
            continue
        resolved = str(candidate)
        if resolved in seen:
            continue
        seen.add(resolved)
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        expected_hash = (
            str(metadata.get("sha256") or metadata.get("expected_sha256") or "").strip().casefold()
        )
        if expected_hash and expected_hash != digest:
            findings.append(
                {
                    "code": "declared_asset_hash_drift",
                    "declared_path": str(raw_path),
                    "expected_sha256": expected_hash,
                    "actual_sha256": digest,
                }
            )
            continue
        output.append(
            {
                "path": resolved,
                "suffix": suffix,
                "declared_role": str(metadata.get("role") or "representative_system_structure"),
                "declaration_source": str(
                    metadata.get("manifest") or metadata.get("source") or "document_asset_manifest"
                ),
                "sha256": digest,
            }
        )
    return output, findings


def _validate_structure_asset(path: Path) -> list[str]:
    """Perform conservative syntax checks without inferring chemical identity."""

    try:
        text = path.read_text(encoding="utf-8", errors="strict")
    except (OSError, UnicodeError):
        return ["unreadable_text"]
    suffix = path.suffix.casefold()
    lines = text.splitlines()
    if suffix == ".xyz":
        if len(lines) < 3:
            return ["xyz_header_or_coordinates_missing"]
        try:
            atom_count = int(lines[0].strip())
        except ValueError:
            return ["xyz_atom_count_invalid"]
        if atom_count <= 0 or len(lines) != atom_count + 2:
            return ["xyz_coordinate_count_mismatch"]
        for line in lines[2:]:
            columns = line.split()
            if len(columns) < 4:
                return ["xyz_coordinate_row_invalid"]
            try:
                tuple(float(value) for value in columns[1:4])
            except ValueError:
                return ["xyz_coordinate_value_invalid"]
        return []
    if suffix in {".sdf", ".mol"}:
        return [] if "V2000" in text or "V3000" in text else ["molfile_counts_line_missing"]
    if suffix == ".mol2":
        return [] if "@<TRIPOS>MOLECULE" in text else ["mol2_header_missing"]
    if suffix == ".pdb":
        return (
            []
            if any(line.startswith(("ATOM  ", "HETATM")) for line in lines)
            else ["pdb_atoms_missing"]
        )
    if suffix == ".cif":
        return (
            []
            if any(line.lstrip().startswith("data_") for line in lines)
            else ["cif_data_block_missing"]
        )
    return ["unsupported_structure_format"]


def _build_mechanism_asset_packet(
    record: dict[str, Any],
    evidence_assets: dict[str, Any],
    *,
    deep_documents: list[dict[str, Any]],
) -> dict[str, Any]:
    """Materialize mechanism-specific deep evidence without inferring chemistry."""

    paper_id = str(record.get("paper_id") or "")
    mechanism_blocks: list[dict[str, Any]] = []
    machine_assets: list[dict[str, Any]] = []
    asset_findings: list[dict[str, Any]] = []
    figure_asset_index, table_asset_index, figure_caption_blocks = _build_figure_asset_index(
        paper_id,
        deep_documents=deep_documents,
        existing_mechanism_blocks=mechanism_blocks,
    )
    mechanism_blocks.extend(figure_caption_blocks)
    for document in deep_documents:
        if str(document.get("paper_id") or "") != paper_id:
            continue
        path = document.get("content_blocks_path")
        if path and Path(str(path)).is_file():
            for block in read_jsonl(path):
                text = str(block.get("text") or "")
                if block.get("mechanism_cue") is True or _MECHANISM_DEEP_RE.search(text):
                    mechanism_blocks.append(
                        {
                            **_compact_evidence(
                                {**block, "document_role": document.get("document_role")}
                            ),
                            "mechanism_evidence_role": block.get("mechanism_evidence_role"),
                            "scheme_label": block.get("scheme_label"),
                        }
                    )
        # Discover only explicitly declared machine-readable assets.  Never
        # recurse through a PDF/parser parent directory: it may contain files
        # belonging to another paper in the same batch.  A PDF/image/name is
        # never treated as a structure; every accepted file carries declaration
        # lineage and a content hash.
        declarations, declaration_findings = _declared_structure_assets(document)
        asset_findings.extend(
            {
                **finding,
                "document_id": document.get("document_id"),
            }
            for finding in declaration_findings
        )
        for declaration in declarations:
            machine_assets.append(
                {
                    **declaration,
                    "document_id": document.get("document_id"),
                    "role": declaration.get("declared_role", "representative_system_structure"),
                    "sha256": declaration["sha256"],
                    "source_root": str(Path(str(document.get("asset_root"))).expanduser().resolve())
                    if document.get("asset_root")
                    else None,
                }
            )
    presence = record.get("mechanism_presence") or {}
    hypothesis = record.get("mechanism_hypothesis") or {}
    has_text = bool(mechanism_blocks or evidence_assets.get("deep_evidence_blocks"))
    if machine_assets and not asset_findings and has_text:
        status = "closed"
    elif has_text:
        status = "recoverable"
    else:
        status = "incomplete"
    unresolved = list(evidence_assets.get("unresolved_fields") or [])
    if not machine_assets:
        unresolved.append("machine_readable_representative_structures")
    unresolved.extend(
        f"asset:{finding['code']}" for finding in asset_findings if finding.get("code")
    )
    packet = {
        # v2 makes the figure/table/structure indexes and view audit a stable
        # Stage04->Stage05 contract.  The packet hash below is computed after
        # materialization (and excludes no fields), so every consumer can
        # verify the exact asset/evidence view it received.
        "schema_version": "proposed-mechanism-asset-packet/v2",
        "paper_id": paper_id,
        "status": status,
        "scheme_labels": list(presence.get("scheme_labels") or []),
        "mechanism_summary": hypothesis.get("summary"),
        "species_mentions": list(hypothesis.get("species_mentions") or []),
        "step_mentions": list(hypothesis.get("step_mentions") or []),
        # Every indexed image needs an addressable caption, including late SI figures.
        # The Stage05 view applies its own text/image transport limits.
        "mechanism_evidence_blocks": [*figure_caption_blocks, *mechanism_blocks[len(figure_caption_blocks):][:80]],
        "machine_readable_structure_assets": machine_assets,
        "figure_asset_index": figure_asset_index,
        "table_asset_index": table_asset_index,
        "structure_asset_index": list(machine_assets),
        "asset_view_audit": {
            "views_indexed": [
                "original_figure",
                "caption",
                "nearby_text",
                "SI_figure",
                "ocr",
                "content_list_v2",
            ],
            "missing_view_reasons": _asset_view_missing_reasons(
                figure_asset_index, table_asset_index
            ),
            "scientific_visual_verification": "not_performed_by_parser",
        },
        "asset_validation_findings": asset_findings,
        "control_and_condition_evidence_ids": [
            str(row.get("evidence_id"))
            for row in mechanism_blocks
            if re.search(
                r"\b(?:control|condition|yield|selectiv|temperature|solvent)\b",
                str(row.get("text") or ""),
                re.I,
            )
            and row.get("evidence_id")
        ],
        "evidence_crosswalk": list(evidence_assets.get("evidence_crosswalk") or []),
        "unresolved_fields": list(dict.fromkeys(unresolved)),
        "interpretation_policy": "evidence_asset_only_no_mechanism_truth_inference",
    }
    # These hashes bind Stage05 to the exact declared asset/evidence view.  The
    # packet hash excludes itself so downstream checks can recompute it
    # deterministically without a hash cycle.
    packet["asset_manifest_hash"] = canonical_hash(machine_assets)
    packet["packet_hash"] = canonical_hash(packet)
    return packet


def _build_figure_asset_index(
    paper_id: str,
    *,
    deep_documents: list[dict[str, Any]],
    existing_mechanism_blocks: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Extract figure/table assets from the parser's structured view.

    MinerU's flattened evidence blocks intentionally omit image payloads.  We
    therefore read only the promoted per-document ``content_list_v2`` and its
    sibling ``images`` directory, never a shared paper/batch parent.  Caption
    evidence is materialized as a deterministic packet block when no text
    block contains it, making the asset review auditable without inventing
    visual content.
    """

    figures: list[dict[str, Any]] = []
    tables: list[dict[str, Any]] = []
    caption_blocks: list[dict[str, Any]] = []
    used_caption_ids: set[str] = set()
    for document in deep_documents:
        if str(document.get("paper_id") or "") != paper_id:
            continue
        # A caption belongs to one asset in one document. Sharing its evidence
        # ID makes downstream image selection silently discard another figure.
        block_text = {
            str(block["evidence_id"]): str(block.get("text") or "")
            for block in existing_mechanism_blocks
            if block.get("evidence_id") not in used_caption_ids
            and block.get("evidence_id")
            and block.get("document_id") == document.get("document_id")
        }
        artifacts = dict(document.get("parser_artifacts") or {})
        if not artifacts:
            artifacts = _infer_parser_artifacts(document)
        structured_path = artifacts.get("content_list_v2_path") or artifacts.get(
            "content_list_path"
        )
        payload = _read_json_payload(structured_path)
        if payload is None:
            continue
        images_root_value = str(artifacts.get("images_path") or "").strip()
        images_root = Path(images_root_value).expanduser().resolve() if images_root_value else None
        for ordinal, node in enumerate(_iter_structured_assets(payload)):
            asset_type = node["asset_type"]
            content = node.get("content") or {}
            image_source = content.get("image_source") or {}
            raw_image_path = image_source.get("path") or node.get("image_path")
            image_path = None
            if raw_image_path:
                candidate = Path(str(raw_image_path))
                if not candidate.is_absolute() and images_root is not None:
                    if candidate.parts and candidate.parts[0].casefold() == "images":
                        candidate = Path(*candidate.parts[1:])
                    candidate = images_root / candidate
                candidate = candidate.expanduser().resolve()
                if images_root is not None:
                    try:
                        candidate.relative_to(images_root)
                    except ValueError:
                        candidate = None
                if candidate is not None and candidate.is_file():
                    image_path = candidate
            caption = _flatten_asset_caption(content)
            label = _asset_label(caption, ordinal, asset_type)
            role = _asset_role(caption, asset_type)
            asset_id = f"{paper_id}:{document.get('document_id')}:{asset_type}:{ordinal:04d}"
            caption_evidence_id = _find_caption_evidence_id(caption, block_text)
            if caption_evidence_id is None:
                caption_evidence_id = f"asset-caption-{hashlib.sha256(asset_id.encode()).hexdigest()[:16]}"
                caption_blocks.append(
                    {
                        "evidence_id": caption_evidence_id,
                        "document_id": document.get("document_id"),
                        "document_role": document.get("document_role"),
                        "page": node.get("page"),
                        "section_path": [],
                        "block_type": "figure_caption" if asset_type == "figure" else "table_caption",
                        "text": caption[:3000] or f"Uncaptioned source {asset_type}; inspect the attached image for its content.",
                        "source_parser": "mineru_asset_index",
                        "source_ref": f"content_list_v2_asset:{ordinal}",
                        "mechanism_cue": bool(_MECHANISM_DEEP_RE.search(caption)),
                        "mechanism_evidence_role": "asset_caption",
                        "scheme_label": label,
                        "asset_id": asset_id,
                    }
                )
            used_caption_ids.add(caption_evidence_id)
            block_text.pop(caption_evidence_id, None)
            item = {
                "asset_id": asset_id,
                "figure_id": label if asset_type == "figure" else None,
                "table_id": label if asset_type == "table" else None,
                "document_id": document.get("document_id"),
                "path": str(image_path) if image_path else None,
                "sha256": _file_sha256(image_path) if image_path else None,
                "caption": caption,
                "caption_evidence_id": caption_evidence_id,
                "nearby_text_evidence_ids": _nearby_asset_evidence_ids(
                    caption, existing_mechanism_blocks
                ),
                "ocr_text": "",
                "structured_source": "content_list_v2",
                "role": role,
                "readability": "readable" if image_path else "unreadable",
                "page": node.get("page"),
            }
            (figures if asset_type == "figure" else tables).append(item)
    figures, tables = figures[:200], tables[:200]
    indexed_ids = {item["caption_evidence_id"] for item in [*figures, *tables]}
    return figures, tables, [block for block in caption_blocks if block["evidence_id"] in indexed_ids]


def _iter_structured_assets(payload):
    def walk(value, *, page=None, ordinal_path=()):
        if isinstance(value, list):
            for index, item in enumerate(value):
                yield from walk(item, page=page, ordinal_path=(*ordinal_path, index))
            return
        if not isinstance(value, dict):
            return
        current_page = next(
            (
                value[key]
                for key in ("page_idx", "page_index", "page_number", "page")
                if value.get(key) is not None
            ),
            page,
        )
        raw_type = str(value.get("type") or value.get("block_type") or "").casefold()
        if raw_type in {"image", "figure", "chart", "table", "table_body"}:
            yield {
                "asset_type": "table" if raw_type in {"table", "table_body"} else "figure",
                "content": value.get("content") if isinstance(value.get("content"), dict) else value,
                "image_path": value.get("image_path"),
                "page": current_page,
                "ordinal_path": ordinal_path,
            }
        for key, child in value.items():
            if key == "content":
                continue
            if isinstance(child, (dict, list)):
                yield from walk(child, page=current_page, ordinal_path=ordinal_path)

    if isinstance(payload, list) and payload and all(isinstance(v, list) for v in payload):
        for page, nodes in enumerate(payload, 1):
            yield from walk(nodes, page=page)
    else:
        yield from walk(payload)


def _flatten_asset_caption(content: dict[str, Any]) -> str:
    values = []
    for key in ("image_caption", "chart_caption", "table_caption", "caption", "figure_caption", "title"):
        value = content.get(key)
        values.extend(_flatten_text_nodes(value))
    return " ".join(value for value in values if value).strip()


def _flatten_text_nodes(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value.strip()]
    if isinstance(value, list):
        output: list[str] = []
        for item in value:
            output.extend(_flatten_text_nodes(item))
        return output
    if isinstance(value, dict):
        output: list[str] = []
        for key in ("content", "text", "value"):
            if key in value:
                output.extend(_flatten_text_nodes(value[key]))
        return output
    return []


def _asset_label(caption: str, ordinal: int, asset_type: str) -> str:
    match = re.search(r"\b((?:Fig(?:ure)?|Scheme|Table)\.?\s*[S]?\s*\d+[A-Za-z]?)\b", caption, re.I)
    if match:
        return re.sub(r"\s+", " ", match.group(1)).replace(".", "-")
    return f"{asset_type.capitalize()}-{ordinal + 1}"


def _asset_role(caption: str, asset_type: str) -> str:
    if asset_type == "figure" and re.search(
        r"\b(?:proposed|reaction\s+mechanism|mechanism|pathway|cycle|transition)\b",
        caption,
        re.I,
    ):
        return "proposed_mechanism_figure"
    if re.search(r"\b(?:setup|apparatus|experimental)\b", caption, re.I):
        return "experimental_setup"
    if re.search(r"\b(?:result|spectrum|plot|yield|selectiv)\b", caption, re.I):
        return "result"
    return "other"


def _find_caption_evidence_id(caption: str, block_text: dict[str, str]) -> str | None:
    normalized = _normalize_evidence_text(caption)
    if len(normalized) < 8:
        return None
    candidates = {eid: _normalize_evidence_text(text) for eid, text in block_text.items()}
    candidates = {eid: text for eid, text in candidates.items() if len(text) >= 8}
    exact = [eid for eid, text in candidates.items() if text == normalized]
    if len(exact) == 1:
        return exact[0]
    contained = [eid for eid, text in candidates.items() if normalized in text or text in normalized]
    # Ambiguous/empty matches get their own source caption, never an arbitrary
    # paragraph or an earlier uncaptioned image's ID.
    return contained[0] if len(contained) == 1 else None


def _nearby_asset_evidence_ids(caption: str, blocks: list[dict[str, Any]]) -> list[str]:
    tokens = _evidence_tokens(caption)
    ranked = []
    for block in blocks:
        evidence_id = block.get("evidence_id")
        if not evidence_id:
            continue
        overlap = len(tokens & _evidence_tokens(block.get("text")))
        if overlap:
            ranked.append((overlap, str(evidence_id)))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [evidence_id for _overlap, evidence_id in ranked[:5]]


def _infer_parser_artifacts(document: dict[str, Any]) -> dict[str, str]:
    normalized = Path(str(document.get("normalized_markdown_path") or "")).expanduser()
    target = normalized.parent
    structured = next(iter(sorted((target / "parser_structured").glob("*_content_list_v2.json"))), None)
    images = target / "images"
    return {
        "content_list_v2_path": str(structured) if structured and structured.is_file() else "",
        "images_path": str(images) if images.is_dir() else "",
    }


def _read_json_payload(path_value: Any) -> Any:
    if not path_value:
        return None
    path = Path(str(path_value)).expanduser()
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError):
        return None


def _file_sha256(path: Path | None) -> str | None:
    if path is None or not path.is_file():
        return None
    return sha256_file(path)


def _asset_view_missing_reasons(figures, tables) -> list[str]:
    findings = []
    all_assets = [*figures, *tables]
    if not all_assets:
        findings.append("no_structured_figure_or_table_assets_found")
    if any(item.get("readability") != "readable" for item in all_assets):
        findings.append("one_or_more_declared_visual_assets_unreadable_or_missing")
    if any(not item.get("caption") for item in all_assets):
        findings.append("one_or_more_visual_assets_have_no_caption")
    return findings


def _blocks_by_paper(documents):
    by_paper = {}
    for document in documents:
        if document.get("decision") != "pass":
            continue
        path = document.get("content_blocks_path")
        if not path or not Path(str(path)).is_file():
            continue
        for block in read_jsonl(path):
            by_paper.setdefault(str(document.get("paper_id")), []).append(
                {
                    **block,
                    "document_role": document.get("document_role"),
                }
            )
    return by_paper


def _compact_evidence(block):
    return {
        key: block.get(key)
        for key in (
            "evidence_id",
            "document_id",
            "document_role",
            "page",
            "section_path",
            "block_type",
        )
    } | {"text": str(block.get("text") or "")[:3000]}


def _match_deep_blocks(source, deep_blocks):
    source_tokens = _evidence_tokens(source.get("text"))
    if not source_tokens:
        return []
    source_text = _normalize_evidence_text(source.get("text"))
    scored = []
    for block in deep_blocks:
        text = _normalize_evidence_text(block.get("text"))
        tokens = _evidence_tokens(text)
        shared = len(source_tokens & tokens)
        if shared < 5:
            continue
        coverage = shared / max(1, min(len(source_tokens), len(tokens)))
        exact = 1.0 if source_text and (source_text in text or text in source_text) else 0.0
        score = max(exact, 0.55 * coverage + 0.45 * (shared / max(1, len(source_tokens))))
        scored.append((block, score))
    scored.sort(key=lambda pair: (-pair[1], str(pair[0].get("evidence_id") or "")))
    return [pair for pair in scored if pair[1] >= 0.35][:5]


def _normalize_evidence_text(value):
    return re.sub(r"\s+", " ", str(value or "").casefold()).strip()


def _evidence_tokens(value):
    return {
        token for token in re.findall(r"[a-z0-9][a-z0-9+_.-]{3,}", _normalize_evidence_text(value))
    }


def _read_optional(value):
    if not value:
        return ""
    path = Path(str(value))
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


_MINERU_STRUCTURED_PATH_KEYS = (
    "content_list_v2_path",
    "content_list_path",
    "middle_json_path",
    "model_json_path",
)


def _materialize_mineru_parser_outputs(result, *, deep_root: Path, document_id: str):
    """Promote reusable MinerU results before its raw directory is removed."""

    stable = dict(result)
    target = (deep_root / "normalized" / document_id).resolve()
    target.mkdir(parents=True, exist_ok=True)
    structured_root = target / "parser_structured"
    promoted = []
    for key in _MINERU_STRUCTURED_PATH_KEYS:
        source_value = result.get(key)
        if not source_value:
            continue
        source = Path(str(source_value)).expanduser().resolve()
        if not source.is_file():
            continue
        structured_root.mkdir(parents=True, exist_ok=True)
        destination = structured_root / source.name
        _link_or_copy(source, destination)
        stable[key] = str(destination.resolve())
        promoted.append(str(destination.resolve()))

    markdown_value = result.get("markdown_path")
    if markdown_value:
        markdown = Path(str(markdown_value)).expanduser().resolve()
        images = markdown.parent / "images"
        if images.is_dir():
            destination = target / "images"
            if destination.exists():
                shutil.rmtree(destination)
            shutil.copytree(images, destination, copy_function=_link_or_copy)
            stable["images_path"] = str(destination.resolve())
            promoted.append(str(destination.resolve()))

    stable["markdown_path"] = str((target / "normalized_document.md").resolve())
    stable["output_dir"] = str(target)
    stable["promoted_artifacts"] = promoted
    return stable


def _link_or_copy(source, destination):
    """Hard-link local parser artifacts when possible, with a copy fallback."""

    source_path = Path(source)
    destination_path = Path(destination)
    destination_path.parent.mkdir(parents=True, exist_ok=True)
    if destination_path.exists() or destination_path.is_symlink():
        destination_path.unlink()
    try:
        os.link(source_path, destination_path)
    except OSError:
        shutil.copy2(source_path, destination_path)
    return str(destination_path)


def _remove_successful_mineru_raw(raw_root: Path, *, document_id: str):
    """Delete only the validated per-document MinerU raw directory."""

    root = raw_root.expanduser().resolve()
    candidate = (root / document_id).resolve()
    if candidate.parent != root or candidate.name != document_id:
        raise ValueError("refusing to remove a MinerU path outside the raw document root")
    if not candidate.exists():
        return {"status": "already_absent", "bytes_removed": 0, "files_removed": 0}
    files = [path for path in candidate.rglob("*") if path.is_file() and not path.is_symlink()]
    bytes_removed = sum(path.stat().st_size for path in files)
    shutil.rmtree(candidate)
    return {
        "status": "removed",
        "bytes_removed": bytes_removed,
        "files_removed": len(files),
    }
