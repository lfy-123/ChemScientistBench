from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

from src.core.concurrency import ordered_parallel_map
from src.core.io import sha256_file, stable_id
from src.core.logging import log_progress
from src.stages.stage01_document_preparation.document_role import classify_document_role

PAPER_METADATA_FIELDS = (
    "title",
    "doi",
    "journal_name",
    "journal_name_raw",
    "journal_name_canonical",
    "journal_alias_normalization",
    "journal_tier",
    "journal_tier_policy_version",
    "issn",
    "article_url",
    "publication_date",
    "publication_date_normalized",
    "publication_year",
    "priority_eligible",
    "selection_index",
    "dataset",
)


def inventory_corpus(root: str | Path, *, workers: int = 1) -> list[dict[str, Any]]:
    root = Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Corpus directory does not exist: {root}")

    paths = sorted(path for path in root.rglob("*") if path.suffix.lower() == ".pdf" and path.is_file())

    def inspect(path: Path) -> tuple[str, dict[str, Any]]:
        return sha256_file(path), pdf_info(path)

    inspected = ordered_parallel_map(
        inspect,
        paths,
        max_workers=workers,
        on_complete=lambda completed, total, _index, path, _result: log_progress(
            "stage_01_inventory", completed, total, path.name
        ),
    )

    records: list[dict[str, Any]] = []
    hash_owner: dict[str, tuple[str, str]] = {}
    for path, (digest, info) in zip(paths, inspected, strict=True):
        document_id = stable_id("doc", digest)
        owner = hash_owner.get(digest)
        duplicate_of = owner[0] if owner else None
        duplicate_of_source_path = owner[1] if owner else None
        if owner is None:
            hash_owner[digest] = (document_id, str(path.resolve()))
        bundle_root, paper_metadata = _paper_bundle(path, root)
        manifest_document = _manifest_document(path, bundle_root, paper_metadata)
        document_role = str(
            manifest_document.get("document_role")
            or classify_document_role(path, info.get("Title"))
        )
        paper_id = str(paper_metadata.get("paper_id") or f"paper_{digest[:16]}")
        records.append(
            {
                "document_id": document_id,
                "paper_id": paper_id,
                "source_path": str(path.resolve()),
                "relative_path": str(path.relative_to(root)),
                "paper_relative_path": (
                    str(path.relative_to(bundle_root)) if bundle_root is not None else path.name
                ),
                "paper_bundle_path": str(bundle_root) if bundle_root is not None else None,
                "file_name": path.name,
                "sha256": digest,
                "size_bytes": path.stat().st_size,
                "page_count": info.get("Pages"),
                "pdf_metadata": info,
                "document_role": document_role,
                **{
                    key: paper_metadata.get(key)
                    for key in PAPER_METADATA_FIELDS
                    if key != "dataset"
                },
                "source_dataset": paper_metadata.get("dataset"),
                "source_record": paper_metadata.get("source_record") or {},
                "source_remote_uri": manifest_document.get("remote_uri"),
                "duplicate_of": duplicate_of,
                "duplicate_of_source_path": duplicate_of_source_path,
                "inventory_status": "duplicate" if duplicate_of else "canonical",
            }
        )
    return records


def group_inventory_by_paper(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, dict[str, Any]] = {}
    for record in records:
        paper_id = str(record["paper_id"])
        paper = grouped.setdefault(
            paper_id,
            {
                "paper_id": paper_id,
                **{key: record.get(key) for key in PAPER_METADATA_FIELDS if key != "dataset"},
                "source_dataset": record.get("source_dataset"),
                "paper_bundle_path": record.get("paper_bundle_path"),
                "main_documents": [],
                "supplementary_documents": [],
            },
        )
        key = (
            "supplementary_documents"
            if record.get("document_role") == "supplementary"
            else "main_documents"
        )
        paper[key].append(record["document_id"])
    return list(grouped.values())


def read_paper_manifest(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or not re.fullmatch(r"[a-zA-Z0-9_-]+", str(value.get("paper_id") or "")):
        raise ValueError(f"Expected a paper_id in {path}")
    return value


def _paper_bundle(path: Path, corpus_root: Path) -> tuple[Path | None, dict[str, Any]]:
    for parent in path.parents:
        if parent == corpus_root.parent:
            break
        manifest = parent / "paper.json"
        if manifest.is_file():
            return parent, read_paper_manifest(manifest)
        if parent == corpus_root:
            break
    return None, {}


def _manifest_document(
    path: Path, bundle_root: Path | None, paper_metadata: dict[str, Any]
) -> dict[str, Any]:
    if bundle_root is None:
        return {}
    relative = str(path.relative_to(bundle_root))
    main = paper_metadata.get("main_document") or {}
    if main.get("relative_path") == relative:
        return {**main, "document_role": "main_paper"}
    for document in paper_metadata.get("supplementary_documents") or []:
        if document.get("relative_path") == relative:
            return {**document, "document_role": "supplementary"}
    return {}


def pdf_info(path: str | Path) -> dict[str, Any]:
    try:
        result = subprocess.run(
            ["pdfinfo", str(path)],
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, FileNotFoundError):
        return {}
    output: dict[str, Any] = {}
    for line in result.stdout.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if key == "Pages":
            try:
                output[key] = int(value)
                continue
            except ValueError:
                pass
        output[key] = value
    return output
