#!/usr/bin/env python3
"""Launch BAGEL or its matching MPICH, using the local Ubuntu package tree."""
import json
import os
from pathlib import Path
import sys

usr = Path(__file__).resolve().parents[1] / "runtime/usr"
lib = usr / "lib/x86_64-linux-gnu"
libs = [lib, lib / "blas", lib / "lapack", usr / "lib/libpsm1"]
os.environ["LD_LIBRARY_PATH"] = os.pathsep.join([*map(str, libs), os.getenv("LD_LIBRARY_PATH", "")]).rstrip(":")
os.environ.setdefault("BAGEL_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", os.environ["BAGEL_NUM_THREADS"])
if Path(sys.argv[0]).name == "bagel-mpirun":
    os.environ["PATH"] = str(usr / "bin") + ":" + os.environ["PATH"]
    os.execl(usr / "bin/mpiexec.hydra", "mpiexec.hydra", *sys.argv[1:])


def resolve_basis(value):
    if isinstance(value, list):
        return [resolve_basis(v) for v in value]
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"basis", "df_basis"} and isinstance(item, str) and "/" not in item:
                path = usr / "share/bagel" / (item + ".json")
                if path.is_file():
                    value[key] = str(path)
                    continue
            value[key] = resolve_basis(item)
    return value


if len(sys.argv) != 2:
    raise SystemExit("usage: BAGEL input.json")
source = Path(sys.argv[1])
staged = Path.cwd() / f".{source.stem}.bagel-resolved.json"
staged.write_text(json.dumps(resolve_basis(json.loads(source.read_text()))))
os.execl(usr / "bin/BAGEL", "BAGEL", str(staged))
