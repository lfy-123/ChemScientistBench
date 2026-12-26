"""Shared, source-bound scientific contract. Also installed in Agent workspaces.

This module uses only the standard library so Builder, Judge and orchestration
apply the same checks. Scientific entailment still needs an independent review.
"""
from __future__ import annotations

import re
import math
import unicodedata
import copy
import html
from typing import Any

VERSION = "author-computation-research/v7-numeric-toolbox-20261027"
SOURCE_ONLY_VERSION = "paper-source-handoff/v1-20261103"
AUDIT_DIMENSIONS = (
    "question_quality", "source_and_identity", "public_information_boundary",
    "research_autonomy", "executability", "evaluation_alignment", "release_integrity",
)
STAGE03_BINDING_FIELDS = (
    "paper_id", "task_archetype", "scientific_question", "research_screening",
    "evidence_ids", "stage03_contract_version",
)


def meaningful(value: Any) -> bool:
    return isinstance(value, str) and value.strip().casefold() not in {
        "", "unknown", "not reported", "unspecified", "todo", "tbd", "n/a", "none",
    }


def normalized(value: Any) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).replace("\u00ad", "")
    text = re.sub(r"(?<=\w)-\s+(?=\w)", "", text)
    return " ".join(text.split())



def source_numbers(text: str) -> set[float]:
    """Read numbers from a temporary OCR view, without changing source quotations.

    MinerU splits digits within LaTeX decimals. A spaced decimal point is the
    anchor for joining single digits; bare integer sequences, table separators,
    tabs and line breaks are never joined. Ambiguous accents stay unresolved.
    This is a lexical check, not proof of a number's attribution or meaning.
    """
    text = re.sub(r"10([⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+)",
                  lambda m: "10^{" + unicodedata.normalize("NFKC", m[1]) + "}", text)
    text = html.unescape(unicodedata.normalize("NFKC", text)).replace("−", "-").replace("–", "-")
    # LaTeX spacing commands can separate a unary sign from its decimal.
    text = re.sub(r"\\(?:[ ,;:!]|quad\b|qquad\b)", " ", text)
    text = re.sub(r"\{\s*([+-])\s*\}", r"\1", text)
    # A single-space digit run surrounding an explicitly spaced decimal point
    # is OCR math, unlike an ordinary decimal followed by a separate column.
    text = re.sub(
        r"(?<![\w.\d])(?:\d(?: \d)+|\d+) \. "
        r"(?:\d(?: (?!\d *\.)\d)+|\d+)(?![\d.])",
        lambda m: m[0].replace(" ", ""), text,
    )
    text = re.sub(r"(?<=\d) *\. *(?=\d)", ".", text)
    # A range separator must not turn the upper bound into a negative energy.
    text = re.sub(r"(?<=\d) *[-–—] *(?=\d)", " to ", text)
    text = re.sub(r"([+-]) +(?=\d)", r"\1", text)
    # Only explicit powers count; never infer an exponent from adjacent tokens.
    text = re.sub(r"([+-]?\d+(?:\.\d+)?) *(?:\\times|×) *1 ?0 *\^ *"
                  r"(?:\{ *([+-]? *(?:\d(?: \d)+|\d+)) *\}|([+-]?\d+))",
                  lambda m: m[1] + "e" + (m[2] or m[3]).replace(" ", ""), text)
    # Do not merge separate integer tokens or reinterpret ranges as signed energies.
    return {float(x) for x in re.findall(
        r"(?<![\d.+-])[+-]\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|(?<![\w.+-])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", text)}


def bind_citations(item: dict, index: dict[str, dict]) -> dict:
    """Freeze exact source rows; independent review must still check entailment."""
    item = copy.deepcopy(item)
    ids = item.get("evidence_ids")
    if isinstance(ids, list) and ids and all(isinstance(i, str) and i in index for i in ids):
        item["evidence_ids"] = list(dict.fromkeys(ids))
        item["source_quotes"] = [{"evidence_id": i, "quote": index[i]["text"]} for i in item["evidence_ids"]]
    return item


def bind_reference_sources(contract: dict, index: dict[str, dict]) -> dict:
    contract = copy.deepcopy(contract)
    for key in ("domain", "author_computation"):
        if isinstance(contract.get(key), dict):
            contract[key] = bind_citations(contract[key], index)
    for key in ("computational_references", "public_inputs"):
        if isinstance(contract.get(key), list):
            contract[key] = [bind_citations(r, index) if isinstance(r, dict) else r for r in contract[key]]
    for item in contract.get("public_inputs") or []:
        if isinstance(item, dict) and isinstance(item.get("identity_resolution"), dict):
            item["identity_resolution"] = bind_citations(item["identity_resolution"], index)
    return contract


def citation_findings(item: dict, index: dict[str, dict], label: str) -> list[str]:
    findings = []
    ids = item.get("evidence_ids")
    quotes = item.get("source_quotes")
    if not isinstance(ids, list) or not ids or any(i not in index for i in ids):
        return [f"{label}:source_ids_missing_or_unknown"]
    if not isinstance(quotes, list) or not quotes:
        return [f"{label}:source_quotes_missing"]
    covered = set()
    for quote in quotes:
        if not isinstance(quote, dict):
            findings.append(f"{label}:source_quote_invalid")
            continue
        eid, text = quote.get("evidence_id"), normalized(quote.get("quote"))
        if eid not in ids or not text or text not in normalized(index.get(eid, {}).get("text")):
            findings.append(f"{label}:source_quote_not_grounded")
        else:
            covered.add(eid)
    if not set(ids) <= covered:
        findings.append(f"{label}:source_quote_coverage_missing")
    return findings


def domain_findings(domain: Any, index: dict[str, dict]) -> list[str]:
    """Verify the described scientific subject, without a chemistry subfield gate."""
    if not isinstance(domain, dict):
        return ["domain_missing"]
    findings = [] if meaningful(domain.get("description")) else ["domain_description_missing"]
    return findings + citation_findings(domain, index, "domain")


def reference_findings(contract: Any, index: dict[str, dict], *, complete: bool) -> list[str]:
    if not isinstance(contract, dict):
        return ["research_contract_missing"]
    findings = domain_findings(contract.get("domain"), index)
    for key in ("scientific_question", "computation_relevance"):
        if not meaningful(contract.get(key)):
            findings.append(f"{key}_missing")
    author = contract.get("author_computation") or {}
    for key in ("performed_by_authors", "results_reported", "non_routine"):
        if author.get(key) is not True:
            findings.append(f"author_computation_unconfirmed:{key}")
    findings += citation_findings(author, index, "author_computation")
    references = contract.get("computational_references")
    if not isinstance(references, list) or not references:
        return findings + ["author_computational_results_missing"]
    seen = set()
    for row in references:
        if not isinstance(row, dict):
            findings.append("computational_reference_invalid")
            continue
        rid = row.get("reference_id")
        if not meaningful(rid) or rid in seen:
            findings.append("computational_reference_id_invalid")
        seen.add(rid)
        for key in ("result", "observable", "method", "model_system", "comparison_scope"):
            if not meaningful(row.get(key)):
                findings.append(f"reference:{rid}:{key}_missing")
        if row.get("epistemic_status") != "author_computed":
            findings.append(f"reference:{rid}:not_author_computed")
        if row.get("value") is not None and not meaningful(row.get("unit")):
            findings.append(f"reference:{rid}:numeric_unit_missing")
        if row.get("value") is not None:
            value = row["value"]
            quote_text = "\n".join(str(q.get("quote") or "") for q in row.get("source_quotes", []) if isinstance(q, dict)).replace("−", "-")
            # OCR may attach a signed value directly to a word ("of−47.3").
            # Preserve that sign, and never retry a failed signed match as positive.
            numbers = source_numbers(quote_text)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value not in numbers:
                findings.append(f"reference:{rid}:numeric_value_not_in_source_quote")
        # An explicit absence of published uncertainty is a comparison limitation,
        # not a demand that the source contain error bars. Empty fields still fail.
        uncertainty = row.get("uncertainty")
        uncertainty_stated = meaningful(uncertainty) or (
            isinstance(uncertainty, str) and normalized(uncertainty).strip(".").casefold()
            in {"not reported", "unreported", "not assessed", "not provided", "unknown"})
        if complete and (not meaningful(row.get("conditions")) or not uncertainty_stated):
            findings.append(f"reference:{rid}:comparison_boundary_missing")
        findings += citation_findings(row, index, f"reference:{rid}")
    if complete:
        inputs = contract.get("public_inputs")
        if not isinstance(inputs, list) or not inputs:
            findings.append("necessary_public_inputs_missing")
        else:
            input_ids = set()
            for item in inputs:
                if not isinstance(item, dict):
                    findings.append("public_input_invalid")
                    continue
                iid = item.get("input_id")
                if not meaningful(iid) or iid in input_ids:
                    findings.append("public_input_id_invalid")
                input_ids.add(iid)
                if item.get("kind") not in {"identity", "condition", "observation"} or not meaningful(item.get("content")):
                    findings.append(f"public_input:{iid}:invalid")
                # This contract exposes content only. A private paper drawing is not
                # a supplied public structure; require an actual self-contained identity.
                if re.search(r"\b(?:supplied|provided) (?:model|drawing|structure|figure)s?\b",
                             str(item.get("content") or ""), re.I):
                    findings.append(f"public_input:{iid}:unprovided_public_structure")
                # Obvious mechanistic probe results are private evidence, even when a
                # model incorrectly approves them as ordinary experimental observations.
                if item.get("kind") == "observation" and re.search(
                    r"\b(?:radical[- ]trapping|kinetic isotope effect|Stern[-– ]Volmer|radical clock|"
                    r"rate[- ]determining|turnover[- ]limiting)\b|"
                    r"\b(?:support(?:s|ed|ing)?|confirm(?:s|ed|ing)?|suggest(?:s|ed|ing)?)\b"
                    r"[^.!?\n]{0,100}\b(?:radicals?|mechanism|pathway|hydrogen[- ]atom transfer)\b",
                    str(item.get("content") or ""), re.I,
                ):
                    findings.append(f"public_input:{iid}:mechanistic_evidence_discloses_answer")
                findings += citation_findings(item, index, f"public_input:{iid}")
                resolution = item.get("identity_resolution")
                if resolution is not None:
                    if not isinstance(resolution, dict) or any(not meaningful(resolution.get(k)) for k in ("discrepancy", "derivation")):
                        findings.append(f"public_input:{iid}:identity_resolution_incomplete")
                    else:
                        findings += citation_findings(resolution, index, f"identity_resolution:{iid}")
                        if not set(resolution.get("evidence_ids") or []) <= set(item.get("evidence_ids") or []):
                            findings.append(f"public_input:{iid}:identity_resolution_sources_not_bound")
            if not any(i.get("kind") == "identity" for i in inputs if isinstance(i, dict)):
                findings.append("chemical_identity_missing")
        if contract.get("missing_critical_inputs") != []:
            findings.append("critical_input_gaps_unresolved")
    return sorted(set(findings))
