from __future__ import annotations

import json
from typing import Any
from src.contracts import TASK_MODES


def _object_schema(
    required: list[str],
    properties: dict[str, Any],
    *,
    additional_properties: bool = True,
) -> dict[str, Any]:
    """Build the JSON Schema used by the two Codex terminal receipts.

    The schema intentionally describes only the terminal control-plane receipt.
    Scientific artifacts live in the Agent workspace and are validated by the
    shared phase Gate; they are never transported as a compiler response.
    """

    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": required,
        "properties": properties,
        "additionalProperties": additional_properties,
    }


_RECEIPT_COMMON = {
    "paper_id": {"type": "string", "minLength": 1},
    "pipeline_mode": {"const": "autonomous_research"},
    "task_type": {"enum": list(TASK_MODES)},
    "task_archetype": {"const": "author_computation_grounded_research"},
    # File-first phases have one terminal receipt location.  Keeping this as a
    # schema constant prevents a model from confusing the task artifact root
    # with the control-plane receipt path (a failure that otherwise causes
    # needless retries after all scientific files were written).
    "artifact_path": {"type": "string", "minLength": 1},
    "release_modes": {
        "type": "array",
        "items": {"enum": list(TASK_MODES)},
        "uniqueItems": True,
    },
    "summary": {"type": "string", "minLength": 1},
    "self_check_status": {"const": "passed"},
    "external_gate_status": {"enum": ["pending", "passed"]},
    "snapshot_hash": {"type": "string", "minLength": 1},
    "output_manifest_sha256": {"type": "string", "minLength": 1},
    "failure_code": {"type": "string"},
    "failure_reasons": {
        "type": "array",
        "items": {"type": "object", "additionalProperties": True},
    },
}

_SCIENTIFIC_FAILURE_REASON = {
    "type": "object",
    "required": ["code", "details", "evidence_ids", "checked_sources"],
    "properties": {
        "code": {"type": "string", "minLength": 1},
        "details": {"type": "string", "minLength": 1},
        "evidence_ids": {
            "type": "array",
            "items": {"type": "string", "minLength": 1},
            "minItems": 1,
        },
        "checked_sources": {
            "type": "array",
            "items": {"type": "string", "minLength": 1},
            "minItems": 1,
        },
    },
    "additionalProperties": True,
}

from src.stages.author_computation import AUDIT_DIMENSIONS

_AUDIT_ITEM = {
    "type": "object",
    "required": ["status", "finding", "evidence", "repairs"],
    "properties": {
        "status": {"enum": ["passed", "failed", "repaired"]},
        "finding": {"type": "string", "minLength": 1},
        "evidence": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        "repairs": {"type": "array", "items": {"type": "string"}},
    },
    "additionalProperties": True,
}


# The Agent returns only this small receipt. The task tree is written directly
# under outputs/ and is not represented by this JSON object.
STAGE06_SYNTHESIS_SCHEMA = _object_schema(
    [
        "decision",
        "paper_id",
        "pipeline_mode",
        "task_type",
        "task_archetype",
        "artifact_path",
        "release_modes",
        "summary",
        "self_check_status",
        "external_gate_status",
        "snapshot_hash",
        "output_manifest_sha256",
        "milestones",
    ],
    {
        "decision": {"enum": ["constructed", "scientific_rejection", "technical_blocked"]},
        **_RECEIPT_COMMON,
        "artifact_path": {"const": "outputs/construction_receipt.json"},
        "failure_code": {"type": "string", "minLength": 1},
        "failure_reasons": {
            "type": "array",
            "items": _SCIENTIFIC_FAILURE_REASON,
            "minItems": 1,
        },
        "milestones": {"type": "object", "additionalProperties": True},
    },
    additional_properties=False,
)
STAGE06_SYNTHESIS_SCHEMA["allOf"] = [
    {
        "if": {"properties": {"decision": {"enum": ["scientific_rejection", "technical_blocked"]}}},
        "then": {"required": ["failure_code", "failure_reasons"]},
    }
]


def exact_receipt_replay_schema(receipt: dict[str, Any]) -> dict[str, Any]:
    """Return a closed schema that permits exactly one terminal receipt.

    This is used only after an Agent has already written a schema-valid receipt
    and the CLI final response failed byte-independent JSON object equality.
    The retry remains a real Codex Agent turn, but structured output can no
    longer paraphrase a summary, mistype a digest, omit an empty array, or add
    a retired control field.  JSON round-tripping also detaches the schema from
    the caller's mutable object.
    """

    frozen = json.loads(json.dumps(receipt, ensure_ascii=False))
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": list(frozen),
        "properties": {key: {"const": value} for key, value in frozen.items()},
        "additionalProperties": False,
    }


# Stage07 is an independent audit receipt. It must carry an explicit repair
# record even when no files changed, so an approved artifact is auditable.
STAGE07_SINGLE_MODE_AUDIT_SCHEMA = _object_schema(
    [
        "audit_decision",
        "paper_id",
        "pipeline_mode",
        "task_type",
        "task_archetype",
        "artifact_path",
        "release_modes",
        "external_gate_status",
        "changed_files",
        "repairs",
        "remaining_issues",
        "self_check_status",
        "snapshot_hash",
        "output_manifest_sha256",
        "audit_evidence",
        "source_snapshot_hash",
        "summary",
        "task_instruction_preserved",
        "scientific_audit",
    ],
    {
        "audit_decision": {
            "enum": [
                "approved",
                "approved_with_repairs",
                "rejected_scientific_unrepairable",
                "technical_blocked",
            ]
        },
        **_RECEIPT_COMMON,
        "artifact_path": {"const": "outputs/audited_task"},
        "changed_files": {"type": "array", "items": {"type": "string"}},
        "repairs": {
            "type": "array",
            "items": {"type": "object", "additionalProperties": True},
        },
        "remaining_issues": {
            "type": "array",
            "items": {"type": "object", "additionalProperties": True},
        },
        "audit_evidence": {
            "type": "array",
            "items": {"type": "object", "additionalProperties": True},
            "minItems": 1,
        },
        "task_instruction_preserved": {"type": "boolean"},
        "scientific_audit": {
            "type": "object",
            "required": list(AUDIT_DIMENSIONS),
            "properties": {key: _AUDIT_ITEM for key in AUDIT_DIMENSIONS},
            "additionalProperties": False,
        },
        "source_snapshot_hash": {"type": "string", "minLength": 1},
    },
    additional_properties=False,
)


__all__ = ["STAGE06_SYNTHESIS_SCHEMA", "STAGE07_SINGLE_MODE_AUDIT_SCHEMA"]
