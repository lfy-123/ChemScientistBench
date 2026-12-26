#!/usr/bin/env python3
"""Probe one backend runtime from inside that runtime's Python environment."""

from __future__ import annotations

import argparse
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLBOX_ROOT = Path(__file__).resolve().parents[1]
ROOT = TOOLBOX_ROOT.parent
SOURCE_ROOT = TOOLBOX_ROOT / "src"
for path in (SOURCE_ROOT, ROOT):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    args = parser.parse_args()

    from chemistry_toolbox.mcp.profiles import apply_profile, load_profile_config
    from chemistry_toolbox.src.catalog import backend_specs
    from chemistry_toolbox.src.runtime import probe_all_backends

    profile = apply_profile(args.profile)
    for path in reversed(os.environ.get("PYTHONPATH", "").split(os.pathsep)):
        if path and path not in sys.path:
            sys.path.insert(0, path)
    health = dict(profile.get("health_checks") or {})
    module_results = {}
    for module_name in health.get("modules", []):
        try:
            module = importlib.import_module(str(module_name))
            module_results[str(module_name)] = {
                "available": True,
                "version": str(getattr(module, "__version__", "unknown")),
            }
        except Exception as exc:
            module_results[str(module_name)] = {
                "available": False,
                "error": f"{type(exc).__name__}: {exc}",
            }
    command_results = {str(command): shutil.which(str(command)) for command in health.get("commands", [])}
    manual_results = {str(command): shutil.which(str(command)) for command in health.get("manual_commands", [])}
    external_results = {}
    for value in health.get("external_commands", []):
        from chemistry_toolbox.src.environment_layout import resolve_configured_path

        path = resolve_configured_path(str(value))
        external_results[str(value)] = str(path.resolve()) if path.is_file() else None

    dependency_environment = os.environ.copy()
    dependency_environment.pop("PYTHONPATH", None)
    with tempfile.TemporaryDirectory(prefix="researchchem_pip_check_") as temporary:
        dependency_probe = subprocess.run(
            [sys.executable, "-m", "pip", "check"],
            cwd=temporary,
            env=dependency_environment,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    dependency_lines = (
        [line.strip() for line in dependency_probe.stdout.splitlines() if line.strip()]
        if dependency_probe.returncode != 0
        else []
    )
    allowed_dependency_patterns = [
        re.compile(str(value))
        for value in health.get("allowed_dependency_issue_patterns", [])
    ]
    ignored_dependency_issues = [
        line
        for line in dependency_lines
        if any(pattern.fullmatch(line) for pattern in allowed_dependency_patterns)
    ]
    unignored_dependency_issues = [
        line for line in dependency_lines if line not in ignored_dependency_issues
    ]
    dependency_check = {
        "success": dependency_probe.returncode == 0 or not unignored_dependency_issues,
        "returncode": dependency_probe.returncode,
        "output": dependency_probe.stdout.strip(),
        "ignored_issues": ignored_dependency_issues,
        "unignored_issues": unignored_dependency_issues,
    }

    specifications = [backend_specs()[backend_id] for backend_id in profile["backends"]]
    backend_health = probe_all_backends(specifications)
    allowed_unavailable = set(
        (load_profile_config().get("audit") or {}).get(
            "allowed_unavailable_backends", []
        )
    )
    unexpected_unavailable = sorted(
        backend_id
        for backend_id, item in backend_health.items()
        if not item.get("available") and backend_id not in allowed_unavailable
    )
    required_ok = (
        all(item["available"] for item in module_results.values())
        and all(command_results.values())
        and all(external_results.values())
        and dependency_check["success"]
        and not unexpected_unavailable
    )
    result = {
        "profile": args.profile,
        "conda_name": profile.get("conda_name"),
        "python": sys.executable,
        "python_version": sys.version.split()[0],
        "expected_backends": sorted(profile["backends"]),
        "backend_health": backend_health,
        "allowed_unavailable_backends": sorted(
            set(profile["backends"]) & allowed_unavailable
        ),
        "unexpected_unavailable_backends": unexpected_unavailable,
        "modules": module_results,
        "commands": command_results,
        "external_commands": external_results,
        "dependency_check": dependency_check,
        "manual_commands": manual_results,
        "required_ok": required_ok,
    }
    print("PROFILE_PROBE_JSON=" + json.dumps(result, ensure_ascii=False))
    return 0 if required_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
