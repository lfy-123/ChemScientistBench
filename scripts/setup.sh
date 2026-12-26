#!/usr/bin/env bash
# Rebuild from the release locks. License acceptance stays with the operator.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
if [[ $# -gt 1 || ( $# -eq 1 && $1 != --full ) ]]; then
  echo 'Usage: bash scripts/setup.sh [--full]' >&2
  exit 2
fi
umask 077
for tool in git curl patch node npm python3 ip unshare taskset dpkg-deb autoreconf perl; do
  command -v "$tool" >/dev/null || { echo "Missing: $tool" >&2; exit 1; }
done
[[ $(node --version) == v24.14.0 ]] || { echo 'Install Node.js 24.14.0 first.' >&2; exit 1; }
command -v mamba >/dev/null || command -v conda >/dev/null || { echo 'Install Mamba or Conda first.' >&2; exit 1; }

mkdir -p .cache/{packages,downloads,tmp,runtime}
chmod 700 .cache .cache/packages
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$PWD/.cache/tmp" XDG_CACHE_HOME="$PWD/.cache/runtime"
export XDG_CONFIG_HOME="$PWD/.cache/runtime/config" XDG_DATA_HOME="$PWD/.cache/runtime/data"
export CONDA_REGISTER_ENVS=false
export CONDA_PKGS_DIRS="$PWD/.cache/downloads/conda"
export PIP_CACHE_DIR="$PWD/.cache/downloads/pip" npm_config_cache="$PWD/.cache/downloads/npm"
export RESEARCHCHEMBENCH_ENV_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-$PWD/.cache/envs}"
export RESEARCHCHEMBENCH_SOFTWARE_ROOT="${RESEARCHCHEMBENCH_SOFTWARE_ROOT:-$PWD/.cache/software}"
export CLAUDE_CONFIG_DIR="$PWD/.cache/runtime/claude"
py="$RESEARCHCHEMBENCH_ENV_ROOT/general-modern-openmpi5/bin/python"

echo '[1/5] Replaying the three Conda and pip locks'
bash chemistry_toolbox/scripts/build_environments.sh --from-lock all
echo '[2/5] Installing the sandbox and agent CLIs'
bash scripts/_support/install_runsc.sh
bash scripts/_support/install_harnesses.sh
for cli in codex-0.165.0/node_modules/.bin/codex claude-2.1.312/node_modules/.bin/claude antigravity-1.5.0/bin/agy; do
  ".cache/harness/$cli" --version
done
echo '[3/5] Preparing the chemistry software and data'
bash scripts/_support/install_pyfrag.sh
"$py" -m scripts._support.install_native "$@"
echo '[4/5] Downloading MiniLM and indexing the bundled manuals'
"$py" chemistry_toolbox/scripts/cache_minilm_model.py
echo '[5/5] Testing tool discovery, calculations and sandbox execution'
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
"$py" chemistry_toolbox/scripts/verify_toolbox.py --smoke --no-write > .cache/runtime/verification.json
"$py" - "$@" <<'PY'
import json, sys
with open(".cache/runtime/verification.json") as report:
    data = json.load(report)
missing = data["installation"]["unavailable_backend_count"]
print(f'{data["backend_count"] - missing}/{data["backend_count"]} backends available.')
if missing and "--full" in sys.argv:
    raise SystemExit("Full setup requires all backends. See .cache/runtime/verification.json")
PY
echo 'Setup passed. See .cache/runtime/verification.json for backend availability and smoke results.'
