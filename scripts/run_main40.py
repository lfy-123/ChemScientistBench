#!/usr/bin/env python3
"""Run the 40 paired ChemScientistBench tasks. See scripts/README.md."""
import argparse
import json
import os
import shlex
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "tasks"
MODES = {"autonomous_research": "autonomous_research", "method_guided": "paper_reproduction"}


def set_run_root(out):
    os.environ.update(RESEARCHCHEMBENCH_RESULTS_ROOT=str(out), RESEARCHCHEMBENCH_WORKSPACES_DIR=str(out),
                      RESEARCHCHEMBENCH_TASK_ROOTS=str(TASKS))
    sys.path.insert(0, str(ROOT))


def main():
    # Direct Python invocations use the same defaults as the Bash entry point.
    defaults = os.environ.pop("RCB_MAIN40_DEFAULTS", None)
    if defaults is None:
        os.environ["RCB_PYTHON"] = sys.executable
        os.execvp("bash", ["bash", str(Path(__file__).with_suffix(".sh")), *sys.argv[1:]])

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--resume", type=Path, metavar="RUN_DIR", help="Resume one main40 run; completed research resumes grading only")
    parser.add_argument("--mode", choices=["both", *MODES], help="Task selection")
    parser.add_argument("--paper-id", help="Run just this main-set paper in the selected mode(s)")
    agents = ("codex", "claude", "antigravity", "external")
    parser.add_argument("--agent", choices=agents, default=os.getenv("RCB_AGENT", ""))
    parser.add_argument("--external-root", default=os.getenv("RCB_EXTERNAL_ROOT"), help="Dedicated read-only harness directory")
    parser.add_argument("--external-python", default=os.getenv("RCB_EXTERNAL_PYTHON"), help="Python interpreter for an external script")
    parser.add_argument("--external-command", nargs=argparse.REMAINDER, metavar="ARG", help="External argv template (pass last)")
    parser.add_argument("--check-harness", action="store_true", help="Check external command, sandbox and MCP without model calls")
    parser.add_argument("--model", default=os.getenv("RCB_MODEL", ""))
    parser.add_argument("--api-base", default=os.getenv("RCB_API_BASE", ""), help="Research endpoint; key: RCB_API_KEY")
    parser.add_argument("--judge-model", default=os.getenv("JUDGE_MODEL_NAME", ""))
    parser.add_argument("--judge-base", default=os.getenv("JUDGE_API_BASE", ""), help="Responses endpoint; key: JUDGE_API_KEY")
    parser.add_argument("--judge-effort", help="Judge effort")
    parser.add_argument("--effort", choices=["medium", "high"], help="Reasoning effort (external adapters must implement it)")
    parser.add_argument("--no-score", action="store_true", help="Run research without a judge")
    parser.add_argument("--dry-run", action="store_true", help="Offline preflight; no API or compute jobs")
    numbers = (
        "timeout_seconds", "compute_action_timeout_seconds", "fast_action_timeout_seconds",
        "mcp_tool_timeout_seconds", "max_turns", "report_reserve", "available_cpu_cores",
        "available_memory_mb", "available_gpu_count", "context_window_tokens", "auto_compact_token_limit",
        "job_review_seconds", "job_wait_heartbeat_seconds", "job_event_settle_seconds",
        "job_event_max_batch_seconds", "job_internal_poll_interval_seconds", "job_failure_tail_chars",
        "max_concurrent_runs", "repeats",
    )
    switches = ("completion_check_enabled", "live_progress", "progress_console")
    settings = (*numbers, *switches, "tool_discovery_mode", "tool_response_profile")
    for name in settings:
        if name in switches:
            field = {"action": argparse.BooleanOptionalAction}
        else:
            field = {"type": int if name in numbers else str}
        parser.add_argument("--" + name.replace("_", "-"), help=name, **field)
    parser.set_defaults(**vars(parser.parse_args(defaults.split())))
    args = parser.parse_args()
    out = Path(os.getenv("RESEARCHCHEMBENCH_WORKSPACES_DIR") or ROOT / "workspaces").resolve()
    if args.resume:
        if len(sys.argv) != 2 and not (len(sys.argv) == 3 and sys.argv[1] == "--resume"):
            parser.error("Use --resume RUN_DIR alone; the saved run supplies its settings")
        workspace = args.resume.expanduser().resolve()
        if workspace.parent.parent == out or workspace.parent == out:
            path = workspace / "config.json"
        elif workspace.parent.parent.name == "cli_runs" and workspace.parents[3] == out / "main40":
            out = workspace.parents[2]
            path = out / "config.json"
        else:
            parser.error("Expected the task directory under workspaces/")
        if not path.is_file() or not (workspace / "_meta.json").is_file():
            parser.error("Not a saved main40 run")
        judge = json.loads(path.read_text())["judge"]
        if judge["enabled"] and not os.getenv("JUDGE_API_KEY", "").strip():
            parser.error("Set JUDGE_API_KEY to resume grading")
        set_run_root(out)
        os.chdir(ROOT)
        from evaluation.execution.control import main as manage
        return manage(["resume", "--resume", "--run-root", str(workspace), "--run-id", workspace.name])

    if args.agent and args.agent not in agents:
        parser.error("Set RCB_AGENT to " + ", ".join(agents))
    external = args.agent == "external"
    if args.check_harness and (not external or args.dry_run):
        parser.error("--check-harness requires --agent external and cannot be combined with --dry-run")
    if external and args.external_command is None:
        args.external_command = shlex.split(os.environ.pop("RCB_COMMAND_DEFAULT", ""))
    if external and not args.external_command:
        parser.error("Set RCB_EXTERNAL_COMMAND in the script or pass --external-command last")
    if not external and args.external_command is not None:
        parser.error("--external-command requires --agent external")
    ids = {mode: sorted(p.name for p in (TASKS / mode).glob("paper_*") if p.is_dir()) for mode in MODES}
    if len(ids["autonomous_research"]) != 40 or ids["autonomous_research"] != ids["method_guided"]:
        parser.error("Expected 40 matching paper IDs in tasks/autonomous_research and tasks/method_guided")
    tasks = [{"paper_id": p, "task_type": mode} for directory, mode in MODES.items()
             if args.mode in ("both", directory) for p in ids[directory] if not args.paper_id or args.paper_id == p]
    if not tasks:
        parser.error(f"Unknown main-set paper: {args.paper_id}")
    key = os.getenv("RCB_API_KEY", "")
    if not args.dry_run and not args.check_harness:
        if not all((args.agent, args.model, args.api_base, key)):
            parser.error("Set --agent, --model, --api-base and RCB_API_KEY")
        if not args.no_score and not all((args.judge_model, args.judge_base, os.getenv("JUDGE_API_KEY"))):
            parser.error("Set --judge-model, --judge-base and JUDGE_API_KEY, or use --no-score")

    set_run_root(out)
    config = {name: getattr(args, name) for name in settings}
    config.update(name="main40", tasks=tasks, agents=[args.agent or "mock"],
                  execution_mode="local", recovery_enabled=True, resume=True,
                  task_source={"kind": "main40", "root": str(TASKS)},
                  judge={"enabled": not args.no_score, "model": args.judge_model,
                         "base_url": args.judge_base, "api_key_env": "JUDGE_API_KEY",
                         "reasoning_effort": args.judge_effort})
    os.environ.update(RCB_AGENT=args.agent, RCB_MODEL=args.model, RCB_API_BASE=args.api_base)
    if args.agent == "codex":
        config.update(codex_model=args.model, codex_base_url=args.api_base,
                      codex_reasoning_effort=args.effort, model_wait_strategy="host_heartbeat_wait")
    elif args.agent == "claude":
        config["claude_effort"] = args.effort
    elif args.agent == "antigravity":
        config.update(antigravity_model=args.model, antigravity_effort=args.effort)
    elif external:
        from evaluation.agent_plugins.external import main40_definition
        try:
            definition = main40_definition(args)
        except ValueError as exc:
            parser.error(str(exc))
        config.update(recovery_enabled=False, resume=False, agent_allow_internet=False,
                      agent_definitions={"external": definition})
        if args.check_harness:
            config["tasks"] = tasks[:1]
            config["repeats"] = 1
            config["judge"]["enabled"] = False
    os.chdir(ROOT)
    from evaluation.cli import run_eval
    tmp = ROOT / ".cache/tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=tmp) as folder:
        path = Path(folder) / "config.json"
        path.write_text(json.dumps(config, indent=2) + "\n")
        print(f"{len(config['tasks'])} tasks | {args.mode}", flush=True)
        return run_eval(path, dry_run=args.dry_run, no_score=args.no_score, check_harness=args.check_harness)


if __name__ == "__main__":
    raise SystemExit(main())
