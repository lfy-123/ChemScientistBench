#!/usr/bin/env bash
# Run from the repository root. Fill the empty values in a private local copy,
# or supply them as environment variables. Do not commit a configured copy.
set +x
set -euo pipefail
umask 077

# Judge 1
GPT_MODEL_NAME="gpt-6.1-sol"
GPT_API_URL=""
GPT_API_KEY=""

# Judge 2
DEEPSEEK_MODEL_NAME="deepseek-v4.1-flash"
DEEPSEEK_API_URL=""
DEEPSEEK_API_KEY=""

# Judge 3
QWEN_MODEL_NAME="qwen4-max"
QWEN_API_URL=""
QWEN_API_KEY=""

# Environment variables take precedence over the defaults above.
export CSB_JUDGE_GPT_MODEL_NAME="${CSB_JUDGE_GPT_MODEL_NAME:-$GPT_MODEL_NAME}"
export CSB_JUDGE_GPT_API_URL="${CSB_JUDGE_GPT_API_URL:-$GPT_API_URL}"
export CSB_JUDGE_GPT_API_KEY="${CSB_JUDGE_GPT_API_KEY:-$GPT_API_KEY}"
export CSB_JUDGE_DEEPSEEK_MODEL_NAME="${CSB_JUDGE_DEEPSEEK_MODEL_NAME:-$DEEPSEEK_MODEL_NAME}"
export CSB_JUDGE_DEEPSEEK_API_URL="${CSB_JUDGE_DEEPSEEK_API_URL:-$DEEPSEEK_API_URL}"
export CSB_JUDGE_DEEPSEEK_API_KEY="${CSB_JUDGE_DEEPSEEK_API_KEY:-$DEEPSEEK_API_KEY}"
export CSB_JUDGE_QWEN_MODEL_NAME="${CSB_JUDGE_QWEN_MODEL_NAME:-$QWEN_MODEL_NAME}"
export CSB_JUDGE_QWEN_API_URL="${CSB_JUDGE_QWEN_API_URL:-$QWEN_API_URL}"
export CSB_JUDGE_QWEN_API_KEY="${CSB_JUDGE_QWEN_API_KEY:-$QWEN_API_KEY}"

interpreter=${CSB_SUBMISSION_PYTHON:-${CSB_PYTHON:-}}
if [[ -z "$interpreter" ]]; then
    for py in .cache/submission-venv/bin/python "${CSB_ENV_ROOT:-.cache/envs}/general-modern-openmpi5/bin/python" .venv/bin/python; do
        if [[ -x "$py" ]]; then
            interpreter=$py
            break
        fi
    done
fi
exec "${interpreter:-python3}" -B -m evaluation.submission "$@"
