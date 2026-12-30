"""Stage04 evidence and asset provenance for a screened paper."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable

from src.contracts import canonical_hash
from src.core.io import sha256_file

ROLE_BOUNDARY_SCHEMA = "csb-role-boundaries/v2"
STAGE04_CONTRACT_VERSION = "author-computation-stage04/v1-20261013"


def _file_observation(path_value: Any) -> dict[str, Any]:
    path = Path(str(path_value or "")).expanduser() if path_value else None
    if path is None:
        return {"path": None, "exists": False, "size_bytes": 0, "sha256": None}
    try:
        resolved = path.resolve()
        if not resolved.is_file():
            return {"path": str(resolved), "exists": False, "size_bytes": 0, "sha256": None}
        return {
            "path": str(resolved),
            "exists": True,
            "size_bytes": int(resolved.stat().st_size),
            "sha256": sha256_file(resolved),
        }
    except OSError:
        return {"path": str(path), "exists": False, "size_bytes": 0, "sha256": None}


def stage03_screening_hash(record: dict[str, Any]) -> str:
    return canonical_hash({
        "paper_id": record["paper_id"],
        "task_archetype": record["task_archetype"],
        "stage03_contract_version": record["stage03_contract_version"],
        "decision": record.get("gate_decision", record["decision"]),
        "paper_screening": record["paper_screening"],
        "evidence_ids": record["evidence_ids"],
    })


def build_stage04_completeness(
    *,
    paper_id: str,
    stage03_record: dict[str, Any],
    documents: Iterable[dict[str, Any]],
    evidence_assets: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create the explicit Stage04 evidence/asset handoff for one paper.

    The result describes availability and lineage only.  It never infers a
    molecular graph or an electronic state from a name or an image.
    """

    rows = [row for row in documents if str(row.get("paper_id") or "") == str(paper_id)]
    main = [
        row for row in rows if str(row.get("document_role") or "").casefold() != "supplementary"
    ]
    supplementary = [
        row for row in rows if str(row.get("document_role") or "").casefold() == "supplementary"
    ]

    def parse_status(row: dict[str, Any]) -> str:
        if row.get("decision") != "pass":
            return "failed"
        deep = row.get("deep_normalization") or {}
        if deep.get("status") == "failed":
            return "failed"
        if deep.get("status") == "pending":
            return "partial"
        if row.get("selected_parser") in {None, ""}:
            return "partial"
        return "complete"

    main_status = (
        "complete"
        if main and all(parse_status(row) == "complete" for row in main)
        else "partial"
        if main
        else "missing"
    )
    si_status = (
        "complete"
        if supplementary and all(parse_status(row) == "complete" for row in supplementary)
        else "partial"
        if supplementary
        else "missing"
    )

    files: list[dict[str, Any]] = []
    for row in [*main, *supplementary]:
        files.append(
            {
                "document_id": row.get("document_id"),
                "document_role": row.get("document_role"),
                "selected_parser": row.get("selected_parser"),
                "parse_status": parse_status(row),
                "markdown": _file_observation(
                    row.get("normalized_markdown_path") or row.get("markdown_path")
                ),
                "content_blocks": _file_observation(row.get("content_blocks_path")),
            }
        )
    files.sort(key=lambda value: str(value.get("document_id") or ""))

    asset = evidence_assets if isinstance(evidence_assets, dict) else {}
    evidence_ids = sorted(
        {
            str(value)
            for key in ("source_evidence_ids", "deep_evidence_ids")
            for value in asset.get(key) or []
            if str(value)
        }
    )
    unresolved = sorted(
        {str(value) for value in asset.get("unresolved_fields") or [] if str(value)}
    )
    external_assets = [
        item
        for item in (asset.get("machine_readable_structure_assets") or [])
        if isinstance(item, dict) and item.get("path")
    ]
    packet_status = str(asset.get("source_asset_packet_status") or "").strip()
    available = {
        "source_evidence": bool(evidence_ids),
        "machine_readable_structures": bool(external_assets),
        "conditions_and_controls": bool(asset.get("control_and_condition_evidence_ids")),
        "source_documents": any(f["markdown"]["exists"] or f["content_blocks"]["exists"] for f in files),
    }
    evidence_manifest = {
        "paper_id": str(paper_id),
        "evidence_ids": evidence_ids,
        "asset": asset,
    }
    manifest = {
        "schema_version": STAGE04_CONTRACT_VERSION,
        "role_boundary_schema": ROLE_BOUNDARY_SCHEMA,
        "paper_id": str(paper_id),
        "task_archetype": "author_computation_grounded_research",
        "stage03_screening_hash": stage03_screening_hash(stage03_record),
        "main_parse_status": main_status,
        "supplementary_parse_status": si_status,
        "parse_status": (
            "complete"
            if main_status == "complete"
            else "partial"
            if main_status == "partial"
            else "failed"
        ),
        "files": files,
        "available_evidence_dimensions": available,
        "unresolved_locations": unresolved,
        "asset_manifest_hash": canonical_hash(external_assets),
        "evidence_index_hash": canonical_hash(evidence_manifest),
        "evidence_id_count": len(evidence_ids),
        "machine_asset_count": len(external_assets),
        "source_asset_packet_status": packet_status or None,
        "source_asset_packet_hash": str(asset.get("source_asset_packet_hash") or "") or None,
        "upstream_science_conflict": bool(
            asset.get("upstream_science_conflict") or asset.get("science_conflict")
        ),
        "upstream_science_conflict_receipt": (
            asset.get("upstream_science_conflict_receipt")
            if isinstance(asset.get("upstream_science_conflict_receipt"), dict)
            else None
        ),
    }
    return {**manifest, "manifest_hash": canonical_hash(manifest)}
