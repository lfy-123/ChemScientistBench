from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from src.core.io import read_jsonl, write_json, write_jsonl
from src.core.resume_workflow import STAGES, command_digest, execute_resume, prepare_resume
from src.integrations.mineru import build_mineru_queue, run_mineru_queue
from src.late_stage_runner import run_stage06_07_from_history
from src.pipeline import run_pipeline


def _load_local_environment() -> None:
    environment_bin = str(Path(sys.prefix) / "bin")
    path_entries = os.environ.get("PATH", "").split(os.pathsep)
    if environment_bin not in path_entries:
        os.environ["PATH"] = os.pathsep.join([environment_bin, *path_entries])


def main(argv: list[str] | None = None) -> int:
    _load_local_environment()
    parser = argparse.ArgumentParser(prog="csb-pipeline")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run the configured data pipeline")
    run_parser.add_argument("--config", type=Path, help="Use a saved run configuration")
    run_parser.add_argument("--output")
    run_parser.add_argument(
        "--stop-after",
        choices=tuple(f"stage{index:02d}" for index in range(1, 8)),
        help="Override the configured final stage for this invocation",
    )
    run_parser.add_argument(
        "--microbatch",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="Enable or disable the Stage 02 through stop_after microbatch scheduler",
    )
    run_parser.add_argument("--microbatch-size", type=int)
    run_parser.add_argument("--microbatch-concurrency", type=int)
    mineru_parser = subparsers.add_parser(
        "mineru-queue", help="Build or execute a standalone MinerU queue"
    )
    mineru_parser.add_argument("--input", required=True)
    mineru_parser.add_argument("--queue-output", required=True)
    mineru_parser.add_argument("--result-output", required=True)
    mineru_parser.add_argument("--mineru-output", required=True)
    mineru_parser.add_argument("--limit", type=int)
    mineru_parser.add_argument("--execute", action="store_true")
    mineru_parser.add_argument("--command", dest="mineru_command", default="mineru")
    mineru_parser.add_argument("--method", choices=("auto", "txt", "ocr"), default="auto")
    mineru_parser.add_argument("--workers", type=int, default=1)
    mineru_parser.add_argument("--request-batch-size", type=int, default=1)
    mineru_parser.add_argument("--force", action="store_true")

    resume_parser = subparsers.add_parser(
        "resume", help="Plan or resume Stage01-05 at paper/document granularity"
    )
    resume_parser.add_argument("--run-root", type=Path, required=True)
    resume_parser.add_argument("--total", type=int, required=True)
    resume_parser.add_argument("--batch-size", type=int, default=1000)
    resume_parser.add_argument("--template", type=Path, help="Use a saved run configuration")
    resume_parser.add_argument("--batch", action="append", default=[])
    resume_parser.add_argument("--start-stage", choices=STAGES, default="stage01")
    resume_parser.add_argument("--stop-stage", choices=STAGES, default="stage05")
    resume_modes = resume_parser.add_mutually_exclusive_group()
    resume_modes.add_argument("--retry-only", action="store_true")
    resume_modes.add_argument("--pending-only", action="store_true")
    resume_parser.add_argument("--invalidate-stage", action="append", choices=STAGES, default=[])
    resume_parser.add_argument(
        "--resume-config", choices=("original", "current"), default="original"
    )
    resume_parser.add_argument("--dry-run", action="store_true")

    late_parser = subparsers.add_parser(
        "run-stage06-07",
        help="Build and audit one paper from an existing Stage01-05 run",
    )
    late_parser.add_argument("--source-run", type=Path, required=True)
    late_parser.add_argument(
        "--stage05-source-run",
        type=Path,
        help=(
            "Stage05 final-decision run when Stage02-04 assets and Stage05 decisions "
            "are stored separately; defaults to --source-run"
        ),
    )
    late_parser.add_argument("--paper", required=True, help="Paper ID or DOI")
    late_parser.add_argument("--output", type=Path, required=True)
    late_parser.add_argument("--config", type=Path, help="Use a saved run configuration")
    late_parser.add_argument("--harness", choices=("codex",), default="codex")
    late_parser.add_argument("--no-stage07", action="store_true")
    late_parser.add_argument(
        "--expected-bundle-manifest-sha256",
        help="External immutable-cohort bundle manifest trust root",
    )
    args = parser.parse_args(argv)

    if args.command == "run":
        result = run_pipeline(
            args.config,
            stop_after=args.stop_after,
            microbatch_overrides={
                key: value
                for key, value in {
                    "enabled": args.microbatch,
                    "size": args.microbatch_size,
                    "concurrency": args.microbatch_concurrency,
                }.items()
                if value is not None
            },
        )
        if args.output:
            write_json(args.output, result)
    elif args.command == "mineru-queue":
        queue = build_mineru_queue(read_jsonl(args.input), limit=args.limit)
        write_jsonl(args.queue_output, queue)
        rows = run_mineru_queue(
            queue,
            args.mineru_output,
            execute=args.execute,
            command=args.mineru_command,
            method=args.method,
            reuse_existing=not args.force,
            max_workers=args.workers,
            request_batch_size=args.request_batch_size,
        )
        write_jsonl(args.result_output, rows)
        result = {"queued": len(queue), "results": len(rows)}
    elif args.command == "resume":
        values = {
            key: value for key, value in vars(args).items() if key not in {"command", "template"}
        }
        store, specs, plan = prepare_resume(
            run_root=args.run_root,
            total=args.total,
            batch_size=args.batch_size,
            template_path=args.template,
            start_stage=args.start_stage,
            stop_stage=args.stop_stage,
            batch_ids=args.batch,
            pending_only=args.pending_only,
            retry_only=args.retry_only,
            materialize_expansion=not args.dry_run,
        )
        result = (
            plan
            if args.dry_run
            else execute_resume(
                store=store,
                specs=specs,
                total=args.total,
                start_stage=args.start_stage,
                stop_stage=args.stop_stage,
                retry_only=args.retry_only,
                invalidated_stages=args.invalidate_stage,
                resume_config=args.resume_config,
                runtime_overrides={},
                command_digest=command_digest(values),
            )
        )
    elif args.command == "run-stage06-07":
        result = run_stage06_07_from_history(
            source_run=args.source_run,
            stage05_source_run=args.stage05_source_run,
            output=args.output,
            config_path=args.config,
            paper=args.paper,
            harness=args.harness,
            include_stage07=not args.no_stage07,
            expected_bundle_manifest_sha256=args.expected_bundle_manifest_sha256,
        )
    else:
        raise AssertionError(args.command)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.command == "run" or (args.command == "resume" and not args.dry_run):
        return int(result["status"] != "completed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
