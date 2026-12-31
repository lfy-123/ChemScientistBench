"""Check, grade, package or verify ChemScientistBench leaderboard results."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import os
from zipfile import BadZipFile
from pathlib import Path

from . import JUDGES, ROUNDS
from .archive import package, verify
from .scanner import scan, catalog
from .scoring import grade, connection
from .statistics import summarize
from .transport import MAX_MULTIPART
from .validation import problems


def plan(runs):
    return [(r["workspace"], r["task_package_content_sha256"], r["submission_sha256"], m, n)
            for r in runs if not r["issues"] for n in range(1, ROUNDS + 1) for m in JUDGES
            if n not in r["rounds"][m]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    verify_cmd = commands.add_parser("verify")
    verify_cmd.add_argument("archive", type=Path)
    verify_cmd.add_argument("--results-sha256", help="Match results.json to the digest in the GitHub issue")
    for name in ("check", "score", "package"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--workspace", type=Path, required=True, help="One run or a parent of runs")
        cmd.add_argument("--mode", choices=("ar", "mg"), help="Filter a mixed directory by research mode")
        cmd.add_argument("--run", action="append", default=[], help="Exact run ID; repeat to select a cohort")
        if name == "score":
            cmd.add_argument("--workers", type=int, choices=range(1, 17), default=1)
            cmd.add_argument("--dry-run", action="store_true")
        elif name == "package":
            cmd.add_argument("--strict", action="store_true", help="Require a complete release submission")
            cmd.add_argument("--scores-only", action="store_true", help="Draft without evidence")
            cmd.add_argument("--output", type=Path, help="New output directory")
            cmd.add_argument("--reuse-evidence", type=Path, help="Previous trusted draft ZIP for the same frozen runs")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        if args.command == "verify":
            print("Verified", verify(args.archive, results_sha256=args.results_sha256))
            return 0
        runs = scan(args.workspace, args.run, args.mode)
        issues = problems(runs, catalog().values())
        print("Task", *JUDGES, "Original  Score  Judge SD  Status  Run")
        for r in runs:
            p = summarize(r)
            result = "--     --" if p["score"] is None else f"{p['score']:.2f}  {p['judge_sd']:.2f}"
            original = "--" if r["original_score"] is None else f"{r['original_score']:.2f}"
            print(r["task"], *(f"{len(r['rounds'][m])}/3" for m in JUDGES), original, result,
                  r["status"], r["run_id"])
            for x in r["excluded"]:
                print("  Excluded:", x["model"], x["number"], x["reason"])
        print("Ready for evidence checks" if not issues else "Draft: " + "; ".join(issues))
        if args.command == "package":
            out = args.output or Path("submissions") / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            target = package(runs, issues, out, args.strict, args.scores_only, args.reuse_evidence)
            print("Export:", target)
            if args.strict:
                print("Select:", target / "results.json")
                print("Submit: https://lfy-123.github.io/ChemScientistBench/submit.html")
                parts = sorted((target / "upload").glob("submission-*.zip"))
                if (target / "submission.zip").stat().st_size > MAX_MULTIPART:
                    print("Share this full ZIP via a public Hugging Face file link:", target / "submission.zip")
                elif parts:
                    print("Share submission.zip via Hugging Face or attach ALL numbered ZIPs to the same issue:")
                    for part in parts:
                        print(part, part.stat().st_size, "bytes")
                else:
                    print("Attach or share via Hugging Face:", target / "submission.zip")
        if args.command != "score":
            return 0
        jobs = plan(runs)
        print(f"{len(jobs)} missing rounds", flush=True)
        if args.dry_run:
            for path, _, _, model, number in jobs:
                print(path.name, model, number)
            return 0
        if not jobs:
            return 0
        for model in {j[3] for j in jobs}:
            connection(model)
        with ProcessPoolExecutor(args.workers) as pool:
            futures = {pool.submit(grade, job): job for job in jobs}
            for future in as_completed(futures):
                path, _, _, model, number = futures[future]
                try:
                    result = future.result()
                except Exception as exc:
                    result = type(exc).__name__
                print(path.name, model, number, result, flush=True)
        return int(bool(plan(scan(args.workspace, args.run, args.mode))))
    except ModuleNotFoundError as error:
        parser.error(f"Missing {error.name}. Set CSB_SUBMISSION_PYTHON to the benchmark Python interpreter.")
    except (ValueError, OSError, KeyError, ImportError, BadZipFile) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
