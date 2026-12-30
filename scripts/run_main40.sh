#!/usr/bin/env bash
# Main experiment: 40 papers x 2 modes. Run from any directory.
# Fill in values below or export them in the launch shell. Never commit keys.

# Research: codex | claude | antigravity | external
export CSB_AGENT="${CSB_AGENT:-}"
export CSB_MODEL="${CSB_MODEL:-}"
export CSB_API_BASE="${CSB_API_BASE:-}"
export CSB_API_KEY="${CSB_API_KEY:-}"

# External only. Use a dedicated source directory, never the benchmark root.
# Alternatively pass --external-command and its arguments last on the CLI.
export CSB_EXTERNAL_ROOT="${CSB_EXTERNAL_ROOT:-}"
export CSB_EXTERNAL_PYTHON="${CSB_EXTERNAL_PYTHON:-}"
CSB_EXTERNAL_COMMAND=()
# CSB_EXTERNAL_COMMAND=(main.py --prompt-file '{instructions}' --mcp-config '{mcp_config}')

# Judge: Responses API. Leave blank with --no-score.
export JUDGE_MODEL_NAME="${JUDGE_MODEL_NAME:-}"
export JUDGE_API_BASE="${JUDGE_API_BASE:-}"
export JUDGE_API_KEY="${JUDGE_API_KEY:-}"

# Optional absolute paths. Leave blank for the project defaults.
export CSB_ENV_ROOT="${CSB_ENV_ROOT:-}"
export CSB_FRAMEWORK_ENV="${CSB_FRAMEWORK_ENV:-}"
export CSB_MODEL_CACHE="${CSB_MODEL_CACHE:-}"
export CSB_RUNTIME_CACHE="${CSB_RUNTIME_CACHE:-}"
export CSB_SOFTWARE_ROOT="${CSB_SOFTWARE_ROOT:-}"

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
  set -euo pipefail
  umask 077
  ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
  mkdir -p "$ROOT/.cache/tmp" "$ROOT/.cache/runtime"
  export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$ROOT/.cache/tmp" XDG_CACHE_HOME="$ROOT/.cache/runtime"
  ENV_ROOT=${CSB_ENV_ROOT:-"$ROOT/.cache/envs"}
  # The consolidated general runtime also contains the benchmark framework.
  # Set CSB_FRAMEWORK_ENV for a separate framework environment.
  FRAMEWORK=${CSB_FRAMEWORK_ENV:-"$ENV_ROOT/general-modern-openmpi5"}
  PYTHON=${CSB_PYTHON:-"$FRAMEWORK/bin/python"}
  if [[ ! -x "$PYTHON" && -z "${CSB_PYTHON:-}" ]]; then PYTHON=python3; fi
  export CSB_EXECUTION_MODE=local

  # Override individual options on the command line, e.g. --mode method_guided.
  params=(
    --mode both                    # both | autonomous_research | method_guided
    --effort medium                # Codex / Claude Code / Antigravity
    --judge-effort high
    --max-concurrent-runs 1        # local runs, resources below are per task
    --repeats 1
    --available-cpu-cores 48
    --available-memory-mb 204800
    --available-gpu-count 0

    --timeout-seconds 345600       # 96 hours of effective research time
    --compute-action-timeout-seconds 345600
    --fast-action-timeout-seconds 345600
    --mcp-tool-timeout-seconds 345660
    --max-turns 2000
    --report-reserve 100           # included in max-turns
    --context-window-tokens 500000
    --auto-compact-token-limit 400000

    --job-review-seconds 86400     # 24-hour progress check, not a cancellation
    --job-wait-heartbeat-seconds 172800
    --job-event-settle-seconds 60
    --job-event-max-batch-seconds 300
    --job-internal-poll-interval-seconds 2
    --job-failure-tail-chars 2000
    --no-completion-check-enabled
    --live-progress
    --progress-console
  )

  export CSB_MAIN40_DEFAULTS="${params[*]}"
  if (( ${#CSB_EXTERNAL_COMMAND[@]} )); then
    printf -v CSB_COMMAND_DEFAULT '%q ' "${CSB_EXTERNAL_COMMAND[@]}"
    export CSB_COMMAND_DEFAULT
  fi
  exec "$PYTHON" "$ROOT/scripts/run_main40.py" "$@"
fi

# Generic CLI only: uncomment the entries you need, then source this script.
# OpenCode
# export OPENAI_API_KEY=''
# export CSB_OPENCODE_BASE_URL='https://api.deepseek.com/v1'
# export CSB_OPENCODE_MODEL='deepseek/deepseek-v4-flash'

# Distributed workers: use a JSON inventory for ssh or sandbox.
# export CSB_EXECUTION_MODE='local'
# export CSB_DISTRIBUTED_TRANSPORT=''
# export CSB_DISTRIBUTED_INVENTORY='.worker_inventory.local.json'
# export CSB_DISTRIBUTED_STATE_ROOT=''
# export CSB_DISTRIBUTED_LEASE_TIMEOUT_SECONDS='900'
# export CSB_DISTRIBUTED_KNOWN_HOSTS_FILE='.worker_known_hosts.local'
# export CSB_DISTRIBUTED_DIRECT_SSH_OPTIONS='-o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=.worker_known_hosts.local'
# export CSB_SANDBOX_API_KEY=''

# Inline SSH alternative: omit both inventories, set the count and capacity.
# export CSB_DISTRIBUTED_WORKER_COUNT='0'
# export CSB_DISTRIBUTED_WORKER_1_ENABLED='1'
# export CSB_DISTRIBUTED_WORKER_1_ID='compute-1'
# export CSB_DISTRIBUTED_WORKER_1_NAME='compute-1'
# export CSB_DISTRIBUTED_WORKER_1_GATEWAY_SSH_TARGET=''
# export CSB_DISTRIBUTED_WORKER_1_EXECUTION_SSH_TARGET=''
# export CSB_DISTRIBUTED_WORKER_1_DIRECT_IP=''
# export CSB_DISTRIBUTED_WORKER_1_LOGICAL_CPUS='0'
# export CSB_DISTRIBUTED_WORKER_1_PHYSICAL_CORES='0'
# export CSB_DISTRIBUTED_WORKER_1_MEMORY_MB='0'
# export CSB_DISTRIBUTED_WORKER_1_AVAILABLE_CPU_CORES='0'
# export CSB_DISTRIBUTED_WORKER_1_AVAILABLE_MEMORY_MB='0'
# export CSB_DISTRIBUTED_WORKER_1_GPU_COUNT='0'
# export CSB_DISTRIBUTED_WORKER_1_CPU_AFFINITY=''
# export CSB_DISTRIBUTED_WORKER_1_COMPUTE_CPU_IDS=''
