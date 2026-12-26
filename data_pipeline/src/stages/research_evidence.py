"""Bounded, source-addressable text and image views for research screening."""
from __future__ import annotations

import json
import re
from pathlib import Path

from src.contracts import read_jsonl


def compact_blocks(blocks):
    return [{"evidence_id": f"E{i:04d}", "document_role": b.get("document_role"),
             "page": b.get("page"), "kind": b.get("block_type"), "text": b["text"]}
            for i, b in enumerate(blocks, 1)]


def source_aliases(blocks):
    return {f"E{i:04d}": b["evidence_id"] for i, b in enumerate(blocks, 1)}


def cited_evidence_ids(contract):
    """Include domain/author claims and identity reconciliation, not only results."""
    cited = set()
    def collect(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key.endswith("evidence_ids") and isinstance(item, list):
                    cited.update(item)
                else:
                    collect(item)
        elif isinstance(value, list):
            for item in value:
                collect(item)
    collect(contract)
    return cited


def review_evidence(blocks, contract, images):
    """Give the verifier every cited source and neighboring context, without long unrelated SI."""
    cited = cited_evidence_ids(contract) | {item["evidence_id"] for item in images}
    selected = {i for i, block in enumerate(blocks) if block["evidence_id"] in cited}
    for i in list(selected):
        for neighbor in (i - 1, i + 1):
            if (0 <= neighbor < len(blocks) and
                blocks[neighbor].get("document_id") == blocks[i].get("document_id")):
                selected.add(neighbor)
    return [block for i, block in enumerate(blocks) if i in selected]


def translate_source_ids(value, mapping):
    """Only translate source-reference fields, never chemical labels or prose."""
    if isinstance(value, list):
        return [translate_source_ids(v, mapping) for v in value]
    if isinstance(value, dict):
        return {k: [mapping.get(x, x) for x in v] if k.endswith("evidence_ids") and isinstance(v, list)
                else mapping.get(v, v) if k == "evidence_id" and isinstance(v, str)
                else translate_source_ids(v, mapping) for k, v in value.items()}
    return value


def evidence_blocks(documents, paper_id, *, budget=90000, queries=(), required_ids=()):
    pool = []
    for document in documents:
        if document.get("paper_id") != paper_id or document.get("decision") != "pass":
            continue
        pool.extend({**b, "document_role": document.get("document_role")}
                    for b in read_jsonl(document["content_blocks_path"]) if b.get("evidence_id") and b.get("text"))
    pool = list({b["evidence_id"]: b for b in pool}.values())
    terms = set(re.findall(r"[A-Za-z0-9-]{4,}", " ".join(str(q) for q in queries).lower()))
    required = set(required_ids)

    def priority(pair):
        i, b = pair
        text = b["text"]
        score = 0
        if b["evidence_id"] in required:
            score += 10000
        if b.get("document_role") in {"main_paper", "main_article"}:
            score += 10
        if i < 8:
            score += 20
        if re.search(r"DFT|comput|calculat|barrier|Gibbs|kcal|kJ|energy|energies|selectiv|mechanis", text, re.I):
            score += 30
        if b.get("block_type") in {"figure_caption", "heading", "title"}:
            score += 10
        score += min(30, 3 * len(terms & set(re.findall(r"[A-Za-z0-9-]{4,}", text.lower()))))
        if re.search(r"references|bibliography", " ".join(b.get("section_path") or []), re.I):
            score -= 70
        return -score, i

    chosen, used = [], 2
    for i, b in sorted(enumerate(pool), key=priority):
        # Bound what is serialized, including source identifiers and provenance.
        cost = len(json.dumps(compact_blocks([b])[0], ensure_ascii=False)) + 2
        if used + cost <= budget:
            chosen.append((i, b))
            used += cost
    return [b for _, b in sorted(chosen)]


def image_evidence(record, *, queries=(), required_ids=(), limit=8, max_bytes=12_000_000):
    if limit <= 0:
        return [], []
    packet = record.get("mechanism_asset_packet") or {}
    captions = {b["evidence_id"]: b for b in packet.get("mechanism_evidence_blocks") or [] if b.get("evidence_id")}
    assets = [*(packet.get("figure_asset_index") or []), *(packet.get("table_asset_index") or [])]
    terms = set(re.findall(r"[a-z0-9-]{4,}", " ".join(str(q) for q in queries).lower()))

    def score(a):
        b = captions.get(a.get("caption_evidence_id")) or {}
        caption = a.get("caption") or ""
        main = b.get("document_role") in {"main_paper", "main_article"}
        relevant = bool(re.search(r"scheme|structur|catalyst|ligand|DFT|energy|energies|mechanism|pathway|barrier", caption, re.I))
        return -(10000 * (a.get("caption_evidence_id") in required_ids)
                 + 20 * main + 10 * relevant + 4 * len(terms & set(caption.lower().split())))

    selected, blocks, total, seen = [], [], 0, set()
    for a in sorted(assets, key=score):
        eid = a.get("caption_evidence_id")
        path = Path(a.get("path") or "")
        if eid not in captions or eid in seen or not path.is_file() or not a.get("sha256"):
            continue
        size = path.stat().st_size
        if total + size > max_bytes:
            continue
        selected.append({"evidence_id": eid, "path": str(path), "sha256": a["sha256"]})
        blocks.append(captions[eid])
        seen.add(eid)
        total += size
        if len(selected) >= limit:
            break
    return blocks, selected


def evidence_view(documents, record, config, *, queries=(), required_ids=()):
    captions, images = image_evidence(record, queries=queries, required_ids=required_ids,
                                     limit=int(config.get("research_max_images", 8)))
    caption_cost = len(json.dumps(compact_blocks(captions), ensure_ascii=False)) + 2
    blocks = evidence_blocks(documents, record["paper_id"],
        budget=int(config.get("research_evidence_characters", 90000)) - caption_cost, queries=queries, required_ids=required_ids)
    index = {b["evidence_id"]: b for b in blocks}
    for b in captions:
        index.setdefault(b["evidence_id"], b)
    return list(index.values()), images
