"""Run one CLI Agent inside a minimal mount-namespace filesystem."""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import subprocess
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--rootfs", type=Path, required=True)
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = list(args.command)
    if command[:1] == ["--"]:
        command = command[1:]
    if not command:
        raise SystemExit("namespace_exec requires a command")

    workspace = args.workspace.resolve()
    root = args.rootfs.resolve()
    executable = args.executable.resolve()
    if not workspace.is_dir() or not executable.is_file():
        raise SystemExit("workspace or Agent executable is unavailable")
    _prepare_root(root)
    _run(["mount", "--make-rprivate", "/"])
    _bind_read_only(Path("/usr"), root / "usr", recursive=True)
    # An nvm installation lives outside /usr. Expose only the Node executable.
    node = shutil.which("node")
    if node:
        _bind_read_only(Path(node).resolve(), root / "opt/csb-bin/node")
    # Keep the .js suffix so Node selects the ES-module loader.  Mounting the
    # shim at an extensionless path makes Node treat it as CommonJS and fail
    # before it can reach the local Codex endpoint.
    _bind_read_only(executable, root / "agent-executable.js")
    package_root = executable.parent.parent
    package_json = package_root / "package.json"
    if package_json.is_file():
        # Node determines whether ``agent-executable.js`` is ESM from the
        # nearest package.json.  Keep the launcher package metadata at the
        # namespace root, where the rewritten path lives.
        _bind_read_only(package_json, root / "package.json")
    # The npm ``codex`` entrypoint is an ES module launcher that resolves its
    # native binary from a sibling ``vendor/<target>/bin`` directory.  Binding
    # only the launcher (the former behavior) changes its ``__dirname`` to
    # ``/`` and makes Node parse it as CommonJS, yielding
    # ``Cannot use import statement outside a module``.  Preserve the vendor
    # tree at the fallback path expected by the launcher while keeping it
    # read-only inside the namespace.
    vendor = _codex_vendor_root(executable)
    if vendor is not None:
        _bind_read_only(vendor, root / "vendor", recursive=True)
    # The isolated system Python cannot see the orchestrator's environment.
    # Mount only the PDF renderer package (including its bundled native libs),
    # never the enclosing environment or filesystem. This adds no per-attempt
    # package copies and exposes no paper data to public-only review contexts.
    renderer = _pdf_renderer_package()
    if renderer is not None:
        _bind_read_only(renderer, root / "opt/csb-python/pymupdf", recursive=True)
    _bind(workspace, root / "workspace")
    for path in _read_only_workspace_paths(workspace):
        _bind_read_only(
            path,
            root / "workspace" / path.relative_to(workspace),
            recursive=True,
        )
    _run(["mount", "-t", "tmpfs", "tmpfs", str(root / "tmp")])
    _run(["mount", "-t", "tmpfs", "tmpfs", str(root / "home")])
    (root / "home" / "agent" / ".codex").mkdir(parents=True)
    _run(["mount", "-t", "proc", "proc", str(root / "proc")])
    for name in ("null", "zero", "random", "urandom"):
        source = Path("/dev") / name
        target = root / "dev" / name
        target.touch(exist_ok=True)
        _bind(source, target)

    rewritten = [value.replace(str(workspace), "/workspace") for value in command]
    rewritten[0] = "/agent-executable.js"
    environment = os.environ.copy()
    environment.update(
        {
            "HOME": "/home/agent",
            "CODEX_HOME": "/home/agent/.codex",
            "TMPDIR": "/tmp",
            "PATH": "/opt/csb-bin:/usr/local/bin:/usr/bin:/bin",
            "PWD": "/workspace",
        }
    )
    for key in ("PYTHONPATH", "LD_LIBRARY_PATH", "CONDA_PREFIX", "CONDA_EXE"):
        environment.pop(key, None)
    if renderer is not None:
        environment["PYTHONPATH"] = "/opt/csb-python"
    os.chroot(root)
    os.chdir("/workspace")
    os.execve(rewritten[0], rewritten, environment)


def _prepare_root(root: Path) -> None:
    if root.exists():
        shutil.rmtree(root)
    for directory in ("usr", "workspace", "tmp", "home", "proc", "dev", "etc"):
        (root / directory).mkdir(parents=True, exist_ok=True)
    for link, target in (("bin", "usr/bin"), ("lib", "usr/lib"), ("lib64", "usr/lib64")):
        path = root / link
        if not path.exists():
            path.symlink_to(target)
    (root / "agent-executable").touch()
    (root / "etc" / "passwd").write_text("agent:x:0:0:agent:/home/agent:/bin/bash\n")
    (root / "etc" / "group").write_text("agent:x:0:\n")
    (root / "etc" / "hosts").write_text("127.0.0.1 localhost\n")


def _read_only_workspace_paths(workspace: Path) -> tuple[Path, ...]:
    """Return canonical input roots without freezing output folders named inputs.

    Task packages legitimately contain writable nested input assets. Recursively
    matching every directory named ``inputs`` would make repair targets separate
    read-only bind mounts. The workspace contract therefore reserves only the
    top-level canonical input roots as immutable.
    """

    return tuple(
        path for name in ("inputs", "private_input") if (path := workspace / name).is_dir()
    )


def _pdf_renderer_package() -> Path | None:
    """Locate the optional, ABI-compatible PyMuPDF dependency, not its environment."""
    spec = importlib.util.find_spec("pymupdf")
    if spec is None or spec.origin is None:
        return None
    return Path(spec.origin).resolve().parent


def _codex_vendor_root(executable: Path) -> Path | None:
    """Locate the platform package vendor directory for the JS Codex shim."""

    package_root = executable.parent.parent
    # npm may hoist the platform package next to @openai/codex.
    for scope in (package_root / "node_modules/@openai", package_root.parent):
        for vendor in sorted(scope.glob("codex-*/vendor")):
            if vendor.is_dir():
                return vendor.resolve()
    return None


def _bind(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        target.mkdir(parents=True, exist_ok=True)
    elif not target.exists():
        target.touch()
    _run(["mount", "--bind", str(source), str(target)])


def _bind_read_only(source: Path, target: Path, *, recursive: bool = False) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        target.mkdir(parents=True, exist_ok=True)
    elif not target.exists():
        target.touch()
    _run(["mount", "--rbind" if recursive else "--bind", str(source), str(target)])
    if recursive:
        _run(["mount", "--make-rslave", str(target)])
    _run(["mount", "-o", "remount,bind,ro", str(target)])


def _run(command: list[str]) -> None:
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise SystemExit(f"Isolation setup failed ({command[0]}): {result.stderr.strip()}")


if __name__ == "__main__":
    main()
