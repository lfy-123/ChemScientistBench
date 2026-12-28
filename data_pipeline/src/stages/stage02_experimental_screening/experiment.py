"""Classify original chemical studies with author computations; SI is optional at triage."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from src.contracts import (
    PIPELINE_MODE,
    TASK_ARCHETYPE,
    TASK_TYPE,
    assert_pipeline_contract,
    decision_counts,
    read_jsonl,
    record_header,
    write_json,
    write_jsonl,
)
from src.core.concurrency import ordered_parallel_map
from src.stages.stage02_experimental_screening.evidence import build_evidence_packet

STAGE02_MECHANISM_VERSION = "author-computation-stage02/v2-general-chemistry-20261023"
EXPERIMENTAL_DECISIONS = {
    "experimental_only",
    "experiment_led_hybrid",
    "non_experimental_article",
    "uncertain",
}
ARTICLE_ROLE_SIGNALS = {"original_research", "non_original", "uncertain"}

_COMPUTATIONAL_SIGNAL_RE = re.compile(
    r"\b(?:density\s+functional|\bDFT\b|ab\s+initio|quantum\s+chem|"
    r"molecular\s+dynamics|\bMD\b|Monte\s+Carlo|QM/MM|microkinetic|"
    r"molecular\s+docking|\bdocking\b|in\s+silico\s+docking|"
    r"electrochemical\s+simulation(?:s)?|kinetic\s+model(?:s)?|"
    r"process\s+simulation|Aspen\s+Plus|"
    r"transition[- ]state|nudged\s+elastic|periodic\s+(?:DFT|calculation)|"
    r"electronic[- ]structure|geometry\s+optim|Gaussian\s+(?:09|16|20)|ORCA|VASP|"
    r"CP2K|Quantum\s+Espresso|CASTEP|LAMMPS|Amber|Gromacs)",
    re.IGNORECASE,
)
# This is intentionally narrower than _COMPUTATIONAL_SIGNAL_RE.  The latter is
# a recall-oriented packet selector and must not, by itself, change a paper's
# study-mode label.  These terms are methods or named workflows that normally
# represent an author-run chemistry calculation when paired with an action.
_AUTHOR_COMPUTATIONAL_METHOD_RE = re.compile(
    r"\b(?:density\s+functional\s+theor(?:y|y)|DFT|TD[- ]?DFT|ab\s+initio|"
    r"quantum[- ]chem(?:ical|istry)|electronic[- ]structure|Hartree[- ]Fock|"
    r"M[oø]ller[- ]Plesset|MP2|CCSD(?:\(T\))?|CASSCF|CASPT2|"
    r"molecular\s+dynamics|MD\s+simulations?|QM\s*/\s*MM|force[- ]field|"
    r"molecular\s+docking|\bdocking\b|in\s+silico\s+docking|"
    r"kinetic\s+model(?:s)?|electrochemical\s+simulation(?:s)?|process\s+simulation(?:s)?|"
    r"KISSA(?:-\d+)?|"
    r"Monte\s+Carlo(?:\s+(?:simulation|simulations|model))?|"
    r"free[- ]energy\s+(?:perturbation|surface|profile)|umbrella\s+sampling|"
    r"metadynamics|nudged\s+elastic\s+band|"
    r"transition[- ]state\s+(?:search|optimization|optimisation)|"
    r"potential[- ]energy\s+(?:surface|profile)|microkinetic|"
    r"kinetic\s+Monte\s+Carlo|reaction\s+(?:network|path|dynamics|diffusion)|"
    r"computational\s+fluid\s+dynamics|Navier[- ]Stokes|finite[- ](?:element|difference)|"
    r"phase[- ]field|lattice[- ]Boltzmann|Poisson[- ]Boltzmann|Gouy[- ]Chapman|COMSOL|"
    r"SCEPTTr|Rosetta|RoseTTAFold|AlphaFold|AutoDock|Vina|Aspen\s+Plus|Gaussian\s+(?:09|16|20)|"
    r"ORCA|VASP|CP2K|CASTEP|LAMMPS|GROMACS|AMBER)\b",
    re.IGNORECASE,
)
_COMPUTATION_ACTION_RE = re.compile(
    r"\b(?:calculat(?:e|ed|ion|ions)|comput(?:e|ed|ation|ational)|"
    r"simulat(?:e|ed|ion|ions)|model(?:ed|led|ing|ling)?|predict(?:ed|ion|ions)|"
    r"dock(?:ed|ing)?|"
    r"optim(?:i[sz](?:e|ed|ation|ations))|search(?:ed|ing)?|sampled|"
    r"investigat(?:e|ed|ing)|perform(?:ed|ing)|conduct(?:ed|ing)|"
    r"carried\s+out|used|applied|designed|developed|implemented|fit(?:ted|ting)?)\b",
    re.IGNORECASE,
)
_AUTHOR_ATTRIBUTION_RE = re.compile(
    r"\b(?:we|our|authors?|in\s+this\s+(?:work|study)|the\s+authors?)\b",
    re.IGNORECASE,
)
_BACKGROUND_COMPUTATION_RE = re.compile(
    r"\b(?:previous(?:ly)?|prior|earlier|reported|literature|according\s+to|"
    r"ref(?:erence)?s?\.?\s*\d|stud(?:y|ies)\s+by|has\s+been\s+reported)\b",
    re.IGNORECASE,
)
# These operations can contain words such as "calculated", "model" or
# "prediction", but they are routine processing of an experimental signal or
# a structural/database record.  They do not constitute a computational-
# chemistry workflow for this pipeline's pure-experiment gate.
_ROUTINE_ANALYSIS_RE = re.compile(
    r"\b(?:RMSD|r\.m\.s\.d|IUPred(?:2A)?|TANGO|EXAFS|XANES|"
    r"curve\s+fitt(?:ing|ed)?|peak\s+fitt(?:ing|ed)?|"
    r"Gaussian[- ]fitt(?:ing|ed)|polynomial\s+fitt(?:ing|ed)|"
    r"baseline\s+correction|Hammett\s+analysis|kinetic\s+(?:analysis|fit(?:ting)?)|"
    r"ImageJ|Fiji|GraphPad|Prism|Origin(?:Pro)?|PyMOL|Pymol|Olex2|SHELXT|SHELXL|"
    r"Cryo[- ]?SPARC|Topaz|CTF|particle\s+(?:picking|classification|curation)|"
    r"d[- ]band\s+center|spectral\s+analysis|spectroscop(?:y|ic)\s+fitt(?:ing|ed)|"
    r"image\s+analysis|image\s+processing|statistical\s+analysis|"
    r"simple\s+models?\s+of\s+reaction\s+kinetics|fit(?:ted|ting)?\s+reaction\s+rate\s+constants?|"
    r"pseudo[- ]?first[- ]order|apparent\s+rate\s+constant|"
    r"sequence\s+alignment|bioinformatics|density\s+map|electron\s+density|"
    r"structure\s+solution|crystallographic\s+refinement|FCS\s+analysis|"
    r"FRAP\s+analysis|effective[- ]medium\s+approximation|Landauer[- ]Bruggeman|"
    r"van[- ]der[- ]Waals\s+equation|PubChem|geometric(?:al)?\s+measurement|"
    r"(?:non[- ]local|quenched\s+solid|QSDFT)\s+density\s+functional\s+theory)\b",
    re.IGNORECASE,
)
_CHEMISTRY_MODEL_RE = re.compile(
    r"\b(?:we|authors?|in\s+this\s+(?:work|study))\b[^.!?\n]{0,100}"
    r"\b(?:proposed|developed|constructed|implemented|fit(?:ted)?|predicted|calculated|"
    r"simulated|model(?:led|ed)|used|applied)\b[^.!?\n]{0,120}"
    r"(?:\b(?:model|simulation|prediction|barrier|activation\s+energy|"
    r"adsorption\s+energy|binding\s+energy|free\s+energy|microkinetic|"
    r"reaction\s+network|gel[- ]point|folding\s+kinetics|potential[- ]energy)\b)",
    re.IGNORECASE,
)
_DIRECT_AUTHOR_COMPUTATION_RE = re.compile(
    r"(?:\b(?:we|authors?)\b[^.\n]{0,100}\b(?:calculat(?:e|ed|ion)|simulat(?:e|ed|ion)|"
    r"modell?(?:ed|ing)|optim(?:i[sz]e|i[sz]ed|i[sz]ation))\b|"
    r"\b(?:calculations?|simulations?|geometry\s+optimizations?|molecular\s+dynamics)\b"
    r"[^.\n]{0,100}\b(?:were|was|have\s+been|are)\s+(?:performed|carried\s+out|conducted|run)|"
    r"\bcomputational\s+(?:methods?|details?|stud(?:y|ies))\b)",
    re.IGNORECASE,
)
_ARTICLE_TYPE_RE = re.compile(
    r"^\s*(?:review|perspective|editorial|commentary|correction|erratum|corrigendum|retraction)\b",
    re.IGNORECASE,
)



def _split_evidence_sentences(text: str) -> list[str]:
    """Split a PDF-normalized excerpt without requiring a full NLP parser."""

    normalized = " ".join(str(text or "").split()).replace("–", "-").replace("—", "-")
    if not normalized:
        return []
    # Keep short method statements together; semicolons are common in SI
    # methods and are useful boundaries for attribution checks.
    return [part.strip() for part in re.split(r"(?<=[.!?;])\s+", normalized) if part.strip()]


def _is_background_only_computation(sentence: str) -> bool:
    """Reject a method mention that is explicitly attributed to prior work."""

    explicit_author_action = re.search(
        r"\b(?:we|our|authors?|the\s+authors?)\b[^.!?;\n]{0,120}"
        r"\b(?:calculat|comput|simulat|model|predict|optim|perform|conduct|"
        r"use[ds]?|appl(?:y|ied)|develop(?:ed)?|design(?:ed)?|implement(?:ed)?)\w*\b",
        sentence,
        re.IGNORECASE,
    )
    execution_action = re.search(
        r"\b(?:calcul(?:ated|ate)|computed?|simulat(?:ed|e)|model(?:ed|led|s)?|"
        r"predicted?|optim(?:ized|ised|ize|ise)|performed?|conducted?|ran|"
        r"generated?|executed?|carried\s+out|implemented?)\b",
        sentence,
        re.IGNORECASE,
    )
    if explicit_author_action and (
        execution_action or not _BACKGROUND_COMPUTATION_RE.search(sentence)
    ):
        return False
    return bool(_BACKGROUND_COMPUTATION_RE.search(sentence))


def _deterministic_computation_scan(
    blocks: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    """Extract high-precision author-computation and routine-analysis evidence.

    ``build_evidence_packet`` intentionally over-selects computation-like text
    for recall.  This second scan is a routing guard: only a named chemistry
    method paired with an author action, or an explicitly developed predictive
    chemistry model, can force ``experiment_led_hybrid``.  Routine signal
    processing is retained for audit and can suppress a model-only hybrid when
    no genuine chemistry calculation is present.
    """

    author_rows: list[dict[str, Any]] = []
    routine_rows: list[dict[str, Any]] = []
    signal_rows: list[dict[str, Any]] = []
    seen_author: set[str] = set()
    seen_routine: set[str] = set()
    seen_signal: set[str] = set()

    for block in blocks:
        if _is_reference_block(block):
            continue
        text = " ".join(str(block.get("text") or "").split())
        evidence_id = str(block.get("evidence_id") or "")
        if not text:
            continue
        if _COMPUTATIONAL_SIGNAL_RE.search(text):
            if evidence_id not in seen_signal:
                signal_rows.append(
                    {
                        "evidence_id": evidence_id,
                        "document_id": block.get("document_id"),
                        "document_role": block.get("document_role"),
                        "text": text[:1200],
                    }
                )
                seen_signal.add(evidence_id)
        if _ROUTINE_ANALYSIS_RE.search(text):
            if evidence_id not in seen_routine:
                routine_rows.append(
                    {
                        "evidence_id": evidence_id,
                        "document_id": block.get("document_id"),
                        "document_role": block.get("document_role"),
                        "text": text[:1200],
                    }
                )
                seen_routine.add(evidence_id)
            if evidence_id not in seen_signal:
                signal_rows.append(
                    {
                        "evidence_id": evidence_id,
                        "document_id": block.get("document_id"),
                        "document_role": block.get("document_role"),
                        "text": text[:1200],
                    }
                )
                seen_signal.add(evidence_id)

        for sentence in _split_evidence_sentences(text):
            method_match = _AUTHOR_COMPUTATIONAL_METHOD_RE.search(sentence)
            model_match = _CHEMISTRY_MODEL_RE.search(sentence)
            if not method_match and not model_match:
                continue
            if _is_background_only_computation(sentence):
                continue
            # Named methods still need an action.  This prevents a qualitative
            # phrase such as "the transition-state model" or a literature
            # citation from being treated as a new calculation.
            if method_match:
                action_match = _COMPUTATION_ACTION_RE.search(sentence)
                passive_method = re.search(
                    r"\b(?:calculations?|simulations?|computational\s+methods?|"
                    r"molecular\s+docking|docking\s+analysis|kinetic\s+models?|"
                    r"electrochemical\s+simulations?|process\s+simulations?)\b"
                    r"[^.?!;]{0,100}\b(?:were|was|have\s+been|are)\b"
                    r"[^.?!;]{0,50}\b(?:performed|carried\s+out|conducted|run|used|applied)\b",
                    sentence,
                    re.IGNORECASE,
                )
                computational_design = re.search(
                    r"\b(?:computationally\s+assisted|designed\s+using|"
                    r"scoring\s+function)\b",
                    sentence,
                    re.IGNORECASE,
                )
                if not (action_match or passive_method or computational_design):
                    continue
                if re.search(
                    r"(?:non[- ]local|quenched\s+solid|QSDFT)\s+density\s+functional\s+theory",
                    sentence,
                    re.IGNORECASE,
                ):
                    continue
                if re.search(r"\b(?:PyMOL|Pymol|APBS|PDB\s+ID)\b", sentence, re.IGNORECASE):
                    # APBS/PyMOL electrostatic coloring of a deposited structure
                    # is structural visualization, not an author-run molecular
                    # simulation for this gate.
                    continue
                # A routine fit can mention Gaussian/optimization software in
                # passing; do not let that displace the explicit routine label.
                if _ROUTINE_ANALYSIS_RE.search(sentence) and not re.search(
                    r"\b(?:DFT|TD[- ]?DFT|ab\s+initio|molecular\s+dynamics|QM\s*/\s*MM|"
                    r"ORCA|VASP|CP2K|CASTEP|LAMMPS|GROMACS|SCEPTTr|Rosetta|RoseTTAFold|"
                    r"AlphaFold|Navier[- ]Stokes|finite[- ](?:element|difference)|Poisson[- ]Boltzmann|"
                    r"Gouy[- ]Chapman|COMSOL)\b",
                    sentence,
                    re.IGNORECASE,
                ):
                    continue
                reason = "named_author_computational_method"
            else:
                reason = "author_developed_chemistry_model"
            if evidence_id in seen_author:
                continue
            author_rows.append(
                {
                    "evidence_id": evidence_id,
                    "document_id": block.get("document_id"),
                    "document_role": block.get("document_role"),
                    "reason": reason,
                    "text": text[:1200],
                }
            )
            seen_author.add(evidence_id)

    return {
        "author_computation": author_rows,
        "routine_analysis": routine_rows,
        "computation_signal": signal_rows,
    }


def _model_boolean(value: Any) -> bool | None:
    """Normalize the common JSON boolean variants returned by model gateways."""

    if isinstance(value, bool):
        return value
    if value is None:
        return None
    normalized = str(value).strip().casefold()
    if normalized in {"true", "yes", "y", "1"}:
        return True
    if normalized in {"false", "no", "n", "0"}:
        return False
    return None


def _deterministic_stage02_override(
    *,
    decision: str,
    article_role: str,
    experimental_ids: set[str],
    model_response: dict[str, Any],
    verification_response: dict[str, Any],
    scan: dict[str, list[dict[str, Any]]],
    verifier_enabled: bool,
) -> tuple[str, str | None, dict[str, Any]]:
    """Apply only auditable, high-precision study-mode corrections."""

    author_rows = scan.get("author_computation") or []
    routine_rows = scan.get("routine_analysis") or []
    signal_rows = scan.get("computation_signal") or []
    proposed_comp = _model_boolean(model_response.get("author_performed_computation"))
    verified_comp = _model_boolean(verification_response.get("author_performed_computation"))
    proposed_physical = _model_boolean(model_response.get("physical_experiment_is_central"))
    verified_physical = _model_boolean(verification_response.get("physical_experiment_is_central"))
    model_no_computation_consensus = proposed_comp is False and (
        verified_comp is False or not verifier_enabled
    )
    model_hybrid_consensus = proposed_comp is True and (
        verified_comp is True or not verifier_enabled
    )
    physical_experiment_consensus = proposed_physical is True and (
        verified_physical is True or not verifier_enabled
    )
    # A routine-only packet is safe to demote only when at least one explicit
    # routine marker exists and the full-text scan found no named chemistry
    # method/model.  This catches RMSD/IUPred/EXAFS/image-analysis false
    # positives without overriding a real DFT/MD/reaction-network workflow.
    routine_ids = {str(row.get("evidence_id")) for row in routine_rows if row.get("evidence_id")}
    signal_ids = {str(row.get("evidence_id")) for row in signal_rows if row.get("evidence_id")}
    routine_only = (
        bool(routine_rows)
        and not author_rows
        and (not signal_ids or len(routine_ids & signal_ids) / len(signal_ids) >= 0.8)
    )
    audit = {
        "author_computation_evidence": author_rows[:24],
        "routine_analysis_evidence": routine_rows[:24],
        "computation_signal_evidence": signal_rows[:24],
        "model_no_computation_consensus": model_no_computation_consensus,
        "model_hybrid_consensus": model_hybrid_consensus,
        "physical_experiment_consensus": physical_experiment_consensus,
        "routine_only_signal": routine_only,
        "routine_signal_coverage": (
            len(routine_ids & signal_ids) / len(signal_ids) if signal_ids else 1.0
        ),
        "override": None,
    }
    if article_role != "original_research":
        return decision, None, audit
    if author_rows:
        target_decision = (
            "experiment_led_hybrid" if experimental_ids else "non_experimental_article"
        )
        if decision != target_decision:
            audit["override"] = "author_computational_method"
            return (
                target_decision,
                "Deterministic full-text evidence shows an author-run computational-chemistry method: "
                + ", ".join(str(row.get("evidence_id")) for row in author_rows[:4]),
                audit,
            )
        return decision, None, audit
    if (
        physical_experiment_consensus
        and experimental_ids
        and (model_no_computation_consensus or (routine_only and model_hybrid_consensus))
        and decision in {"experiment_led_hybrid", "uncertain"}
    ):
        reason = (
            "Both study-mode reviews report no author-performed computation and the "
            "deterministic scan found no named chemistry calculation."
            if model_no_computation_consensus
            else "All deterministic computation-like hits are routine signal, image, "
            "spectral, structural, or statistical analysis; no chemistry workflow was found."
        )
        audit["override"] = (
            "model_consensus_no_computation"
            if model_no_computation_consensus
            else "routine_only_analysis"
        )
        return "experimental_only", reason, audit
    return decision, None, audit


def _evidence_derived_confidence(
    *,
    decision: str,
    article_role: str,
    experimental_ids: set[str],
    reconciliation: str,
    article_role_reconciliation: str,
    deterministic_audit: dict[str, Any],
    invalid_model_labels: list[dict[str, str]],
) -> tuple[float, str, list[str]]:
    """Derive review confidence from evidence/role agreement, not model self-rating."""

    reasons: list[str] = []
    if decision == "uncertain" or article_role == "uncertain":
        return 0.35, "low", ["decision_or_article_role_uncertain"]
    if invalid_model_labels:
        return 0.35, "low", ["invalid_model_labels"]
    if "disagreement" in reconciliation or "disagreement" in article_role_reconciliation:
        return 0.35, "low", ["classifier_verifier_disagreement"]
    deterministic_author = bool(deterministic_audit.get("author_computation_evidence"))
    override = str(deterministic_audit.get("override") or "")
    if decision == "experimental_only":
        if not experimental_ids:
            return 0.35, "low", ["missing_author_experimental_evidence"]
        if deterministic_author:
            return 0.35, "low", ["conflicting_author_computation_evidence"]
        if reconciliation.startswith("agreement") or override in {
            "model_consensus_no_computation",
            "routine_only_analysis",
        }:
            return 0.9, "high", ["author_experiment_and_no_computation_evidence_agree"]
        reasons.append("pure_experimental_supported_but_role_agreement_partial")
        return 0.65, "medium", reasons
    if decision == "experiment_led_hybrid":
        if deterministic_author or override == "author_computational_method":
            return 0.9, "high", ["author_computation_evidence_present"]
        return 0.65, "medium", ["hybrid_model_consensus_without_deterministic_method_lock"]
    if decision == "non_experimental_article":
        if article_role_reconciliation == "deterministic_non_original_lock":
            return 0.9, "high", ["deterministic_non_original_marker"]
        if deterministic_author and not experimental_ids:
            return 0.9, "high", ["author_computation_without_author_experiment"]
        return 0.65, "medium", ["non_experimental_model_consensus"]
    return 0.35, "low", ["unrecognized_decision_for_confidence"]


def run_experimental_stage02(
    *,
    papers: list[dict[str, Any]],
    documents: list[dict[str, Any]],
    config: dict[str, Any],
    model,
    workspace: Path,
    run_id: str,
    on_result=None,
) -> dict[str, Any]:
    assert_pipeline_contract(config, stage="Stage02")
    stage_root = workspace / "stage_02_experimental_screening"
    by_id = {row["document_id"]: row for row in documents if row.get("decision") == "pass"}
    eligible = [
        row
        for row in papers
        if row.get("decision") == "pass"
        and row.get("main_parse_ok") is True
        and (row.get("source_identity_check") or {}).get("status") != "mismatch"
    ]

    def classify(paper: dict[str, Any]):
        paper_id = str(paper["paper_id"])
        try:
            blocks = [
                {
                    **block,
                    "document_role": by_id[document_id].get("document_role"),
                }
                for document_id in paper.get("document_ids") or []
                if document_id in by_id
                for block in read_jsonl(by_id[document_id]["content_blocks_path"])
            ]
            title = str(paper.get("title") or "")
            front = "\n".join(str(block.get("text") or "") for block in blocks[:10])
            article_role = "original_research"
            if _ARTICLE_TYPE_RE.search(title) or re.search(
                r"\bthis\s+(?:review|perspective|commentary)\b", front, re.I
            ):
                article_role = "non_original"
            packet = build_evidence_packet(
                paper_metadata={
                    key: paper.get(key)
                    for key in ("title", "doi", "journal_name", "article_url")
                    if paper.get(key)
                },
                blocks=blocks,
                config=config,
            )
            valid_ids = set(packet.get("valid_evidence_ids") or [])
            experimental_ids = {
                str(row.get("evidence_id"))
                for row in packet.get("experimental_evidence") or []
                if row.get("evidence_id")
            }
            computational_ids = {
                str(row.get("evidence_id"))
                for row in packet.get("computational_evidence") or []
                if row.get("evidence_id")
            }
            strong_blocks = [
                block
                for block in blocks
                if not _is_reference_block(block)
                and _COMPUTATIONAL_SIGNAL_RE.search(str(block.get("text") or ""))
            ]
            direct_author_blocks = [
                block
                for block in strong_blocks
                if _DIRECT_AUTHOR_COMPUTATION_RE.search(str(block.get("text") or ""))
            ]
            deterministic_scan = _deterministic_computation_scan(blocks)
            mechanism_cue_rows = [
                block
                for block in blocks
                if block.get("mechanism_cue") is True and not _is_reference_block(block)
            ]
            mechanism_caption_rows = [
                block
                for block in mechanism_cue_rows
                if block.get("mechanism_evidence_role") == "mechanism_scheme_caption"
            ]
            model_response: dict[str, Any] = {}
            verification_response: dict[str, Any] = {}
            article_role_reconciliation = "not_run"
            reconciliation = "not_run"
            invalid_model_labels: list[dict[str, str]] = []
            verifier_enabled = bool(config.get("independent_evidence_verifier", True))
            deterministic_audit: dict[str, Any] = {
                "author_computation_evidence": deterministic_scan.get("author_computation") or [],
                "routine_analysis_evidence": deterministic_scan.get("routine_analysis") or [],
                "computation_signal_evidence": deterministic_scan.get("computation_signal") or [],
                "override": None,
            }
            audit: dict[str, Any] = {
                "model_called": False,
                "strong_signal_blocks": len(strong_blocks),
                "direct_author_signal_blocks": len(direct_author_blocks),
            }
            if article_role != "original_research":
                decision = "non_experimental_article"
                rationale = "Article title/front matter identifies a non-original publication."
                article_role_reconciliation = "deterministic_non_original_lock"
                reconciliation = "deterministic_non_original_lock"
            else:
                model_response, model_audit = model.call_json(
                    namespace="stage02_experiment_type",
                    record_id=paper_id,
                    prompt_version=STAGE02_MECHANISM_VERSION,
                    system_prompt=_SYSTEM_PROMPT,
                    user_content=json.dumps(
                        {
                            "paper": {
                                "title": title,
                                "doi": paper.get("doi"),
                                "journal": paper.get("journal_name"),
                            },
                            "evidence_packet": {
                                "experimental_evidence": packet.get("experimental_evidence") or [],
                                "computational_evidence": packet.get("computational_evidence")
                                or [],
                                "narrative_evidence": packet.get("narrative_evidence") or [],
                            },
                            "strong_signal_evidence": [
                                {
                                    "evidence_id": b.get("evidence_id"),
                                    "document_role": b.get("document_role"),
                                    "text": str(b.get("text") or "")[:1200],
                                    "direct_author_signal": b in direct_author_blocks,
                                }
                                for b in strong_blocks[:12]
                            ],
                        },
                        ensure_ascii=False,
                    ),
                    max_tokens=int(config.get("classification_max_tokens", 3072)),
                )
                raw_proposed_decision = str(model_response.get("decision") or "")
                proposed_decision = raw_proposed_decision or "uncertain"
                if proposed_decision not in EXPERIMENTAL_DECISIONS:
                    invalid_model_labels.append({"role": "classifier", "label": proposed_decision})
                    proposed_decision = "uncertain"
                verification_audit: dict[str, Any] = {}
                if verifier_enabled:
                    verification_response, verification_audit = model.call_json(
                        namespace="stage02_experiment_type_verifier",
                        record_id=paper_id,
                        prompt_version=f"{STAGE02_MECHANISM_VERSION}-verifier",
                        system_prompt=_VERIFIER_SYSTEM_PROMPT,
                        user_content=json.dumps(
                            {
                                "paper": {
                                    "title": title,
                                    "doi": paper.get("doi"),
                                    "journal": paper.get("journal_name"),
                                },
                                "evidence_packet": {
                                    "experimental_evidence": packet.get("experimental_evidence")
                                    or [],
                                    "computational_evidence": packet.get("computational_evidence")
                                    or [],
                                    "narrative_evidence": packet.get("narrative_evidence") or [],
                                },
                                "proposed_classification": {
                                    "decision": proposed_decision,
                                    "article_role": model_response.get("article_role"),
                                    "physical_experiment_is_central": model_response.get(
                                        "physical_experiment_is_central"
                                    ),
                                    "author_performed_computation": model_response.get(
                                        "author_performed_computation"
                                    ),
                                    "evidence_ids": [
                                        *(model_response.get("experimental_evidence_ids") or []),
                                        *(model_response.get("computational_evidence_ids") or []),
                                    ],
                                },
                            },
                            ensure_ascii=False,
                        ),
                        max_tokens=min(int(config.get("classification_max_tokens", 3072)), 2048),
                    )
                raw_verified_decision = str(verification_response.get("verified_decision") or "")
                verified_decision = raw_verified_decision or "uncertain"
                if verified_decision not in EXPERIMENTAL_DECISIONS:
                    invalid_model_labels.append({"role": "verifier", "label": verified_decision})
                    verified_decision = "uncertain"
                decision, reconciliation = _reconcile_experimental_decisions(
                    proposed_decision,
                    verified_decision,
                    verifier_enabled=verifier_enabled,
                )
                article_role, article_role_reconciliation = _reconcile_article_roles(
                    deterministic_role=article_role,
                    proposed_role=model_response.get("article_role"),
                    verified_role=verification_response.get("article_role"),
                    verifier_enabled=verifier_enabled,
                )
                # A study-mode label is not actionable when the article type is
                # unresolved.  In particular, a hybrid signal must not promote
                # a review or an article-type disagreement into the benchmark.
                if article_role == "non_original":
                    decision = "non_experimental_article"
                    reconciliation = "non_original_article_role"
                elif article_role == "uncertain":
                    decision = "uncertain"
                    reconciliation = "article_role_uncertain"
                if decision == "experimental_only" and not experimental_ids:
                    decision = "uncertain"
                    rationale = (
                        "The model proposed experimental_only, but no author experimental "
                        "evidence was recovered from the parsed package."
                    )
                else:
                    rationale = str(model_response.get("rationale") or "")[:500]
                decision, deterministic_reason, deterministic_audit = (
                    _deterministic_stage02_override(
                        decision=decision,
                        article_role=article_role,
                        experimental_ids=experimental_ids,
                        model_response=model_response,
                        verification_response=verification_response,
                        scan=deterministic_scan,
                        verifier_enabled=verifier_enabled,
                    )
                )
                if deterministic_reason:
                    rationale = deterministic_reason[:500]
                    reconciliation = f"{reconciliation}+deterministic_override"
                audit = {
                    **(model_audit if isinstance(model_audit, dict) else {}),
                    "model_called": True,
                    "strong_signal_blocks": len(strong_blocks),
                    "direct_author_signal_blocks": len(direct_author_blocks),
                    "deterministic_author_signal_blocks": len(
                        deterministic_scan.get("author_computation") or []
                    ),
                    "deterministic_routine_signal_blocks": len(
                        deterministic_scan.get("routine_analysis") or []
                    ),
                    "deterministic_override": deterministic_audit.get("override"),
                    "independent_verifier": verification_audit,
                    "article_role_reconciliation": article_role_reconciliation,
                    "invalid_model_labels": invalid_model_labels,
                }
                model_response = {
                    **model_response,
                    "proposed_decision": proposed_decision,
                    "verified_decision": verified_decision,
                    "reconciliation": reconciliation,
                    "verification": verification_response,
                }
            author_present = decision != "experimental_only" and (bool(deterministic_scan.get("author_computation")) or (
                model_response.get("author_performed_computation") is True
                and verification_response.get("author_performed_computation") is True
            ))
            passed = decision in {"experiment_led_hybrid", "non_experimental_article"} and article_role == "original_research" and author_present
            confidence_value, confidence_label, confidence_reasons = _evidence_derived_confidence(
                decision=decision,
                article_role=article_role,
                experimental_ids=experimental_ids,
                reconciliation=reconciliation,
                article_role_reconciliation=article_role_reconciliation,
                deterministic_audit=deterministic_audit,
                invalid_model_labels=invalid_model_labels,
            )
            screening_decision = {
                "experimental_only": "reject_no_author_computational_reference",
                "experiment_led_hybrid": "pass_author_computation" if passed else "reject_non_original_or_no_computation",
                "non_experimental_article": "pass_author_computation" if passed else "reject_non_original_or_no_computation",
                "uncertain": "reject_uncertain",
            }.get(decision, "technical_blocked")
            record = {
                **record_header(run_id=run_id, stage="stage02", paper_id=paper_id),
                "pipeline_mode": PIPELINE_MODE,
                "task_type": TASK_TYPE,
                "task_archetype": TASK_ARCHETYPE,
                "title": title,
                "doi": paper.get("doi"),
                "journal_name": paper.get("journal_name"),
                "journal_name_canonical": paper.get("journal_name_canonical"),
                "journal_tier": paper.get("journal_tier"),
                "publication_date_normalized": paper.get("publication_date_normalized"),
                "publication_year": paper.get("publication_year"),
                "article_role": article_role,
                "content_class": decision,
                "decision": decision,
                "screening_decision": screening_decision,
                "passed": passed,
                "processing_status": "completed",
                "author_performed_computation": author_present,
                "mechanism_route_cue": {
                    "status": "cues_present" if mechanism_cue_rows else "no_cues_detected",
                    "caption_only": bool(mechanism_cue_rows)
                    and len(mechanism_cue_rows) == len(mechanism_caption_rows),
                    "evidence_ids": [
                        str(row["evidence_id"])
                        for row in mechanism_cue_rows[:24]
                        if row.get("evidence_id")
                    ],
                    "scheme_labels": list(
                        dict.fromkeys(
                            str(row["scheme_label"])
                            for row in mechanism_caption_rows
                            if row.get("scheme_label")
                        )
                    ),
                    "advisory_only": True,
                },
                "downstream_route_hint": "author_computation_grounded_research",
                "experimental_evidence_ids": sorted(experimental_ids & valid_ids)[:24],
                "computational_evidence_ids": sorted(computational_ids & valid_ids)[:24],
                "deterministic_computational_evidence_ids": [
                    str(row.get("evidence_id"))
                    for row in (deterministic_scan.get("author_computation") or [])
                    if row.get("evidence_id")
                ][:24],
                "validated_evidence": [
                    *packet.get("experimental_evidence", [])[:16],
                    *packet.get("computational_evidence", [])[:16],
                ],
                "review": model_response,
                "independent_verification": verification_response,
                "rationale": rationale,
                "confidence": confidence_value,
                "confidence_label": confidence_label,
                "confidence_source": "deterministic_evidence_contract",
                "confidence_reasons": confidence_reasons,
                "model_audit": audit,
                "deterministic_stage02_audit": deterministic_audit,
                "stage02_contract_version": STAGE02_MECHANISM_VERSION,
            }
            if on_result:
                on_result(paper, record)
            return record, {"paper_id": paper_id, **packet}, []
        except Exception as exc:
            record = {
                **record_header(run_id=run_id, stage="stage02", paper_id=paper_id),
                "pipeline_mode": PIPELINE_MODE,
                "task_type": TASK_TYPE,
                "task_archetype": TASK_ARCHETYPE,
                "title": paper.get("title"),
                "decision": "technical_blocked",
                "content_class": "uncertain",
                "passed": False,
                "processing_status": "failed",
                "error": {"error_type": type(exc).__name__, "message": str(exc)},
            }
            return record, None, [{"paper_id": paper_id, "error": str(exc)}]

    reviewed = ordered_parallel_map(
        classify,
        eligible,
        max_workers=int(
            config.get("workers", (getattr(model, "config", {}) or {}).get("workers", 1))
        ),
    )
    records = [item[0] for item in reviewed]
    packets = [item[1] for item in reviewed if item[1] is not None]
    errors = [error for item in reviewed for error in item[2]]
    write_jsonl(stage_root / "decisions.jsonl", records)
    write_jsonl(stage_root / "evidence_packets.jsonl", packets)
    write_jsonl(stage_root / "processing_errors.jsonl", errors)
    summary = {
        **record_header(run_id=run_id, stage="stage02"),
        "pipeline_mode": PIPELINE_MODE,
        "task_type": TASK_TYPE,
        "task_archetype": TASK_ARCHETYPE,
        "implementation": STAGE02_MECHANISM_VERSION,
        "input_papers": len(papers),
        "eligible_papers": len(eligible),
        "papers": len(records),
        "decisions": decision_counts(records),
        "passed": sum(bool(row.get("passed")) for row in records),
        "processing_errors": len(errors),
        "independent_verifier_enabled": bool(config.get("independent_evidence_verifier", True)),
        "reconciliation_statuses": decision_counts(
            [
                {"decision": ((row.get("review") or {}).get("reconciliation") or "not_run")}
                for row in records
            ]
        ),
        "article_roles": decision_counts(
            [{"decision": row.get("article_role") or "uncertain"} for row in records]
        ),
        "article_role_reconciliation_statuses": decision_counts(
            [
                {
                    "decision": (
                        (row.get("model_audit") or {}).get("article_role_reconciliation")
                        or "not_run"
                    )
                }
                for row in records
            ]
        ),
        "invalid_model_label_records": sum(
            bool((row.get("model_audit") or {}).get("invalid_model_labels")) for row in records
        ),
        "invalid_model_labels": decision_counts(
            [
                {"decision": item.get("label") or ""}
                for row in records
                for item in (row.get("model_audit") or {}).get("invalid_model_labels") or []
            ]
        ),
        "deterministic_override_statuses": decision_counts(
            [
                {
                    "decision": (
                        (row.get("deterministic_stage02_audit") or {}).get("override")
                        or "not_applied"
                    )
                }
                for row in records
            ]
        ),
        "deterministic_author_computation_records": sum(
            bool((row.get("deterministic_stage02_audit") or {}).get("author_computation_evidence"))
            for row in records
        ),
        "deterministic_routine_only_records": sum(
            bool((row.get("deterministic_stage02_audit") or {}).get("routine_only_signal"))
            for row in records
        ),
        "pure_experimental_rate": (
            sum(row.get("content_class") == "experimental_only" for row in records) / len(records)
            if records
            else 0.0
        ),
    }
    write_json(stage_root / "stage_summary.json", summary)
    return {"records": records, "summary": summary}


_SYSTEM_PROMPT = """You classify study modes for a computational chemistry benchmark.
Return JSON only with decision, article_role, author_performed_computation, physical_experiment_is_central,
computational_evidence_ids, experimental_evidence_ids, confidence, and rationale. decision must be exactly one
of experimental_only, experiment_led_hybrid, non_experimental_article, uncertain; article_role must be
original_research or non_original. experimental_only requires BOTH (1) the paper's own physical wet-lab,
instrumental, synthesis, device, materials, or in-vivo/in-vitro experiments support its central scientific claim,
and (2) no author-performed computational-chemistry result contributes to that claim. A paper that only reanalyses
datasets, benchmarks machine-learning/statistical methods, presents an informatics workflow, or contains no
author-performed physical experiment is non_experimental_article even when the underlying datasets came from
experiments. A review, perspective, editorial, correction, or commentary is also non_experimental_article.
Use experiment_led_hybrid only when the authors performed both physical experiments and
substantive chemical computations that support the study. Without author-run physical experiments,
use non_experimental_article even when author_performed_computation=true. Examples such as electronic-structure calculations or molecular dynamics are illustrative,
not trigger words. Mentions of calculations only in prior-work discussion or references do not. Ordinary
statistics, peak fitting, image processing, bioinformatics measurement processing, RMSD/sequence comparisons,
IUPred/TANGO aggregation scores, EXAFS/XANES curve fitting, cryo-EM particle/map processing, crystallographic
structure solution/refinement, d-band-center extraction from XPS, PyMOL/ImageJ/Fiji/GraphPad/Origin/Olex2 use,
and simple continuum/effective-medium fits are not computational chemistry. Cite only supplied evidence IDs.
Never emit experiment_led_hybrid when author_performed_computation=false. With a central physical
experiment and no substantive computation, use experimental_only.
A named DFT/MD/QM/MM/force-field/microkinetic/reaction-network workflow or an
explicit SCEPTTr/Rosetta/AlphaFold computational design materially used by the authors supports
author_performed_computation=true, not a physical-experiment label. When evidence is insufficient, choose
uncertain rather than guessing. Classify the actual study mode, not the
presence of a software name or a familiar topic keyword. Separate author-performed computation from background
citations and routine data processing. Do not infer a computational workflow from an isolated descriptor; require
evidence that the authors used it to support a scientific claim.
Never output alternate labels such as experiment_only, computation_led, pure_experiment, or computational_only;
if the evidence does not fit one of the four exact decision values, output uncertain.
Use non_experimental_article for an original research paper whose authors did not perform a physical experiment,
including a purely computational, data-driven, or informatics study; article_role should still be
original_research in that case.
"""


_VERIFIER_SYSTEM_PROMPT = """You are an independent evidence verifier for a chemistry-paper study-mode decision.
Return JSON only with verified_decision, article_role, physical_experiment_is_central,
author_performed_computation, verified_evidence_ids, contradictory_evidence_ids, confidence, and rationale.
verified_decision must be exactly one of experimental_only, experiment_led_hybrid,
non_experimental_article, uncertain. Never use aliases such as experiment_only or computation_led; use uncertain
when the supplied evidence cannot support an exact label.
Use non_experimental_article when the paper is original research but the authors did not perform a physical
experiment, including a purely computational, data-driven, or informatics study. Do not use uncertain merely
because the proposed label was hybrid if the supplied evidence establishes that no author physical experiment
supports the claim. Purely computational original research can have author_performed_computation=true.
Reserve experiment_led_hybrid for papers with both physical experiments and substantive computation.
Check the supplied evidence rather than trusting the proposed classification. Confirm whether the work is an
original research article, whether the authors themselves performed a physical experiment, and whether any
author-performed computational-chemistry workflow materially supports the central claim. Routine statistics,
image processing, RMSD/sequence comparison, IUPred/TANGO, EXAFS/XANES fitting, cryo-EM/crystallographic data
processing, d-band-center extraction, instrument control, and citations to earlier calculations do not count as
computational chemistry. If both records say author_performed_computation=false and no named author-run chemistry
method or predictive chemistry model is evidenced, resolve a central physical study as experimental_only rather
than hybrid. Conversely, verify named DFT/MD/QM/MM/force-field/microkinetic/reaction-network workflows and
explicit computational design methods such as SCEPTTr when authors actually used them. A computational claim
supported only by a vague method mention is insufficient; cite the exact supplied
evidence or return uncertain. Do not invent a different study mode, and do not decide whether the paper is a good
benchmark beyond this evidence check. When interpretations conflict, return uncertain rather than silently choosing
the more permissive label.
"""


def _reconcile_experimental_decisions(
    proposed: str,
    verified: str,
    *,
    verifier_enabled: bool,
) -> tuple[str, str]:
    """Reconcile role outputs conservatively without topic-specific rules."""

    if not verifier_enabled:
        return proposed, "verifier_disabled"
    if proposed == verified:
        return proposed, "agreement"
    if "non_experimental_article" in {proposed, verified}:
        return "uncertain", "article_type_disagreement"
    if proposed == "uncertain" or verified == "uncertain":
        return "uncertain", "insufficient_or_conflicting_evidence"
    return "uncertain", "classifier_verifier_disagreement"


def _normalize_article_role(value: Any) -> str:
    role = str(value or "").strip().casefold()
    return role if role in ARTICLE_ROLE_SIGNALS else "uncertain"


def _reconcile_article_roles(
    *,
    deterministic_role: str,
    proposed_role: Any,
    verified_role: Any,
    verifier_enabled: bool,
) -> tuple[str, str]:
    """Resolve article type before study mode can forward a paper.

    The title/front-matter detector is a high-precision lock only for an
    explicit non-original marker.  Otherwise both model roles must agree;
    disagreement or an unresolved signal is not safe to pass downstream.
    """

    deterministic = _normalize_article_role(deterministic_role)
    proposed = _normalize_article_role(proposed_role)
    verified = _normalize_article_role(verified_role) if verifier_enabled else proposed
    if deterministic == "non_original":
        return "non_original", "deterministic_non_original_lock"
    if not verifier_enabled:
        return proposed, "classifier_only"
    if proposed == verified and proposed != "uncertain":
        return proposed, "classifier_verifier_agreement"
    if proposed == "uncertain" or verified == "uncertain":
        return "uncertain", "article_role_insufficient_evidence"
    return "uncertain", "article_role_disagreement"


def _is_reference_block(block: dict[str, Any]) -> bool:
    section = str(block.get("section_path") or "").casefold()
    if any(token in section for token in ("reference", "bibliograph", "supplementary information")):
        return True
    text = str(block.get("text") or "").strip()
    if re.match(r"^\s*\[?\d{1,3}\]?\s+[A-Z][^\n]{0,80}\b(?:doi|et al\.)", text, re.I):
        return True
    # Pypdf frequently places an SI figure caption and its reference list in
    # one block without a section path.  A numbered References heading is a
    # reliable boundary, whereas an ordinary prose use of "reference" is not.
    if re.search(r"\bReferences?\s*\d{1,3}\s*[.:]", text, re.I):
        return True
    year_entries = re.findall(r"\b\d{1,3}\.\s+[A-Z][^()]{0,300}\(\d{4}\)", text)
    return bool(
        len(year_entries) >= 2
        and re.match(r"^(?:[A-Z][^|]{0,80}\|\s*)?(?:Nature|Science|ACS|Wiley|RSC)", text, re.I)
    )
