"""Grade saved outputs with a native Codex Judge; never rerun the research."""
import argparse
import json
from pathlib import Path

from evaluation.provenance.evidence_archive import open_archive
from .service import score_workspace


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--workspace", type=Path)
    source.add_argument("--archive", type=Path)
    parser.add_argument("--rules", type=Path)
    parser.add_argument("--output-dir", type=Path, help="Optional separate session directory; default: in the run")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--publish", action="store_true", help="Publish this score to the original run")
    args = parser.parse_args(argv)
    if args.archive and (args.publish or not args.output_dir or args.output_dir.resolve().is_relative_to(args.archive.resolve())):
        parser.error("--archive requires an external --output-dir and cannot be combined with --publish")
    result = score_workspace(args.archive / "workspace" if args.archive else args.workspace,
        rules_root=args.rules or (args.archive / "task_snapshot" if args.archive else None),
        output_dir=args.output_dir, evidence_index=open_archive(args.archive) if args.archive else None,
        publish=args.publish or not args.output_dir, resume=args.resume)
    print(json.dumps({**result, "evaluation_status": result["status"]}, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "scored" else 2


if __name__ == "__main__":
    raise SystemExit(main())
