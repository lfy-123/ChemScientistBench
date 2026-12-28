"""One source-independent submission contract shared by both task modes.

Also installed beside the standalone phase gate in isolated Agent workspaces.
"""
from __future__ import annotations

TASK_MODES = ("autonomous_research", "paper_reproduction")
SUBMISSION_VERSION = "research-submission/v1-20261014"
SAFE_PATH_PATTERN = r"^(?!/)(?![A-Za-z]:)(?!.*\\)(?!.*\x00)(?!.*(?:^|/)\.{1,2}(?:/|$))[^/]+(?:/[^/]+)*$"


def submission_contract() -> dict:
    text = {"type": "string", "minLength": 1}
    texts = {"type": "array", "items": text}
    ids = {**texts, "minItems": 1, "uniqueItems": True}
    paths = {"type": "array", "items": {**text, "pattern": SAFE_PATH_PATTERN}, "uniqueItems": True}

    def obj(properties, required=None):
        return {"type": "object", "properties": properties,
                "required": list(properties) if required is None else required,
                "additionalProperties": False}

    def rows(properties, required=None):
        return {"type": "array", "items": obj(properties, required)}

    properties = {
        "schema_version": {"const": SUBMISSION_VERSION},
        "research_status": {"enum": ["complete", "partial", "execution_failed"]},
        "question_status": {"enum": ["resolved", "partially_resolved", "unresolved"]},
        "hypotheses": rows({"hypothesis_id": text, "statement": text, "status": text}),
        "investigations": rows({
            "investigation_id": text, "purpose": text, "method": text,
            "status": {"enum": ["completed", "partial", "failed"]},
            "artifact_paths": {**paths, "minItems": 1}, "outcome": text, "next_decision": text}),
        "evidence": rows({
            "evidence_id": text, "investigation_ids": ids, "description": text,
            "artifact_paths": {**paths, "minItems": 1},
            "quantities": rows({"name": text, "value": {"type": ["number", "null"]},
                                "unit": text, "conditions": text, "definition": text})}),
        "conclusions": rows({"conclusion_id": text, "statement": text,
                             "evidence_ids": ids, "scope_and_uncertainty": text}),
        "limitations": texts,
        "reproducibility": obj({"software": texts, "model_and_settings": text,
                                "artifact_index": {**paths, "minItems": 1}}),
    }
    schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", **obj(properties)}
    actual_work = {
        "investigations": {"minItems": 1, "contains": {"type": "object",
                           "properties": {"status": {"const": "completed"}}, "required": ["status"]}},
        "evidence": {"minItems": 1}, "conclusions": {"minItems": 1},
    }
    schema["allOf"] = [
        {"if": {"properties": {"research_status": {"const": "complete"}}, "required": ["research_status"]},
         "then": {"properties": actual_work}},
        {"if": {"properties": {"question_status": {"enum": ["resolved", "partially_resolved"]}}, "required": ["question_status"]},
         "then": {"properties": actual_work}},
        {"if": {"properties": {"research_status": {"enum": ["partial", "execution_failed"]}}, "required": ["research_status"]},
         "then": {"properties": {"limitations": {"minItems": 1}, "investigations": {"minItems": 1}}}},
        {"if": {"properties": {"research_status": {"const": "execution_failed"}}, "required": ["research_status"]},
         "then": {"properties": {"question_status": {"const": "unresolved"}}}},
    ]
    return {"required_files": ["report/results.json", "report/report.md", "research/"],
            "primary_result_file": "report/results.json", "result_schema": schema}


SUBMISSION_GUIDE = """# Submission guide

Submit `report/results.json`, `report/report.md`, and the actual inputs, outputs,
logs and analysis code under `research/`. Follow `submission_schema.json`.

Use stable IDs for hypotheses, investigations, evidence and conclusions. Every
evidence investigation ID and every conclusion evidence ID must resolve to a
submitted record. Refer to real files with safe relative paths; absolute paths,
parent-directory traversal and symlinks escaping the submission are forbidden.
List each referenced artifact in reproducibility.artifact_index. Preserve object,
state and unit mappings. Numerical evidence includes its definition, units and
conditions; use null with an explanation when a value is unavailable.

For each investigation record a brief purpose, chosen method, actual outcome and
any resulting decision. Do not provide private chain of thought. No fixed number
of hypotheses or tests is required. Requirements for stationary points, kinetics
or other model checks follow the claims actually made.

Research status is complete, partial or execution_failed. Question status is
resolved, partially_resolved or unresolved. These describe different things:
careful research can leave a question unresolved. Complete or resolved claims
require completed investigations, evidence and linked conclusions; a status label
alone establishes nothing. Failed work must include attempted inputs, error logs
and an explanation; do not invent missing results. Follow the evaluation environment's
resource limits. Report actual resource use in the readable report.

Scientific scoring is divided into final conclusion components addressing the question.
Only supported conclusions consistent with the source reference earn points, including
scientifically equivalent wording reached by independently chosen methods. Contradictory
conclusions receive no credit for the affected component, even when honestly supported;
report such disagreements and their evidence. Unresolved components receive no automatic
credit. Partial credit is for supported correct parts of the final answer, not effort.
Hypotheses, intermediate results, workflow and software choices have no separate points.
Actual execution, chemical identity, traceable evidence and valid comparisons are unscored
validity requirements: copying an answer without supporting work is insufficient. Numerical
evidence must use the specified quantity, units, reference state and comparable conditions.
Apply task-specific tolerances when specified. A numerical match alone is not evidence.
Account for numerical uncertainty and method sensitivity before ranking close results.
Schema acceptance checks structure and does not certify scientific completion.

In paper_reproduction (method-guided research), use the supplied route as the primary plan.
Document necessary departures, reasons and their impact in the report and method/outcome
records. In autonomous_research, choose your own research approach. Neither mode may
retrieve the source paper or search the Internet.
"""
