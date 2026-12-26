#!/usr/bin/env bash

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  echo "This script must be sourced: source chemistry_toolbox/scripts/activate_toolbox_env.sh" >&2
  exit 2
fi

SCRIPT_PATH="$(readlink -f "${BASH_SOURCE[0]}")"
ROOT_DIR="$(cd "$(dirname "$SCRIPT_PATH")/../.." && pwd)"
ENV_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-$ROOT_DIR/.cache/envs}"
ENV_DIR="${RESEARCHCHEMBENCH_FRAMEWORK_ENV:-$ENV_ROOT/general-modern-openmpi5}"

if [[ ! -x "$ENV_DIR/bin/python" ]]; then
  echo "Toolbox environment not found at $ENV_DIR" >&2
  echo "Create it with: bash chemistry_toolbox/scripts/setup_toolbox_env.sh" >&2
  return 1
fi

export PATH="$ENV_DIR/bin:$PATH"
export LD_LIBRARY_PATH="$ENV_DIR/lib:${LD_LIBRARY_PATH:-}"
export RESEARCHCHEMBENCH_MODEL_CACHE="${RESEARCHCHEMBENCH_MODEL_CACHE:-$ROOT_DIR/.cache/models}"
export RESEARCHCHEMBENCH_RUNTIME_CACHE="${RESEARCHCHEMBENCH_RUNTIME_CACHE:-$ROOT_DIR/.cache/runtime}"
export XDG_CACHE_HOME="$RESEARCHCHEMBENCH_RUNTIME_CACHE"
mkdir -p "$RESEARCHCHEMBENCH_RUNTIME_CACHE"

echo "ChemScientistBench framework environment activated: $ENV_DIR"
