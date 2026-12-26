#!/usr/bin/env python3
"""Check the PubChem compound lookup with a bounded live request."""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
import time
from pathlib import Path

TOOLBOX_ROOT = Path(__file__).resolve().parents[1]
ROOT = TOOLBOX_ROOT.parent
SOURCE_ROOT = TOOLBOX_ROOT / "src"
for path in (SOURCE_ROOT, ROOT):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from chemistry_toolbox.src.service import execute_action
from chemistry_toolbox.scripts.verify_toolbox import write_smoke_report


STATUS_PATH = TOOLBOX_ROOT / "evidence" / "status" / "data_source_smoke_status.json"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=STATUS_PATH,
        help="Status JSON destination.",
    )
    args = parser.parse_args(argv)
    action_id = "search_compounds"
    request = {
        "inputs": {"query": "water"},
        "method_spec": {},
        "action_settings": {"max_records": 1},
        "resource_limits": {"cpu_cores": 1},
    }
    with tempfile.TemporaryDirectory(prefix="researchchem-data-source-smoke-") as temporary:
        os.environ["RESEARCHCHEMBENCH_WORKSPACE"] = temporary
        started = time.monotonic()
        response = execute_action(action_id, request)
        result = response.get("result") or {}
        return write_smoke_report(args.output, [{
            "action": action_id,
            "backend": response.get("backend"),
            "status": response["status"],
            "elapsed_seconds": round(time.monotonic() - started, 6),
            "record_count": result.get("count"),
            "error": response.get("error"),
            "warnings": response.get("warnings", []),
        }])


if __name__ == "__main__":
    raise SystemExit(main())
