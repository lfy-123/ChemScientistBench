from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any, Iterable

LAYOUT_EXTRACTOR_VERSION = "pymupdf-blocks-v4-private-pdf-access"

_MECHANISM_LAYOUT_RE = re.compile(
    r"\b(?:proposed|plausible|possible|putative|tentative|likely)\b.*"
    r"\b(?:mechanism|reaction pathway|catalytic cycle)\b",
    re.IGNORECASE | re.DOTALL,
)
_SCHEME_LABEL_RE = re.compile(r"\b(?:scheme|fig(?:ure)?\.?)\s*[s]?\d+[a-z]?\b", re.IGNORECASE)


def extract_layout_blocks(pdf_path: str | Path) -> list[dict[str, Any]]:
    """Extract ordered PDF text blocks without interpreting their scientific meaning."""

    import pymupdf

    rows: list[dict[str, Any]] = []
    with pymupdf.open(Path(pdf_path)) as document:
        for page_index, page in enumerate(document):
            blocks = page.get_text("blocks", sort=True)
            for block_index, block in enumerate(blocks):
                text = str(block[4]).strip()
                block_type = int(block[6]) if len(block) > 6 else 0
                if not text or block_type != 0:
                    continue
                rows.append(
                    {
                        "page": page_index + 1,
                        "block_index": block_index,
                        "bbox": [round(float(value), 3) for value in block[:4]],
                        "text": text,
                        "mechanism_cue": bool(_MECHANISM_LAYOUT_RE.search(text)),
                        "scheme_labels": list(dict.fromkeys(_SCHEME_LABEL_RE.findall(text))),
                    }
                )
    return rows


def write_layout_blocks(pdf_path: str | Path, output_path: str | Path) -> int:
    rows = extract_layout_blocks(pdf_path)
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(rows)


def install_document_query_tool(tools_directory: str | Path) -> Path:
    destination = Path(tools_directory) / "document_query.py"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(Path(__file__), destination)
    return destination


def materialize_layout_evidence(
    pdf_path: Path, document_root: Path, document_id: str, document_role: str | None
) -> list[dict[str, Any]]:
    """Index derived text and retain mechanism pages, without interpreting arrows.

    Rasterized figures often have no extractable text. A caption identifies a
    page to preserve, not a chemical pathway that can be inferred from it.
    """
    import pymupdf

    blocks = [json.loads(line) for line in (document_root / "layout_blocks.jsonl").read_text().splitlines() if line.strip()]
    pages = sorted({row["page"] for row in blocks if row.get("mechanism_cue")})
    assets = {}
    with pymupdf.open(pdf_path) as document:
        for number in pages:
            target = document_root / f"mechanism-page-{number}.png"
            document[number - 1].get_pixmap(matrix=pymupdf.Matrix(2, 2)).save(target)
            assets[number] = {
                "path": f"documents/{document_id}/{target.name}",
                "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            }
    return [
        {
            "evidence_id": f"layout-{document_id}-p{row['page']}-b{row['block_index']}",
            "document_id": document_id,
            "document_role": document_role,
            "page": row["page"],
            "source_ref": f"pdf_layout:p{row['page']}:b{row['block_index']}",
            "source_kind": "pdf_layout_text",
            "section_path": [],
            "text": row["text"],
            **({"source_asset": assets[row["page"]], "figure_interpretation": "not_transcribed"}
               if row.get("mechanism_cue") and row["page"] in assets else {}),
        }
        for row in blocks
    ]


def export_public_evidence(root: Path, target_path: Path) -> None:
    """Bind selected IDs to exact frozen excerpts and copy referenced figure pages."""
    target = json.loads(target_path.read_text(encoding="utf-8"))
    rows = json.loads((root / "evidence_index.json").read_text(encoding="utf-8"))
    index = {row["evidence_id"]: row for row in rows}
    bindings = []
    for evidence_id in dict.fromkeys(target["evidence_ids"]):
        row = index[evidence_id]  # Unknown IDs fail before publishing the target.
        binding = {key: row.get(key) for key in ("evidence_id", "document_id", "document_role", "page", "source_ref")}
        binding["excerpt"] = row.get("text") or ""
        if row.get("source_asset"):
            asset = row["source_asset"]
            source = (root / asset["path"]).resolve()
            source.relative_to(root.resolve())
            destination = target_path.parent / "source_figures" / f"{row['document_id']}-{source.name}"
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            binding["asset_path"] = f"data/inputs/source_figures/{destination.name}"
            binding["asset_sha256"] = asset["sha256"]
        bindings.append(binding)
    target["source_evidence"] = bindings
    target_path.write_text(json.dumps(target, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def private_pdf_page_evidence(pdf_path: Path, document_id: str, document_role: str | None) -> list[dict[str, Any]]:
    """Bind every original page, including image-only pages, without rasterizing it."""
    import pymupdf

    digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
    with pymupdf.open(pdf_path) as document:
        return [{"evidence_id": f"pdf-page-{document_id}-p{number}", "document_id": document_id,
                 "document_role": document_role, "page": number, "source_ref": f"original_pdf:p{number}",
                 "source_kind": "private_pdf_page", "section_path": [],
                 "text": f"Original PDF page {number} of {document_id}. Private source SHA256 {digest}. Render and view this page; this marker does not transcribe its scientific content.",
                 "source_pdf": {"path": f"documents/{document_id}/source.pdf", "sha256": digest}}
                for number in range(1, len(document) + 1)]


def render_source_page(root: Path, document_id: str, page: int, output: Path) -> dict[str, Any]:
    """Render one private frozen PDF page without modifying the source snapshot."""
    import pymupdf

    root = root.resolve()
    source = (root / "documents" / document_id / "source.pdf").resolve()
    source.relative_to(root / "documents")
    if source.parent.name != document_id or not source.is_file():
        raise FileNotFoundError(f"Private source PDF unavailable: {document_id}")
    output = output.resolve()
    if output == root or root in output.parents:
        raise ValueError("Render into scratch/, not the immutable source inputs")
    with pymupdf.open(source) as document:
        if page < 1 or page > len(document):
            raise ValueError(f"PDF page must be in 1..{len(document)}")
        output.parent.mkdir(parents=True, exist_ok=True)
        document[page - 1].get_pixmap(matrix=pymupdf.Matrix(2, 2)).save(output)
    return {"document_id": document_id, "page": page, "image_path": str(output),
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "image_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "visibility": "private_source_only"}


def query_layout(
    inputs_root: str | Path,
    *,
    document_id: str | None = None,
    pages: Iterable[int] = (),
    contains: str | None = None,
    context: int = 0,
    limit: int | None = None,
    max_characters: int | None = None,
) -> list[dict[str, Any]]:
    root = Path(inputs_root)
    page_set = set(pages)
    paths = (
        [root / "documents" / document_id / "layout_blocks.jsonl"]
        if document_id
        else sorted((root / "documents").glob("*/layout_blocks.jsonl"))
    )
    rows: list[dict[str, Any]] = []
    character_count = 0
    for path in paths:
        if not path.is_file():
            continue
        document_rows = [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        selected: set[int] = set()
        for index, row in enumerate(document_rows):
            page_match = not page_set or int(row.get("page") or 0) in page_set
            text_match = (
                not contains or contains.casefold() in str(row.get("text") or "").casefold()
            )
            if page_match and text_match:
                selected.update(
                    range(max(0, index - context), min(len(document_rows), index + context + 1))
                )
        for index in sorted(selected):
            row = {"document_id": path.parent.name, **document_rows[index]}
            text = str(row.get("text") or "")
            if max_characters is not None and max_characters > 0:
                remaining = max_characters - character_count
                if remaining <= 0:
                    return rows
                if len(text) > remaining:
                    row["text"] = text[: max(0, remaining - 20)].rstrip() + " …[truncated]"
            rows.append(row)
            character_count += len(str(row.get("text") or ""))
            if limit is not None and limit > 0 and len(rows) >= limit:
                return rows
    return rows


def _main() -> int:
    parser = argparse.ArgumentParser(
        description="Read page-layout evidence without applying scientific interpretation."
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--list", action="store_true", help="List documents and layout availability"
    )
    parser.add_argument("--document", help="Restrict a query to one document ID")
    parser.add_argument("--page", type=int, action="append", default=[])
    parser.add_argument("--render-page", type=int, help="Render a private original PDF page; requires --document and --output")
    parser.add_argument("--output", type=Path, help="Image destination outside the immutable inputs, e.g. scratch/page.png")
    parser.add_argument("--contains", help="Case-insensitive text search")
    parser.add_argument("--evidence-id", action="append", default=[], help="Read exact frozen evidence rows by ID")
    parser.add_argument("--export-target", type=Path, help="Populate a public validation_target.json with exact source_evidence and referenced figures")
    parser.add_argument("--context", type=int, default=0, help="Adjacent blocks to include")
    parser.add_argument("--limit", type=int, help="Maximum evidence blocks to print")
    parser.add_argument(
        "--max-characters", type=int, help="Maximum combined evidence text characters to print"
    )
    args = parser.parse_args()
    if args.render_page is not None:
        if not args.document or not args.output:
            parser.error("--render-page requires --document and --output")
        print(json.dumps(render_source_page(args.root, args.document, args.render_page, args.output)))
        return 0
    if args.context < 0:
        parser.error("--context must be non-negative")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.max_characters is not None and args.max_characters < 1:
        parser.error("--max-characters must be positive")
    if args.export_target:
        export_public_evidence(args.root, args.export_target)
        print(json.dumps({"exported_target": str(args.export_target)}))
        return 0
    if args.evidence_id:
        ids = set(args.evidence_id)
        rows = json.loads((args.root / "evidence_index.json").read_text(encoding="utf-8"))
        for row in rows:
            if row.get("evidence_id") in ids:
                print(json.dumps(row, ensure_ascii=False))
                ids.remove(row["evidence_id"])
        if ids:
            parser.error(f"Unknown evidence IDs: {sorted(ids)}")
        return 0
    if args.list:
        for directory in sorted((args.root / "documents").iterdir()):
            if directory.is_dir():
                print(
                    json.dumps(
                        {
                            "document_id": directory.name,
                            "layout_blocks": (directory / "layout_blocks.jsonl").is_file(),
                            "source_pdf": (directory / "source.pdf").is_file(),
                            "source_originals": [str(path.relative_to(args.root))
                                                 for path in sorted(directory.glob("source.*")) if path.is_file()],
                        }
                    )
                )
        return 0
    for row in query_layout(
        args.root,
        document_id=args.document,
        pages=args.page,
        contains=args.contains,
        context=args.context,
        limit=args.limit,
        max_characters=args.max_characters,
    ):
        print(json.dumps(row, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())


__all__ = [
    "LAYOUT_EXTRACTOR_VERSION",
    "extract_layout_blocks",
    "install_document_query_tool",
    "query_layout",
    "write_layout_blocks",
]
