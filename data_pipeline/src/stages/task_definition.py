"""Source-bound public wording, separate from the Stage06-authored source references.

Mechanical checks account for every change. Stage07 independently decides whether
the wording still describes the same system and author-computed scientific problem.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

CHANGE_TYPES = {"neutral_rewording", "identity_clarification", "source_correction", "withhold_author_guidance"}
COMPUTATIONAL_CHEMISTRY_SCOPE_VERSION = "connected-computational-chemistry/v1-20261103"

RELEASE_INSTRUCTIONS = """Release format for the paired task:
The packager exports only the solver files to agent_input/: task.md, submission_schema.json,
submission_guide.md and data/. Only method_guided adds computational_route.md, generated from
guidance_markdown. The two views have the same targets, evidence requirements and grading.
Keep task_info.json outside the solver files. Its data paths start at data/, not agent_input/.
Only report/results.json and report/report.md are required submissions; evidence files are
referenced by relative path. Do not add a directory or another file as a mandatory deliverable.

The four private grading files are published unchanged. Set the same paper_id in all four.
Check the entire chain:
- evidence_map.json: evidence[].evidence_id resolves each cited source.
- reference_key_points.json: items[].key_point_id identifies unscored source support.
- reference_conclusions.json: items[].conclusion_id identifies one final claim, supported by
  supporting_key_point_ids and evidence_ids. Use nonempty, unique string IDs throughout.
- scoring_rules.json: write scientific_requirements as a single string, not an array or object.
  rules[].reference_id equals the conclusion_id. scientific_rubric contains
  exactly one entry per conclusion with these seven fields: id (the conclusion_id), kind
  ("conclusion"), description (the exact statement), evidence_ids (same IDs in the same order),
  rule_ids (just the matching rule_id), required_for_success (true), max_score (positive number).
  Weights appear only in max_score and sum to exactly 100. Each rule has a concrete expected
  answer, required_conditions (nonempty list of {id, description} with distinct IDs), and
  binding={artifact_paths:["report/results.json"],fields:["$.conclusions","$.evidence"],comparison:str}.
  For numeric rules also include "$.evidence[*].quantities[*].value" in fields and omit
  partial_credit. For nonnumeric rules use partial_credit={mode:"judged",description:str}
  describing what independently supported parts earn credit. Never use numeric strings.

The packager supplies the manifest. Never require research_contract.json, task_definition.json,
method_guided_protocol.json, paper_route.md or any audit record to interpret a published rule.
These are internal construction records, not solver inputs or grading files.
"""

COMPUTATIONAL_CHEMISTRY_SCOPE_INSTRUCTIONS = """COMPUTATIONAL CHEMISTRY SCOPE (applies to BOTH modes):
"Complete computational investigation" means the complete, connected COMPUTATIONAL CHEMISTRY
part of the paper, not every analysis performed with software. Establish this boundary from
the original article/SI before defining objectives, missing essential inputs or final conclusions.
Include quantum/electronic-structure chemistry, periodic atomistic solids and surfaces,
molecular/atomistic simulation and free energies, molecular docking and biomolecular modelling,
polymer/soft-matter molecular simulation, excited-state dynamics, and chemistry-focused
cheminformatics, molecular property prediction or molecular design, when actually performed
and supported by author results. These examples do not prescribe a solver method.
Exclude ancillary transcriptomic differential-expression/PPI/pathway-enrichment analyses,
clinical or other standalone statistics, geometric fitting, and continuum finite-element
mechanical, thermal, electromagnetic or device modelling from the assessed investigation.
Classify by the scientific objects and computed outcomes, not a software name or keyword:
trajectory statistics, atomistic diffusion, chemical free-energy analysis and molecular
machine learning remain chemistry when they answer the chemical question. A continuum
component used within a molecular electronic-structure/solvation model is not by itself a
reason to exclude that chemistry calculation.
Inventory included chemistry and excluded ancillary work with source evidence and reasons.
Exclude ancillary outcomes from public objectives, required deliverables, scored conclusions,
and the reference plan for method-guided research. Ancillary observations may supply necessary context
but are not extra targets. Their absent datasets alone must not block a chemistry task.
If chemistry genuinely depends on an ancillary result to define a necessary chemical system
or condition, require only the source-supported neutral input needed to start the chemistry,
not reproduction of the ancillary analysis; never invent that input when it is unavailable.
For docking/MD plus RNA-seq, cover the connected binding/dynamics questions; missing RNA-seq
reads or count matrices alone are not grounds for rejection. For periodic DFT plus particle
FEM, cover the connected atomistic structure/electronic-chemistry questions; do not require
particle deformation, continuum polarization/voltage or device performance as chemistry targets,
or infer these outcomes from DFT alone. Distinguish those from actual atomistic polarization.
Within the chemistry boundary retain all connected scientific purposes and relationships;
do not cherry-pick one easy descriptor or discard an unresolved essential chemical comparison.
A paper without a substantive, startable author-computed chemistry question is unsuitable.
Unresolved chemical identities, conflicting essential chemistry results, and genuinely missing
essential chemical inputs/references remain grounds for source-supported rejection.
"""

DEFINITION_INSTRUCTIONS = """Stage06 independently authors evaluation/research_contract.json from original
paper/SI evidence. No upstream task design is authoritative. Its public projection should already
be neutral and self-contained. If public wording needs subsequent correction, write
PRIVATE evaluation/task_definition.json with EXACTLY scientific_question, inputs, changes.
scientific_question and inputs are the final system.json projection; inputs have input_id,kind,content.
Preserve existing IDs, kinds and order. Every changed question/input needs exactly one changes row:
{subject_id: scientific_question or the existing input_id, change_type: neutral_rewording |
identity_clarification | source_correction | withhold_author_guidance, reason: nonempty explanation,
evidence_ids: [original-source IDs]}. Include all cited IDs in evidence_map.json.
Permitted: neutralize a prescribed mechanistic explanation/descriptor while retaining the same
author-computed scientific problem; clarify graph/stereochemistry from an unambiguous source;
correct an upstream transcription/naming error; remove a nonessential answer-bearing nonidentity
input with withhold_author_guidance. A source_correction to scientific_question may organize the
paper's connected author-performed computational chemistry investigation into one question when the initial Stage06 wording
covered only a substep. Document the full scope mapping and source evidence, retain the same
chemical system and actual computational references, and do not invent missing inputs or results.
This never licenses adding ancillary non-chemistry objectives to complete the whole article.
Never remove identities, silently change conditions, switch
systems/questions or invent computed results. Stage07 must independently verify each change.
Actual contradictory author coordinate/results records are not cured by choosing a convenient
value or changing the question. Preserve unresolved source limitations and reject if essential.
Both modes may add neutral, source-supported identity assets (e.g. graph-explicit names/SMILES)
with private public_assets provenance. Author optimized geometries are not neutral identity assets
in autonomous mode. No universal requirement for original input decks or optimized coordinates:
an unambiguous molecular graph and adequate reference context can suffice. Lack of author-chosen
starting geometry is different from an undefined molecule. Do not invent unreported parameters.
"""


def public_projection(contract: dict[str, Any]) -> dict[str, Any]:
    return {
        "scientific_question": contract.get("scientific_question"),
        "inputs": [{k: row.get(k) for k in ("input_id", "kind", "content")}
                   for row in contract.get("public_inputs", [])],
    }


def load_task_definition(evaluation: Path, contract: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """Return the declared public projection plus any ledger/binding errors."""
    original = public_projection(contract)
    path = evaluation / "task_definition.json"
    if not path.exists():
        return original, []
    try:
        definition = json.loads(path.read_text())
        evidence = json.loads((evaluation / "evidence_map.json").read_text())["evidence"]
        evidence_ids = {row["evidence_id"] for row in evidence}
        if not isinstance(definition, dict) or set(definition) != {"scientific_question", "inputs", "changes"}:
            raise ValueError("invalid definition fields")
        if not isinstance(definition["scientific_question"], str) or not definition["scientific_question"].strip():
            raise ValueError("empty question")
        rows, changes = definition["inputs"], definition["changes"]
        if not isinstance(rows, list) or not isinstance(changes, list):
            raise ValueError("invalid definition lists")
        before = {row["input_id"]: row for row in original["inputs"]}
        after = {}
        for row in rows:
            if (not isinstance(row, dict) or set(row) != {"input_id", "kind", "content"}
                    or row.get("input_id") not in before or row["input_id"] in after
                    or row["kind"] != before[row["input_id"]]["kind"]
                    or not isinstance(row["content"], str) or not row["content"].strip()):
                raise ValueError("input IDs/kinds must be preserved with nonempty content")
            after[row["input_id"]] = row
        if list(after) != [key for key in before if key in after]:
            raise ValueError("input order changed")
        changed = {key for key in before if before[key] != after.get(key)}
        if original["scientific_question"] != definition["scientific_question"]:
            changed.add("scientific_question")
        seen = set()
        for row in changes:
            if not isinstance(row, dict) or set(row) != {"subject_id", "change_type", "reason", "evidence_ids"}:
                raise ValueError("invalid change fields")
            key, kind, ids = row["subject_id"], row["change_type"], row["evidence_ids"]
            if key not in changed or key in seen or kind not in CHANGE_TYPES:
                raise ValueError("unmatched or duplicate change")
            if not isinstance(row["reason"], str) or not row["reason"].strip():
                raise ValueError("change reason missing")
            if (not isinstance(ids, list) or not ids or not all(isinstance(i, str) for i in ids)
                    or len(set(ids)) != len(ids) or not set(ids) <= evidence_ids):
                raise ValueError("change evidence missing from private evidence map")
            if key == "scientific_question":
                if kind not in {"neutral_rewording", "source_correction"}:
                    raise ValueError("invalid question change type")
            elif key not in after:
                if before[key]["kind"] == "identity" or kind != "withhold_author_guidance":
                    raise ValueError("only nonessential author guidance can be withheld")
            elif kind == "withhold_author_guidance" or (kind == "identity_clarification" and before[key]["kind"] != "identity"):
                raise ValueError("change type does not match input")
            seen.add(key)
        if seen != changed:
            raise ValueError("every changed question/input needs exactly one ledger entry")
        return {k: definition[k] for k in ("scientific_question", "inputs")}, []
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return original, [f"task_definition_invalid:{exc}"]
