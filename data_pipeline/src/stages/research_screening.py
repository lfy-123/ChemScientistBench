"""Stage03/05 paper screening. Task design belongs entirely to Stage06."""
from __future__ import annotations

import json
from src.contracts import (PIPELINE_MODE, TASK_ARCHETYPE, TASK_TYPE, assert_pipeline_contract,
    decision_counts, record_header, stage_run_status, write_json, write_jsonl)
from src.core.concurrency import ordered_parallel_map
from src.core.toolbox_scope import research_inventory
from src.stages.paper_screening import (VERSION, STAGE03_VERSION, EXTRACTION_PROMPT,
    REVIEW_PROMPT, screening_findings, screening_candidate)
from src.stages.research_evidence import (compact_blocks, source_aliases, translate_source_ids,
    evidence_blocks, evidence_view)


def _base(record, stage, run_id):
    return {**record_header(run_id=run_id, stage=stage, paper_id=record["paper_id"]),
            **{k: record[k] for k in ("title", "doi", "publication_year", "journal_name") if k in record},
            "pipeline_mode": PIPELINE_MODE, "task_type": TASK_TYPE, "task_archetype": TASK_ARCHETYPE}


def _call(model, stage, record, blocks, config, *, images=(), inventory=None, toolbox=None, feedback=None):
    aliases = source_aliases(blocks)
    reverse = {v: k for k, v in aliases.items()}
    payload = {"paper_id": record["paper_id"], "stage": stage,
               "evidence_blocks": compact_blocks(blocks)}
    if inventory is not None:
        payload.update(paper_inventory=translate_source_ids(inventory, reverse), execution_inventory=toolbox)
    if feedback:
        payload["validation_findings"] = feedback
    raw, audit = model.call_json(
        namespace=f"{stage}_paper_" + ("review" if inventory is not None else "screening"),
        record_id=record["paper_id"], prompt_version=VERSION,
        system_prompt=REVIEW_PROMPT if inventory is not None else EXTRACTION_PROMPT,
        user_content=json.dumps(payload, ensure_ascii=False),
        max_tokens=int(config.get("research_max_tokens", 8192)),
        **({"images": [{**im, "evidence_id": reverse[im["evidence_id"]]} for im in images]} if images else {}))
    audit["evidence_view"] = {"blocks": len(blocks), "images": len(images)}
    from src.stages.author_computation import bind_citations
    value = translate_source_ids(raw, aliases)
    index = {b["evidence_id"]: b for b in blocks}
    if isinstance(value, dict):
        value = bind_citations(value, index)
        if isinstance(value.get("computations"), list):
            value["computations"] = [bind_citations(r, index) if isinstance(r, dict) else r
                                     for r in value["computations"]]
    return value, audit


def _save(root, records, run_id, stage):
    summary = {**record_header(run_id=run_id, stage=stage), "pipeline_mode": PIPELINE_MODE,
               "task_type": TASK_TYPE, "task_archetype": TASK_ARCHETYPE,
               "implementation_version": VERSION, "papers": len(records),
               "passed": sum(r.get("passed") is True for r in records),
               "decisions": decision_counts(records), "run_status": stage_run_status(records),
               "processing_errors": sum(r.get("processing_status") == "failed" for r in records)}
    summary["failure_categories"] = {k: sum(r.get("failure_category") == k for r in records)
                                     for k in sorted({r["failure_category"] for r in records if r.get("failure_category")})}
    summary["independent_reviews"] = sum(bool(r.get("paper_screening_review")) for r in records)
    summary["scientific_rejections"] = sum(r.get("decision") == "scientific_rejection" for r in records)
    summary["technical_blocked"] = sum(r.get("decision") == "technical_blocked" for r in records)
    write_jsonl(root / "processing_errors.jsonl", [r for r in records if r.get("processing_status") == "failed"])
    write_jsonl(root / "decisions.jsonl", records)
    write_json(root / "stage_summary.json", summary)
    return {"records": records, "summary": summary}


def run_research_stage03(*, stage02_records, documents, config, model, workspace, run_id, on_result=None):
    for record in stage02_records:
        assert_pipeline_contract(record, stage="Stage03 input")

    def review(record, model=model, assignment=None, emit_result=True):
        result = _base(record, "stage03", run_id)
        if assignment is not None:
            result["model_assignment"] = assignment
        try:
            blocks = evidence_blocks(documents, record["paper_id"], budget=int(config.get("research_evidence_characters", 40000)))
            if not blocks:
                raise ValueError("source evidence unavailable")
            screening, audit = _call(model, "stage03", record, blocks, config)
            findings = screening_findings(screening, {b["evidence_id"]: b for b in blocks})
            # Keep historical decision enums for registry/Stage04 compatibility; no question is generated.
            decision = ("pass_computational_question_candidate" if not findings and screening["decision"] == "pass"
                        else "reject_no_author_computational_reference" if not findings and screening["decision"] == "reject"
                        else "needs_deep_parse")
            result.update(processing_status="completed", decision=decision,
                          passed=decision != "reject_no_author_computational_reference",
                          paper_screening=screening,
                          author_performed_computation=screening.get("author_performed_computation"),
                          evidence_ids=[b["evidence_id"] for b in blocks],
                          screening_findings=findings, model_audit=audit,
                          stage03_contract_version=STAGE03_VERSION)
        except Exception as exc:
            result.update(processing_status="failed", decision="technical_blocked", passed=False,
                          error={"type": type(exc).__name__, "message": str(exc)})
        if on_result and emit_result: on_result(record, result)
        return result

    pool = getattr(model, "paper_model_pool", None)

    def dispatch(record):
        if pool is None:
            return review(record)
        attempts, tried = [], set()
        for _ in range(pool.max_paper_attempts):
            with pool.paper(record["paper_id"], avoid_members=tried) as (clients, assignment):
                result = review(record, clients["stage03_screening"], assignment, emit_result=False)
                tried.add(assignment["member_id"])
                attempts.append({"model_assignment": assignment,
                    "processing_status": result["processing_status"], "decision": result["decision"],
                    "error": result.get("error")})
                result["model_attempts"] = attempts[:]
                pool.finished(assignment, result)
                if on_result:
                    on_result(record, result)
            if not pool.retryable_failure(result):
                break
        return result

    records = ordered_parallel_map(dispatch, [r for r in stage02_records if r.get("passed") is True
                                           and r.get("author_performed_computation") is True],
                                   max_workers=int(config.get("workers", 1)))
    return _save(workspace / "stage_03_proposed_mechanism_gate", records, run_id, "stage03")


def run_research_stage05(*, stage04_records, documents, config, boundary_model, feasibility_model,
                         workspace, run_id,
                         on_boundary_result=None, on_feasibility_result=None, on_result=None,
                         proposed_contracts=None):
    if proposed_contracts:
        raise ValueError("Stage05 accepts original paper evidence only; task proposals belong to Stage06")
    toolbox = research_inventory()
    for record in stage04_records:
        assert_pipeline_contract(record, stage="Stage05 input")

    def assess(record, boundary_model=boundary_model, feasibility_model=feasibility_model,
               assignment=None, emit_result=True):
        output = _base(record, "stage05", run_id)
        output["toolbox_catalog_hash"] = toolbox["inventory_hash"]
        if assignment is not None: output["model_assignment"] = assignment
        try:
            # Deliberately ignore upstream research questions, task contracts and proposed rescues.
            blocks, images = evidence_view(documents, record, config)
            if not blocks: raise ValueError("source evidence unavailable")
            index = {b["evidence_id"]: b for b in blocks}
            screening, extraction_audit = _call(boundary_model, "stage05", record, blocks, config, images=images)
            findings = screening_findings(screening, index)
            attempts = [{"model_audit": extraction_audit, "findings": findings[:]}]
            if findings:
                screening, extraction_audit = _call(boundary_model, "stage05", record, blocks, config,
                    images=images, feedback=findings)
                findings = screening_findings(screening, index)
                attempts.append({"model_audit": extraction_audit, "findings": findings[:]})
            review, review_audit = {}, {}
            decision = screening["decision"]
            if not findings and decision == "pass":
                review, review_audit = _call(feasibility_model, "stage05", record, blocks, config,
                    images=images, inventory=screening, toolbox=toolbox)
                findings = screening_findings(review, index, inventory=screening, toolbox=toolbox)
                decision = review["decision"]
            passed = decision == "pass" and not findings
            disposition = "pass_to_stage06" if passed else "scientific_rejection" if decision == "reject" and not findings else "defer_missing_evidence"
            candidate = screening_candidate(record) if passed else None
            output.update(processing_status="completed", decision=disposition, passed=passed,
                          paper_screening=screening, paper_screening_review=review,
                          screening_findings=findings, candidate=candidate, candidates=[candidate] if candidate else [],
                          model_audit={"screening": extraction_audit, "review": review_audit},
                          extraction_attempts=attempts,
                          failure_category=None if passed else "scientific_rejection" if disposition == "scientific_rejection"
                              else "screening_validation" if findings else "scientific_evidence_gap",
                          stage05_contract_version=VERSION)
            if on_boundary_result:
                on_boundary_result(record, {**output, "decision": "paper_screening_completed"})
            if on_feasibility_result and review:
                on_feasibility_result(record, {**output, "decision": "paper_screening_review_completed"})
        except Exception as exc:
            output.update(processing_status="failed", decision="technical_blocked", passed=False,
                          error={"type": type(exc).__name__, "message": str(exc)})
        if on_result and emit_result: on_result(record, output)
        return output

    pool = getattr(boundary_model, "paper_model_pool", None)
    if pool is not getattr(feasibility_model, "paper_model_pool", None):
        raise ValueError("Stage05 roles must share the same paper model pool")

    def dispatch(record):
        if pool is None:
            return assess(record)
        attempts, tried = [], set()
        for _ in range(pool.max_paper_attempts):
            with pool.paper(record["paper_id"], avoid_members=tried) as (clients, assignment):
                # Restart the whole review on another model after a technical
                # failure. Never mix one model's extraction with another's review.
                result = assess(record, clients["stage05_boundary_reviewer"],
                                clients["stage05_feasibility_judge"], assignment, emit_result=False)
                tried.add(assignment["member_id"])
                attempts.append({"model_assignment": assignment,
                    "processing_status": result["processing_status"], "decision": result["decision"],
                    "error": result.get("error")})
                result["model_attempts"] = attempts[:]
                pool.finished(assignment, result)
                # Persist each failed attempt too, so an interruption can resume
                # on the alternative channel without losing failure provenance.
                if on_result:
                    on_result(record, result)
            if not pool.retryable_failure(result):
                break
        return result

    records = ordered_parallel_map(dispatch, [r for r in stage04_records if r.get("passed") is True],
                                   max_workers=int(config.get("workers", 1)))
    root = workspace / "stage_05_mechanism_feasibility"
    result = _save(root, records, run_id, "stage05")
    candidates = [r["candidate"] for r in records if r.get("candidate") and r.get("passed")]
    write_jsonl(root / "candidates.jsonl", candidates)
    result["candidates"] = candidates
    return result
