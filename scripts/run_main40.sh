#!/usr/bin/env bash
# Main experiment: 40 papers x 2 modes. Run from any directory.
# Fill in values below or export them in the launch shell. Never commit keys.

# Research: codex | claude | antigravity | external
export RCB_AGENT="${RCB_AGENT:-}"
export RCB_MODEL="${RCB_MODEL:-}"
export RCB_API_BASE="${RCB_API_BASE:-}"
export RCB_API_KEY="${RCB_API_KEY:-}"

# External only. Use a dedicated source directory, never the benchmark root.
# Alternatively pass --external-command and its arguments last on the CLI.
export RCB_EXTERNAL_ROOT="${RCB_EXTERNAL_ROOT:-}"
export RCB_EXTERNAL_PYTHON="${RCB_EXTERNAL_PYTHON:-}"
RCB_EXTERNAL_COMMAND=()
# RCB_EXTERNAL_COMMAND=(main.py --prompt-file '{instructions}' --mcp-config '{mcp_config}')

# Judge: Responses API. Leave blank with --no-score.
export JUDGE_MODEL_NAME="${JUDGE_MODEL_NAME:-}"
export JUDGE_API_BASE="${JUDGE_API_BASE:-}"
export JUDGE_API_KEY="${JUDGE_API_KEY:-}"

# Optional absolute paths. Leave blank for the project defaults.
export RESEARCHCHEMBENCH_ENV_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-}"
export RESEARCHCHEMBENCH_FRAMEWORK_ENV="${RESEARCHCHEMBENCH_FRAMEWORK_ENV:-}"
export RESEARCHCHEMBENCH_MODEL_CACHE="${RESEARCHCHEMBENCH_MODEL_CACHE:-}"
export RESEARCHCHEMBENCH_RUNTIME_CACHE="${RESEARCHCHEMBENCH_RUNTIME_CACHE:-}"
export RESEARCHCHEMBENCH_SOFTWARE_ROOT="${RESEARCHCHEMBENCH_SOFTWARE_ROOT:-}"

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
  set -euo pipefail
  umask 077
  ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
  mkdir -p "$ROOT/.cache/tmp" "$ROOT/.cache/runtime"
  export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$ROOT/.cache/tmp" XDG_CACHE_HOME="$ROOT/.cache/runtime"
  ENV_ROOT=${RESEARCHCHEMBENCH_ENV_ROOT:-"$ROOT/.cache/envs"}
  # The consolidated general runtime also contains the benchmark framework.
  # Set RESEARCHCHEMBENCH_FRAMEWORK_ENV for a separate framework environment.
  FRAMEWORK=${RESEARCHCHEMBENCH_FRAMEWORK_ENV:-"$ENV_ROOT/general-modern-openmpi5"}
  PYTHON=${RCB_PYTHON:-"$FRAMEWORK/bin/python"}
  if [[ ! -x "$PYTHON" && -z "${RCB_PYTHON:-}" ]]; then PYTHON=python3; fi
  export RESEARCHCHEMBENCH_EXECUTION_MODE=local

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
    --tool-discovery-mode progressive
    --tool-response-profile compact_v1
    --no-completion-check-enabled
    --live-progress
    --progress-console
  )

  export RCB_MAIN40_DEFAULTS="${params[*]}"
  if (( ${#RCB_EXTERNAL_COMMAND[@]} )); then
    printf -v RCB_COMMAND_DEFAULT '%q ' "${RCB_EXTERNAL_COMMAND[@]}"
    export RCB_COMMAND_DEFAULT
  fi
  exec "$PYTHON" "$ROOT/scripts/run_main40.py" "$@"
fi

# Generic CLI only: uncomment the entries you need, then source this script.
# OpenCode
# export OPENAI_API_KEY=''
# export RESEARCHCHEMBENCH_OPENCODE_BASE_URL='https://api.deepseek.com/v1'
# export RESEARCHCHEMBENCH_OPENCODE_MODEL='deepseek/deepseek-v4-flash'

# Distributed workers: use a JSON inventory for ssh or sandbox.
# export RESEARCHCHEMBENCH_EXECUTION_MODE='local'
# export RCB_DISTRIBUTED_TRANSPORT=''
# export RCB_DISTRIBUTED_INVENTORY=''
# export RCB_DISTRIBUTED_WORKER_INVENTORY='.worker_inventory.local.json'
# export RCB_DISTRIBUTED_STATE_ROOT=''
# export RCB_DISTRIBUTED_LEASE_TIMEOUT_SECONDS='900'
# export RCB_DISTRIBUTED_KNOWN_HOSTS_FILE='.worker_known_hosts.local'
# export RCB_DISTRIBUTED_DIRECT_SSH_OPTIONS='-o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=.worker_known_hosts.local'
# export RCB_SANDBOX_API_KEY=''

# Inline SSH alternative: omit both inventories, set the count and capacity.
# export RCB_DISTRIBUTED_WORKER_COUNT='0'
# export RCB_DISTRIBUTED_WORKER_1_ENABLED='1'
# export RCB_DISTRIBUTED_WORKER_1_ID='compute-1'
# export RCB_DISTRIBUTED_WORKER_1_NAME='compute-1'
# export RCB_DISTRIBUTED_WORKER_1_GATEWAY_SSH_TARGET=''
# export RCB_DISTRIBUTED_WORKER_1_EXECUTION_SSH_TARGET=''
# export RCB_DISTRIBUTED_WORKER_1_DIRECT_IP=''
# export RCB_DISTRIBUTED_WORKER_1_LOGICAL_CPUS='0'
# export RCB_DISTRIBUTED_WORKER_1_PHYSICAL_CORES='0'
# export RCB_DISTRIBUTED_WORKER_1_MEMORY_MB='0'
# export RCB_DISTRIBUTED_WORKER_1_AVAILABLE_CPU_CORES='0'
# export RCB_DISTRIBUTED_WORKER_1_AVAILABLE_MEMORY_MB='0'
# export RCB_DISTRIBUTED_WORKER_1_GPU_COUNT='0'
# export RCB_DISTRIBUTED_WORKER_1_CPU_AFFINITY=''
# export RCB_DISTRIBUTED_WORKER_1_COMPUTE_CPU_IDS=''
