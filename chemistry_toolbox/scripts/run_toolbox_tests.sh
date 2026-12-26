#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ENV_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-$ROOT_DIR/.cache/envs}"
# The general runtime includes the editable benchmark package and MCP deps.
FRAMEWORK_ENV="${RESEARCHCHEMBENCH_FRAMEWORK_ENV:-$ENV_ROOT/general-modern-openmpi5}"
PYTHON_BIN="${RESEARCHCHEM_TEST_PYTHON:-$FRAMEWORK_ENV/bin/python}"

cd "$ROOT_DIR"
"$PYTHON_BIN" -m chemistry_toolbox.mcp.tool_manager validate
exec "$PYTHON_BIN" chemistry_toolbox/scripts/check_mcp_tools.py "$@"
