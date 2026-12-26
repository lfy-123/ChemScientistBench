#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLBOX_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PROJECT_ROOT="$(cd "${TOOLBOX_ROOT}/.." && pwd)"
TARGET_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-${PROJECT_ROOT}/.cache/envs}"
ENVIRONMENT_ROOT="${PROJECT_ROOT}/scripts/environment"
MANAGER="${RCB_CONDA_MANAGER:-$(command -v mamba || command -v conda)}"

declare -A PREFIXES=(
  [general-modern-openmpi5]="general-modern-openmpi5"
  [molecular-simulation-openff]="molecular-simulation-openff"
  [reaction-kinetics]="kinetics-legacy"
)

selected=("$@")
if ((${#selected[@]} == 0)); then
  selected=("${!PREFIXES[@]}")
fi

for name in "${selected[@]}"; do
  [[ -n "${PREFIXES[${name}]:-}" ]] || {
    echo "Unknown environment: ${name}" >&2
    exit 2
  }
  prefix="${TARGET_ROOT}/${PREFIXES[${name}]}"
  [[ -x "${prefix}/bin/python" ]] || { echo "Missing environment: ${prefix}" >&2; exit 2; }
  lock_dir="${ENVIRONMENT_ROOT}/${name}"
  explicit="${lock_dir}/linux-64.explicit.txt"
  temporary="${explicit}.tmp"
  {
    printf '@EXPLICIT\n'
    # Mamba links explicit packages in file order. Run GTK hooks after their libraries.
    "${MANAGER}" list -p "${prefix}" --explicit --md5 | awk '
      /\/gdk-pixbuf-/ {gdk=$0; next}
      /\/librsvg-/ {svg=$0; next}
      /\/gtk3-/ {gtk=$0; next}
      /^https?:\/\// {print}
      END {if (gdk) print gdk; if (svg) print svg; if (gtk) print gtk}'
  } > "${temporary}"
  mv "${temporary}" "${explicit}"
  "${prefix}/bin/python" -I - "${lock_dir}" <<'PY'
import json, sys, sysconfig
from importlib.metadata import distributions
from pathlib import Path

out = Path(sys.argv[1])
owned = {Path(sys.prefix, f).parent for record in (Path(sys.prefix) / "conda-meta").glob("*.json")
         for f in json.loads(record.read_bytes())["files"] if f.endswith(("/METADATA", "/PKG-INFO"))}
packages = {}
for dist in distributions(path=[sysconfig.get_path("purelib")]):
    name = dist.metadata["Name"]
    # Some reference prefixes have stale metadata beside the Conda installation.
    managed = dist._path in owned
    if managed or name not in packages:
        packages[name] = (dist.version, managed)
inventory, pip_only = [], []
for name in sorted(packages, key=str.lower):
    version, managed = packages[name]
    line = f"{name}=={version}\n"
    inventory.append(line)
    if not managed and name.lower() != "kinbot":  # installed from patched source
        pip_only.append("-e .\n" if name.lower() == "researchchembench" else line)
(out / "linux-64.pip-freeze.txt").write_text("".join(inventory))
(out / "requirements.txt").write_text("".join(pip_only))
PY
done

PROJECT_ROOT="${PROJECT_ROOT}" ENVIRONMENT_ROOT="${ENVIRONMENT_ROOT}" python3 - <<'PY'
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

root = Path(os.environ["ENVIRONMENT_ROOT"])
project = Path(os.environ["PROJECT_ROOT"])
files = []
for path in sorted([*root.glob("*/linux-64.*.txt"), *root.glob("*/requirements.txt")]):
    files.append(
        {
            "path": str(path.relative_to(project)),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "line_count": len(path.read_text(encoding="utf-8").splitlines()),
        }
    )
payload = {
    "schema_version": 1,
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "platform": "linux-64",
    "files": files,
}
(root / "lock-manifest.json").write_text(
    json.dumps(payload, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
PY

echo "Captured ${#selected[@]} environment lock(s) under ${ENVIRONMENT_ROOT}."
