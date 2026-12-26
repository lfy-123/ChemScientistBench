"""Check one installed prefix against its Linux Conda and Python inventories."""

import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

spec = Path(sys.argv[1])
prefix = Path(sys.prefix)
conda = {json.loads(p.read_bytes())["fn"] for p in (prefix / "conda-meta").glob("*.json")}
expected = {unquote(line.split("#")[0].rsplit("/", 1)[-1])
            for line in (spec / "linux-64.explicit.txt").read_text().splitlines() if "://" in line}
python = set(subprocess.check_output(
    [sys.executable, "-I", "-m", "pip", "list", "--disable-pip-version-check", "--format=freeze"],
    text=True,
).splitlines())
inventory = set((spec / "linux-64.pip-freeze.txt").read_text().splitlines())
for label, actual, reference in [("Conda", conda, expected), ("Python", python, inventory)]:
    if actual != reference:
        raise SystemExit(f"{prefix.name} {label}: missing {sorted(reference - actual)}, extra {sorted(actual - reference)}")
    print(f"{prefix.name}: {len(actual)} {label} records match")
