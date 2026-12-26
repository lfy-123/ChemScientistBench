"""Command-line interface for the managed chemistry software cache."""

from __future__ import annotations

import argparse
import json
from typing import Any

from .manager import SoftwareManager


def _print(value: Any) -> None:
    print(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="researchchem-software")
    parser.add_argument("--cache-root")
    parser.add_argument("--catalog")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("init")
    status = subparsers.add_parser("status")
    status.add_argument("software_id", nargs="?")
    stage = subparsers.add_parser("stage")
    stage.add_argument("software_id")
    stage.add_argument("package")
    install = subparsers.add_parser("install")
    install.add_argument("software_id")
    install.add_argument("--package")
    verify = subparsers.add_parser("verify")
    verify.add_argument("software_id", nargs="?")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    manager = SoftwareManager(args.cache_root, catalog_path=args.catalog)
    if args.command == "init":
        result = manager.initialize()
    elif args.command == "status":
        result = manager.status(args.software_id)
    elif args.command == "stage":
        result = manager.stage(args.software_id, args.package)
    elif args.command == "install":
        result = manager.install(args.software_id, package=args.package)
    elif args.command == "verify":
        result = manager.verify(args.software_id)
    else:
        raise AssertionError(args.command)
    _print(result)
    if args.command == "verify" and any(item["status"] != "pass" for item in result):
        return 1
    return 0
