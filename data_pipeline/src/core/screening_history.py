"""Explicit, hash-bound retention of completed historical screening work.

Retaining history is not revalidation under the new science policy. Receipts are
created during an operator migration, never automatically by the runtime.
"""
from pathlib import Path
from src.contracts import read_json
from src.core.io import sha256_file
from src.stages.paper_screening import VERSION


def accepts_history(root, *, expected, receipt_name="screening_history.json", required_files=()):
    root = Path(root)
    try:
        receipt = read_json(root / receipt_name)
        files = receipt.get("files") or {}
        if (receipt.get("accepted_by_screening_version") != VERSION
                or receipt.get("expected") != expected or not files
                or not set(required_files) <= set(files)):
            return False
        for relative, digest in files.items():
            p = (root / relative).resolve()
            if root.resolve() not in p.parents or not p.is_file() or sha256_file(p) != digest:
                return False
        return True
    except (OSError, ValueError, TypeError):
        return False
