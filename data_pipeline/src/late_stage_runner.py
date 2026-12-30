from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterable

from src.config import load_config
from src.contracts import TASK_MODES, canonical_hash, safe_component, write_json
from src.core.io import sha256_file
from src.stages.stage06_task_builder.handoff import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    load_bound_stage05_decision,
    load_canonical_stage05_candidate,
)
from src.stages.stage06_task_builder.stage import run_stage06
from src.stages.stage07_task_judge.stage import run_stage07

STAGE_PATHS = {
    "stage02": "stage_02_experimental_screening/decisions.jsonl",
    "stage03": "stage_03_paper_screening/decisions.jsonl",
    "stage04": "stage_04_mineru_deep_normalization/decisions.jsonl",
    "documents": ("stage_04_mineru_deep_normalization/deep_normalization/documents.jsonl"),
    "fixed_selection": "_private/fixed_selection_manifest.jsonl",
}


def run_stage06_07_from_history(
    *,
    source_run: str | Path,
    stage05_source_run: str | Path | None = None,
    output: str | Path,
    config_path: str | Path | None = None,
    paper: str,
    harness: str = "codex",
    include_stage07: bool = True,
    expected_bundle_manifest_sha256: str | None = None,
) -> dict[str, Any]:
    if str(harness or "").strip().casefold() != "codex":
        raise ValueError("Stage06/07 production runner accepts only the Codex Agent harness")
    source_root = Path(source_run).expanduser().resolve()
    stage05_root = Path(stage05_source_run or source_run).expanduser().resolve()
    output_root = Path(output).expanduser().resolve()
    if not source_root.is_dir():
        raise FileNotFoundError(f"historical run directory does not exist: {source_root}")
    if not stage05_root.is_dir():
        raise FileNotFoundError(f"Stage05 source run does not exist: {stage05_root}")
    for input_root in {source_root, stage05_root}:
        if input_root == output_root or input_root in output_root.parents:
            raise ValueError("output must not be an input source run or one of its descendants")

    # A fixed late-stage bundle is an immutable scientific input, not merely a
    # convenient directory layout.  Verify its trust root and semantic cohort
    # before loading any rows; this also prevents a caller from silently
    # switching the five-paper sample between rounds.
    bundle_manifest_path = source_root / "bundle_manifest.json"
    if bundle_manifest_path.is_file():
        if stage05_root != source_root:
            raise ValueError(
                "formal late-stage bundle is self-contained; Stage05 source must equal source run"
            )
        from src.late_stage_bundle import verify_late_stage_bundle

        if not expected_bundle_manifest_sha256:
            raise ValueError("formal late-stage bundle requires an external bundle manifest SHA256")
        bundle_manifest = verify_late_stage_bundle(
            source_root,
            expected_manifest_sha256=expected_bundle_manifest_sha256,
        )
        expected_papers = int(bundle_manifest.get("expected_papers") or 0)
        declared_ids = sorted(str(value) for value in bundle_manifest.get("paper_ids") or [])
        if (
            expected_papers < 1
            or len(declared_ids) != expected_papers
            or len(set(declared_ids)) != expected_papers
        ):
            raise ValueError("formal Stage06/07 bundle paper IDs are missing or duplicated")
    else:
        if expected_bundle_manifest_sha256:
            raise ValueError(
                "expected bundle manifest SHA256 was supplied but source has no bundle manifest"
            )
        bundle_manifest = None

    inputs = load_historical_stage_inputs(
        source_root,
        stage05_source_run=stage05_root,
        paper=paper,
    )
    config = load_config(config_path)
    pipeline_mode = str(config.get("pipeline_mode") or "").strip()
    if pipeline_mode != PIPELINE_MODE:
        raise ValueError(
            f"late-stage runner requires root pipeline_mode={PIPELINE_MODE}; "
            f"got {pipeline_mode or 'missing'}"
        )
    for section in ("stage06", "stage07"):
        if not isinstance(config.get(section), dict):
            raise ValueError(f"config.{section} must be an object")
    output_root.mkdir(parents=True, exist_ok=True)
    # Include a monotonic nanosecond nonce and output identity so parallel
    # model runs cannot share the same history/run registry key.
    run_nonce = canonical_hash(
        {
            "paper_id": inputs["paper_id"],
            "output": str(output_root),
            "time_ns": time.time_ns(),
        }
    )[:10]
    run_id = (
        f"stage06-07-history-{safe_component(inputs['paper_id'])}-"
        f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}-{run_nonce}"
    )
    write_json(
        output_root / "historical_input_manifest.json",
        {
            "run_id": run_id,
            "pipeline_mode": PIPELINE_MODE,
            "task_type": TASK_TYPE,
            "source_run": str(source_root),
            "stage05_source_run": str(stage05_root),
            "paper_selector": paper,
            "paper_id": inputs["paper_id"],
            "doi": inputs.get("doi"),
            "candidate_source": inputs["candidate_source"],
            "canonical_stage05_handoff": inputs["candidates"][0]["canonical_stage05_handoff"],
            "input_hashes": {
                **{
                    key: canonical_hash(inputs[key])
                    for key in (
                        "stage02",
                        "stage03",
                        "stage04",
                        "documents",
                        "candidates",
                    )
                },
                "external_asset_contract": canonical_hash(
                    {
                        "status": inputs.get("external_assets_status"),
                        "assets": inputs.get("external_assets") or [],
                    }
                ),
            },
            "bundle_manifest_sha256": (
                sha256_file(bundle_manifest_path) if bundle_manifest is not None else None
            ),
            "bundle_paper_ids": sorted(
                str(value) for value in bundle_manifest.get("paper_ids") or []
            )
            if bundle_manifest is not None
            else None,
        },
    )

    if include_stage07:
        from src.stages.stage07_task_judge.package import preflight_release_validator
        write_json(output_root / "release_preflight.json", preflight_release_validator())
    builder_model = SimpleNamespace(config=dict(config["models"]["builder"]))
    stage06 = run_stage06(
        candidates=inputs["candidates"],
        stage02_records=inputs["stage02"],
        stage03_records=inputs["stage03"],
        stage04_records=inputs["stage04"],
        documents=inputs["documents"],
        config=config["stage06"],
        model=builder_model,
        workspace=output_root,
        run_id=run_id,
    )
    _assert_task_modes(stage06["records"], stage="stage06")

    stage07: dict[str, Any] | None = None
    stage07_handoffs = _stage07_ready_handoffs(stage06["records"])
    if include_stage07:
        judge_model = SimpleNamespace(config=dict(config["models"]["judge"]))
        stage07 = run_stage07(
            build_records=stage07_handoffs,
            config=config["stage07"],
            model=judge_model,
            workspace=output_root,
            run_id=run_id,
        )
        _assert_task_modes(stage07["records"], stage="stage07")

    summary = {
        "run_id": run_id,
        "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE,
        "paper_id": inputs["paper_id"],
        "doi": inputs.get("doi"),
        "harness": harness,
        "candidate_source": inputs["candidate_source"],
        "stage06": stage06["summary"],
        "stage07": stage07["summary"] if stage07 and stage07_handoffs else {"status": "not_run"},
    }
    write_json(output_root / "late_stage_run_summary.json", summary)
    return summary


def _stage07_ready_handoffs(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Select only atomically committed Stage06 handoffs for final audit.

    Only the single autonomous-research provisional handoff is eligible for
    the independent Stage07 audit.  A scientific rejection is never an audit
    input, and ``handoff_ready`` must be explicitly true.
    """

    eligible_decisions = {"provisional_constructed"}
    return [
        row
        for row in records
        if str(row.get("decision") or "") in eligible_decisions and row.get("handoff_ready") is True
    ]


def _assert_task_modes(
    records: Iterable[dict[str, Any]],
    *,
    stage: str,
) -> None:
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            raise ValueError(f"{stage} emitted a non-object record at index {index}")
        if row.get("pipeline_mode") != PIPELINE_MODE:
            raise ValueError(
                f"{stage} emitted a record outside pipeline_mode={PIPELINE_MODE}: {index}"
            )
        if row.get("task_type") != TASK_TYPE:
            raise ValueError(f"{stage} emitted a record outside task_type={TASK_TYPE}: {index}")
        for mode, result in (row.get("mode_results") or {}).items():
            if mode not in TASK_MODES or result.get("task_type") != mode:
                raise ValueError(f"{stage} emitted an invalid task mode: {mode}")
        ready = row.get("handoff_ready" if stage == "stage06" else "publish_ready")
        expected = list(TASK_MODES) if ready else []
        if row.get("release_modes") != expected or any(
            row["mode_results"].get(mode, {}).get("release_modes") != [mode] for mode in expected
        ):
            raise ValueError(f"{stage} emitted a non-canonical release_modes value: {index}")


def load_historical_stage_inputs(
    source_run: str | Path,
    *,
    stage05_source_run: str | Path | None = None,
    paper: str,
) -> dict[str, Any]:
    root = Path(source_run).expanduser().resolve()
    stage05_root = Path(stage05_source_run or source_run).expanduser().resolve()
    paths_by_key = {key: _recursive_paths(root, relative) for key, relative in STAGE_PATHS.items()}
    paper_id = (
        paper
        if re.fullmatch(r"paper_[A-Za-z0-9]+", paper.strip())
        else _resolve_paper_id_from_paths(paths_by_key.values(), paper)
    )
    loaded: dict[str, list[dict[str, Any]]] = {
        key: _read_paths_for_paper(paths, paper_id=paper_id) for key, paths in paths_by_key.items()
    }
    filtered = {
        key: _latest_rows(
            [row for row in rows if str(row.get("paper_id") or "") == paper_id],
            key_field="document_id" if key == "documents" else "paper_id",
        )
        for key, rows in loaded.items()
    }
    filtered["documents"] = _rebind_stale_document_paths(
        filtered.get("documents") or [],
        source_root=root,
    )
    candidate = load_canonical_stage05_candidate(
        stage05_root,
        paper_id=paper_id,
    )
    stage05_decision = load_bound_stage05_decision(candidate)
    candidate_source = "canonical_stage05_decision_handoff"
    for key in ("stage02", "stage03", "stage04", "documents"):
        if not filtered.get(key):
            raise ValueError(f"historical input {key} is missing for paper {paper_id}")
    _assert_candidate_upstream_bindings(
        candidate,
        stage02=filtered["stage02"],
        stage03=filtered["stage03"],
        stage04=filtered["stage04"],
        paper_id=paper_id,
    )
    doi = next(
        (
            row.get("doi")
            for key in ("stage02", "stage03", "documents")
            for row in filtered[key]
            if row.get("doi")
        ),
        None,
    )
    stage04_external_contracts = {
        canonical_hash(
            {
                "status": row.get("external_assets_status"),
                "assets": row.get("external_assets") or [],
            }
        ): {
            "status": row.get("external_assets_status"),
            "assets": row.get("external_assets") or [],
        }
        for row in filtered["stage04"]
    }
    if len(stage04_external_contracts) != 1:
        raise ValueError(f"historical input has conflicting external asset contracts: {paper_id}")
    external_contract = next(iter(stage04_external_contracts.values()))
    return {
        "paper_id": paper_id,
        "doi": doi,
        "candidate_source": candidate_source,
        "stage02": filtered["stage02"],
        "stage03": filtered["stage03"],
        "stage04": filtered["stage04"],
        "documents": filtered["documents"],
        "candidates": [candidate],
        "stage05_decisions": [stage05_decision],
        "external_assets_status": external_contract["status"],
        "external_assets": external_contract["assets"],
    }


def _assert_candidate_upstream_bindings(
    candidate: dict[str, Any],
    *,
    stage02: list[dict[str, Any]],
    stage03: list[dict[str, Any]],
    stage04: list[dict[str, Any]],
    paper_id: str,
) -> None:
    """Cross-check the canonical candidate against the loaded upstream rows.

    The Stage05 decision is authoritative for candidate identity, but its
    embedded object must still agree with the Stage03/04 rows actually loaded
    for the requested paper.  This prevents a stale or cross-paper candidate
    from passing merely because its own internal hashes are self-consistent.
    """

    if len(stage02) != 1 or len(stage03) != 1 or len(stage04) != 1:
        raise ValueError(
            f"expected exactly one Stage02, Stage03 and Stage04 row for {paper_id}; "
            f"got {len(stage02)}, {len(stage03)} and {len(stage04)}"
        )
    upstream_stage02 = stage02[0]
    upstream_stage03 = stage03[0]
    upstream_stage04 = stage04[0]
    for label, row in (
        ("Stage02", upstream_stage02),
        ("Stage03", upstream_stage03),
        ("Stage04", upstream_stage04),
    ):
        row_archetype = row.get("task_archetype")
        if (
            row.get("paper_id") != paper_id
            or row.get("pipeline_mode") != PIPELINE_MODE
            or row.get("task_type") != TASK_TYPE
            or row_archetype != TASK_ARCHETYPE
        ):
            raise ValueError(f"{label} row has a conflicting pipeline contract for {paper_id}")
    stage03_version = str(upstream_stage03.get("stage03_contract_version") or "").strip()
    stage04_version = str(upstream_stage04.get("stage04_contract_version") or "").strip()
    if candidate.get("upstream_stage03_contract_version") != stage03_version:
        raise ValueError(f"candidate/Stage03 contract version mismatch for {paper_id}")
    if candidate.get("upstream_stage04_contract_version") != stage04_version:
        raise ValueError(f"candidate/Stage04 contract version mismatch for {paper_id}")
    from src.core.role_boundaries import stage03_screening_hash
    from src.stages.paper_screening import BINDING_FIELDS
    stage03_binding = {key: upstream_stage03.get(key) for key in BINDING_FIELDS}
    if candidate.get("stage03_binding") != stage03_binding:
        raise ValueError(f"candidate/Stage03 binding content mismatch for {paper_id}")

    if candidate.get("stage03_binding_hash") != canonical_hash(stage03_binding):
        raise ValueError(f"candidate/Stage03 binding hash mismatch for {paper_id}")
    packet = upstream_stage04.get("source_asset_packet")
    if not isinstance(packet, dict):
        raise ValueError(f"Stage04 source asset packet is missing for {paper_id}")
    if candidate.get("stage04_packet_hash") != packet.get("packet_hash"):
        raise ValueError(f"candidate/Stage04 packet hash mismatch for {paper_id}")
    packet_assets = packet.get("machine_readable_structure_assets") or []
    packet_asset_hash = canonical_hash(packet_assets)
    if candidate.get("stage04_asset_manifest_hash") != packet_asset_hash:
        raise ValueError(f"candidate/Stage04 asset manifest hash mismatch for {paper_id}")
    completeness = upstream_stage04.get("stage04_completeness") or {}
    if completeness.get("stage03_screening_hash") != stage03_screening_hash(upstream_stage03):
        raise ValueError(f"Stage04 used different Stage03 screening evidence for {paper_id}")
    expected_evidence_hash = str(completeness.get("evidence_index_hash") or "").strip()
    if not expected_evidence_hash or candidate.get("evidence_packet_hash") != expected_evidence_hash:
        raise ValueError(f"candidate/Stage04 evidence packet hash mismatch for {paper_id}")



def _recursive_paths(root: Path, relative: str) -> list[Path]:
    """Return every historical JSONL shard without parsing unrelated records."""

    paths: set[Path] = set(root.glob(f"batches/*/microbatches/*/{relative}"))
    paths.update(root.glob(f"batches/*/{relative}"))
    paths.update(root.glob(f"microbatches/*/{relative}"))
    direct = root / relative
    if direct.is_file():
        paths.add(direct)
    return sorted(paths)


def _rebind_stale_document_paths(
    documents: Iterable[dict[str, Any]],
    *,
    source_root: Path,
) -> list[dict[str, Any]]:
    """Rebind stale derived-document paths to files inside the current run.

    Historical subsets can retain absolute paths from the run they were
    copied from even though the subset itself contains the immutable Stage04
    and Stage01 normalized assets.  Stage06 consumes those derived assets,
    not the raw PDF.  Preserve every still-valid path; otherwise resolve by
    exact ``document_id`` and filename, preferring Stage04 deep normalization
    over the Stage01 fallback.  More than one candidate at the same priority
    is an ambiguous historical input and must block instead of being chosen
    by filesystem ordering.
    """

    root = source_root.expanduser().resolve()
    output: list[dict[str, Any]] = []
    for original in documents:
        document = dict(original)
        document_id = str(document.get("document_id") or "").strip()
        if not document_id:
            output.append(document)
            continue
        rebindings: list[dict[str, str]] = []
        for key, filename in (
            ("normalized_markdown_path", "normalized_document.md"),
            ("content_blocks_path", "content_blocks.jsonl"),
        ):
            declared = str(document.get(key) or "").strip()
            if declared and Path(declared).expanduser().is_file():
                continue
            resolved, tier = _resolve_derived_document_path(
                root,
                document_id=document_id,
                filename=filename,
            )
            if resolved is None:
                continue
            document[key] = str(resolved)
            rebindings.append(
                {
                    "field": key,
                    "original_path": declared,
                    "resolved_path": str(resolved),
                    "source_tier": tier,
                }
            )
        if rebindings:
            document["late_stage_path_rebindings"] = rebindings
        output.append(document)
    return output


def _resolve_derived_document_path(
    source_root: Path,
    *,
    document_id: str,
    filename: str,
) -> tuple[Path | None, str]:
    safe_document_id = safe_component(document_id)
    tiers = (
        (
            "stage04_deep_normalization",
            (
                "**/stage_04_mineru_deep_normalization/"
                f"deep_normalization/normalized/{safe_document_id}/{filename}"
            ),
        ),
        (
            "stage01_normalization",
            (f"**/stage_01_document_preparation/normalized/{safe_document_id}/{filename}"),
        ),
    )
    for tier, pattern in tiers:
        candidates = sorted(
            {path.resolve() for path in source_root.glob(pattern) if path.is_file()}
        )
        if len(candidates) > 1:
            content_hashes = {sha256_file(path) for path in candidates}
            if len(content_hashes) > 1:
                rendered = ", ".join(str(path) for path in candidates)
                raise ValueError(
                    "ambiguous derived document asset in historical source run: "
                    f"document_id={document_id}, filename={filename}, "
                    f"tier={tier}, candidates=[{rendered}]"
                )
        if candidates:
            return candidates[0], tier
    return None, "unavailable"


def _read_paths_for_paper(paths: Iterable[Path], *, paper_id: str) -> list[dict[str, Any]]:
    """Stream-filter large JSONL shards before decoding their full payloads."""

    output: list[dict[str, Any]] = []
    for path in paths:
        with path.open("r", encoding="utf-8") as handle:
            for line in handle:
                if paper_id not in line:
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(row, dict) and str(row.get("paper_id") or "") == paper_id:
                    output.append(row)
    return output


def _resolve_paper_id_from_paths(path_groups: Iterable[Iterable[Path]], selector: str) -> str:
    normalized = selector.strip().casefold()
    matches: set[str] = set()
    for paths in path_groups:
        for path in paths:
            with path.open("r", encoding="utf-8") as handle:
                for line in handle:
                    if normalized not in line.casefold():
                        continue
                    try:
                        row = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if not isinstance(row, dict):
                        continue
                    paper_id = str(row.get("paper_id") or "")
                    doi = str(row.get("doi") or "").casefold()
                    if paper_id == selector or doi == normalized:
                        matches.add(paper_id)
    matches.discard("")
    if not matches:
        raise ValueError(f"paper selector was not found in historical run: {selector}")
    if len(matches) != 1:
        raise ValueError(f"paper selector is ambiguous: {selector} -> {sorted(matches)}")
    return matches.pop()


def _latest_rows(rows: list[dict[str, Any]], *, key_field: str) -> list[dict[str, Any]]:
    output: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(rows):
        key = str(row.get(key_field) or f"row-{index}")
        previous = output.get(key)
        if previous is None or str(row.get("created_at") or "") >= str(
            previous.get("created_at") or ""
        ):
            output[key] = row
    return list(output.values())
