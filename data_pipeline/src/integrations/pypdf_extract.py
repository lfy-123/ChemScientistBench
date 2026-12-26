"""Small subprocess entrypoint for parallel pypdf text extraction."""

from __future__ import annotations

import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    values = list(sys.argv[1:] if argv is None else argv)
    if len(values) != 2:
        raise SystemExit("usage: python -m src.integrations.pypdf_extract INPUT.pdf OUTPUT.txt")
    source = Path(values[0]).expanduser().resolve()
    target = Path(values[1]).expanduser().resolve()
    try:
        import fitz  # PyMuPDF: fast C-backed extraction when available.

        document = fitz.open(str(source))
        text = "\n\n".join(page.get_text("text") or "" for page in document)
        document.close()
    except ImportError:
        from pypdf import PdfReader

        reader = PdfReader(str(source))
        text = "\n\n".join(page.extract_text() or "" for page in reader.pages)
    if not text.strip():
        raise RuntimeError(f"pypdf produced empty output: {source}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
