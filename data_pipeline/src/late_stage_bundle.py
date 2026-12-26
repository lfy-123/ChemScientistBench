"""Verify immutable Stage05 input bundles before synthesis or audit."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.contracts import PIPELINE_MODE, TASK_ARCHETYPE, TASK_TYPE, canonical_hash, read_json, read_jsonl
from src.core.io import sha256_file

BUNDLE_SCHEMA = "proposed-mechanism-late-stage-bundle/v1"
STAGE03_RELATIVE = Path("stage_03_proposed_mechanism_gate/decisions.jsonl")
STAGE04_ROOT_RELATIVE = Path("stage_04_mineru_deep_normalization")
STAGE04_DECISIONS_RELATIVE = STAGE04_ROOT_RELATIVE / "decisions.jsonl"
STAGE04_DOCUMENTS_RELATIVE = STAGE04_ROOT_RELATIVE / "deep_normalization" / "documents.jsonl"
STAGE05_ROOT_RELATIVE = Path("stage_05_mechanism_feasibility")
STAGE05_DECISIONS_RELATIVE = STAGE05_ROOT_RELATIVE / "decisions.jsonl"
STAGE05_CANDIDATES_RELATIVE = STAGE05_ROOT_RELATIVE / "candidates.jsonl"


def _files(root: Path) -> list[dict[str, Any]]:
    return [
        {
            "path": path.relative_to(root).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        }
        for path in sorted(root.rglob("*"))
        if path.is_file() and path.name not in {"bundle_manifest.json", "bundle_manifest.sha256"}
    ]


def _read_rows(root: Path, relative: Path) -> list[dict[str, Any]]:
    path = root / relative
    if not path.is_file():
        raise FileNotFoundError(f"missing bundle input: {path}")
    rows = read_jsonl(path)
    if not rows:
        raise ValueError(f"empty bundle input: {path}")
    return rows


def _index(rows: list[dict[str, Any]], label: str) -> dict[str, dict[str, Any]]:
    output: dict[str, dict[str, Any]] = {}
    for row in rows:
        paper_id = str(row.get("paper_id") or "").strip()
        if not paper_id:
            continue
        if paper_id in output:
            raise ValueError(f"duplicate {label} row for {paper_id}")
        output[paper_id] = row
    return output


def verify_late_stage_bundle(
    root: str | Path,
    *,
    verify_document_paths: bool = True,
    expected_manifest_sha256: str | None = None,
) -> dict[str, Any]:
    bundle_root = Path(root).expanduser().resolve()
    manifest = read_json(bundle_root / "bundle_manifest.json")
    if not isinstance(manifest, dict) or manifest.get("schema_version") != BUNDLE_SCHEMA:
        raise ValueError("unsupported late-stage bundle schema")
    if (
        manifest.get("pipeline_mode") != PIPELINE_MODE
        or manifest.get("task_type") != TASK_TYPE
        or manifest.get("task_archetype") != TASK_ARCHETYPE
    ):
        raise ValueError("bundle mode or archetype mismatch")
    expected = manifest.get("files") or []
    if (
        canonical_hash(expected) != manifest.get("bundle_content_hash")
        or _files(bundle_root) != expected
    ):
        raise ValueError("bundle content hash or file set mismatch")
    trust = bundle_root / "bundle_manifest.sha256"
    actual_manifest_hash = sha256_file(bundle_root / "bundle_manifest.json")
    if not trust.is_file() or trust.read_text(encoding="ascii").strip() != actual_manifest_hash:
        raise ValueError("bundle manifest trust root is invalid")
    if (
        expected_manifest_sha256 is not None
        and str(expected_manifest_sha256) != actual_manifest_hash
    ):
        raise ValueError("bundle manifest differs from external trust root")
    paper_ids = [str(value) for value in manifest.get("paper_ids") or []]
    if len(paper_ids) != int(manifest.get("expected_papers") or 0) or len(set(paper_ids)) != len(
        paper_ids
    ):
        raise ValueError("bundle paper IDs are missing or duplicated")
    stage03 = _index(_read_rows(bundle_root, STAGE03_RELATIVE), "Stage03")
    stage04 = _index(_read_rows(bundle_root, STAGE04_DECISIONS_RELATIVE), "Stage04")
    stage05 = _index(_read_rows(bundle_root, STAGE05_DECISIONS_RELATIVE), "Stage05")
    candidates = _index(_read_rows(bundle_root, STAGE05_CANDIDATES_RELATIVE), "Stage05 candidate")
    for paper_id in paper_ids:
        if any(
            index.get(paper_id, {}).get("task_archetype") != TASK_ARCHETYPE
            for index in (stage03, stage04, stage05, candidates)
        ):
            raise ValueError(f"bundle archetype mismatch for {paper_id}")
        if (
            stage05[paper_id].get("passed") is not True
            or stage05[paper_id].get("decision") != "pass_to_stage06"
        ):
            raise ValueError(f"Stage05 paper is not pass_to_stage06: {paper_id}")
        from src.stages.stage06_task_builder.handoff import _embedded_candidate
        _embedded_candidate(stage05[paper_id], paper_id=paper_id)
    documents = _read_rows(bundle_root, STAGE04_DOCUMENTS_RELATIVE)
    if verify_document_paths:
        for row in documents:
            for key in ("source_path", "normalized_markdown_path", "content_blocks_path"):
                path = Path(str(row.get(key) or ""))
                if not path.is_file() or bundle_root not in path.resolve().parents:
                    raise ValueError(f"bundle document asset is missing or external: {key}")
    return manifest
