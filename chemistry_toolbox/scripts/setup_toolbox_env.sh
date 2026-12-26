#!/usr/bin/env bash
set -euo pipefail

SCRIPT_PATH="$(readlink -f "${BASH_SOURCE[0]}")"
ROOT_DIR="$(cd "$(dirname "$SCRIPT_PATH")/../.." && pwd)"
cd "$ROOT_DIR"
ENV_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-$ROOT_DIR/.cache/envs}"
ENV_DIR="${RESEARCHCHEMBENCH_FRAMEWORK_ENV:-$ENV_ROOT/general-modern-openmpi5}"
MANAGER=""
SKIP_VERIFY=0
FROM_LOCK=0

usage() {
  cat <<'EOF'
Create the project-local ChemScientistBench framework environment.

Usage:
  bash chemistry_toolbox/scripts/setup_toolbox_env.sh [options]

Options:
  --env-dir PATH          Environment prefix (default: .cache/envs/general-modern-openmpi5).
  --manager PATH          Explicit mamba/conda executable.
  --from-lock             Replay and verify the Linux Conda and pip locks.
  --skip-verify           Install only; skip catalog and MCP checks.
  -h, --help              Show this help.

The script installs the ChemScientistBench framework, evaluation runtime, and
open-source chemistry dependencies under tested numerical pins.
Licensed/account-gated programs and API keys are never downloaded or written.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --env-dir)
      ENV_DIR="$(realpath -m "$2")"
      shift 2
      ;;
    --manager)
      MANAGER="$2"
      shift 2
      ;;
    --from-lock)
      FROM_LOCK=1
      shift
      ;;
    --skip-verify)
      SKIP_VERIFY=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$MANAGER" ]]; then
  if command -v mamba >/dev/null 2>&1; then
    MANAGER="$(command -v mamba)"
  elif command -v conda >/dev/null 2>&1; then
    MANAGER="$(command -v conda)"
  else
    echo "Neither mamba nor conda is available. Use --manager PATH." >&2
    exit 1
  fi
fi

SPEC_DIR="$ROOT_DIR/scripts/environment/general-modern-openmpi5"
if [[ ! -x "$ENV_DIR/bin/python" ]]; then
  if [[ "$FROM_LOCK" -eq 1 ]]; then
    LOCK_FILE="$SPEC_DIR/linux-64.explicit.txt"
    [[ -s "$LOCK_FILE" ]] || { echo "Missing framework lock: $LOCK_FILE" >&2; exit 2; }
    "$MANAGER" create -y -p "$ENV_DIR" --file "$LOCK_FILE"
  else
    "$MANAGER" env create -y -p "$ENV_DIR" -f "$SPEC_DIR/environment.yml"
  fi
fi

PYTHON_BIN="$ENV_DIR/bin/python"
export PYTHONNOUSERSITE=1 PIP_CONFIG_FILE=/dev/null PIP_INDEX_URL="${RCB_PIP_INDEX_URL:-https://pypi.org/simple}"
unset PIP_EXTRA_INDEX_URL
if ((FROM_LOCK)); then
  "$PYTHON_BIN" -m pip install --no-deps -r "$SPEC_DIR/requirements.txt"
  "$PYTHON_BIN" -I chemistry_toolbox/scripts/verify_environment_lock.py "$SPEC_DIR"
else
  "$PYTHON_BIN" -m pip install -r "$SPEC_DIR/requirements.in"
fi
"$PYTHON_BIN" -m pip check

"$PYTHON_BIN" "$ROOT_DIR/chemistry_toolbox/scripts/cache_minilm_model.py"

export PATH="$ENV_DIR/bin:$PATH"
export LD_LIBRARY_PATH="$ENV_DIR/lib:${LD_LIBRARY_PATH:-}"
for command in \
  researchchembench \
  researchchembench-eval \
  researchchem-mcp-server \
  researchchem-mcp-install \
  researchchem-tool \
  researchchem-software; do
  [[ -x "$ENV_DIR/bin/$command" ]] || {
    echo "Missing console entry point after project installation: $command" >&2
    exit 1
  }
done

if [[ "$SKIP_VERIFY" -eq 1 ]]; then
  echo "Installation completed without verification: $ENV_DIR"
  exit 0
fi

RESEARCHCHEM_TEST_PYTHON="$PYTHON_BIN" bash "$ROOT_DIR/chemistry_toolbox/scripts/run_toolbox_tests.sh"

echo "ChemScientistBench framework environment installed and verified: $ENV_DIR"
