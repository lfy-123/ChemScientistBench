#!/usr/bin/env bash
set +x
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Paths are relative to data_pipeline/. Environment variables override these defaults.
export PAPERS_DIR="${PAPERS_DIR:-datasets/papers}"
export RUN_DIR="${RUN_DIR:-runs/current}"
export STOP_AFTER="${STOP_AFTER:-stage07}"   # stage01 ... stage07
export SCREEN_WORKERS="${SCREEN_WORKERS:-8}"
export MICROBATCH_SIZE="${MICROBATCH_SIZE:-10}"
export GROBID_WORKERS="${GROBID_WORKERS:-4}"
export MINERU_WORKERS="${MINERU_WORKERS:-1}"   # one local process by default
export MINERU_BATCH_SIZE="${MINERU_BATCH_SIZE:-1}"
export MINERU_TIMEOUT="${MINERU_TIMEOUT:-3000}"

# Stage02/03/05: screening. Keep real keys in the calling shell, not in Git.
export CSB_SCREENING_API_BASE_URL="${CSB_SCREENING_API_BASE_URL:-}"
export CSB_SCREENING_API_KEY="${CSB_SCREENING_API_KEY:-}"
export CSB_STAGE02_SCREENING_MODEL="${CSB_STAGE02_SCREENING_MODEL:-DeepSeek-V4-Pro}"
export CSB_STAGE03_SCREENING_MODEL="${CSB_STAGE03_SCREENING_MODEL:-Nex-N2-Pro}"
export CSB_STAGE05_BOUNDARY_REVIEWER_MODEL="${CSB_STAGE05_BOUNDARY_REVIEWER_MODEL:-Nex-N2-Pro}"
export CSB_STAGE05_FEASIBILITY_JUDGE_MODEL="${CSB_STAGE05_FEASIBILITY_JUDGE_MODEL:-Qwen3.8-27B}"
export CSB_STAGE02_SCREENING_FALLBACK_MODELS="${CSB_STAGE02_SCREENING_FALLBACK_MODELS-Nex-N2-Pro,DeepSeek-V4-Flash,Nex-N2-Pro-w8a8,DeepSeek-V4-Flash-DSpark,Qwen3.6-27B}"
export CSB_STAGE03_SCREENING_FALLBACK_MODELS="${CSB_STAGE03_SCREENING_FALLBACK_MODELS-DeepSeek-V4-Pro,DeepSeek-V4-Flash,Nex-N2-Pro-w8a8,DeepSeek-V4-Flash-DSpark,Qwen3.6-27B}"

# Stage06/07: Codex. The judge can use a separate endpoint and model.
export CSB_BUILDER_BASE_URL="${CSB_BUILDER_BASE_URL:-}"
export CSB_BUILDER_API_KEY="${CSB_BUILDER_API_KEY:-}"
export CSB_BUILDER_MODEL="${CSB_BUILDER_MODEL:-gpt-5.6-sol}"
export CSB_BUILDER_REASONING_EFFORT="${CSB_BUILDER_REASONING_EFFORT:-high}"
export CSB_BUILDER_CODEX_WIRE_API="${CSB_BUILDER_CODEX_WIRE_API:-}" # responses / chat_completions
export CSB_JUDGE_BASE_URL="${CSB_JUDGE_BASE_URL:-$CSB_BUILDER_BASE_URL}"
export CSB_JUDGE_API_KEY="${CSB_JUDGE_API_KEY:-}"
if [[ "$CSB_JUDGE_BASE_URL" == "$CSB_BUILDER_BASE_URL" ]]; then
  export CSB_JUDGE_API_KEY="${CSB_JUDGE_API_KEY:-$CSB_BUILDER_API_KEY}"
fi
export CSB_JUDGE_MODEL="${CSB_JUDGE_MODEL:-$CSB_BUILDER_MODEL}"
export CSB_JUDGE_REASONING_EFFORT="${CSB_JUDGE_REASONING_EFFORT:-$CSB_BUILDER_REASONING_EFFORT}"
export CSB_JUDGE_CODEX_WIRE_API="${CSB_JUDGE_CODEX_WIRE_API:-}"
export AGENT_WORKERS="${AGENT_WORKERS:-1}"
export AGENT_TIMEOUT="${AGENT_TIMEOUT:-7200}"
export BUILDER_TOOL_CALLS="${BUILDER_TOOL_CALLS:-120}"
export JUDGE_TOOL_CALLS="${JUDGE_TOOL_CALLS:-120}"
export BLIND_REVIEW_TOOL_CALLS="${BLIND_REVIEW_TOOL_CALLS:-30}"

export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
case "${1:-run}" in
  -h|--help)
    echo "Usage: scripts/run_pipeline.sh [command] [options]"
    echo "  setup [grobid]   Install locked Python dependencies and both parsers or only GROBID"
    echo "  grobid           Start GROBID on this server"
    echo "  batch            Build and audit a selected Stage05 cohort"
    echo "  recover          Recheck saved Stage07 audits without model calls"
    echo "Default command: run. Other pipeline commands:"
    exec python -m src --help ;;
  setup)
    # Install into the active Conda environment without pruning its native tools.
    : "${CONDA_PREFIX:?Activate the pipeline Conda environment first}"
    uv export --locked --no-dev | uv pip install --python "$CONDA_PREFIX/bin/python" -r -
    export JAVA_HOME="${JAVA_HOME:-$CONDA_PREFIX}"
    mkdir -p third_party
    if [[ ! -d third_party/grobid/.git ]]; then
      git clone --depth 1 --branch 0.9.0 https://github.com/grobidOrg/grobid.git third_party/grobid
    fi
    git -C third_party/grobid diff --quiet HEAD
    git -C third_party/grobid checkout --detach 0.9.0
    (cd third_party/grobid && ./gradlew --no-daemon :grobid-service:distZip)
    if [[ "${2:-}" == grobid ]]; then exit 0; fi
    if [[ ! -d third_party/MinerU/.git ]]; then
      git clone https://github.com/opendatalab/MinerU.git third_party/MinerU
    fi
    revision=79d6d8d79fb8f3ddba5cc34c07a16f0ec36f56c7
    git -C third_party/MinerU diff --quiet HEAD
    git -C third_party/MinerU fetch origin "$revision"
    git -C third_party/MinerU checkout --detach "$revision"
    python -m pip install --index-url https://download.pytorch.org/whl/cu124 \
      torch==2.6.0+cu124 torchvision==0.21.0+cu124
    python -m pip install -e 'third_party/MinerU[pipeline]' \
      numpy==1.26.4 opencv-python==4.11.0.86 transformers==4.57.3
    python -m pip check
    export HF_HOME="$PWD/.model_cache/huggingface" MODELSCOPE_CACHE="$PWD/.model_cache/modelscope"
    export HF_HUB_CACHE="$HF_HOME/hub" HUGGINGFACE_HUB_CACHE="$HF_HOME/hub"
    export MINERU_TOOLS_CONFIG_JSON="$PWD/.model_cache/mineru/mineru.json"
    mkdir -p .model_cache/mineru
    python -m mineru.cli.models_download --source auto --model_type pipeline
    python - <<'CHECK'
import json, os
from pathlib import Path
import torch

models = Path(json.loads(Path(os.environ["MINERU_TOOLS_CONFIG_JSON"]).read_text())["models-dir"]["pipeline"])
if not models.is_absolute() or not models.is_dir():
    raise SystemExit(f"MinerU pipeline models not found: {models}")
print("Local parser device:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")
CHECK
    mineru --version
    ;;
  grobid)
    export JAVA_HOME="${JAVA_HOME:-${CONDA_PREFIX:?Activate the pipeline Conda environment first}}"
    cd third_party/grobid
    exec ./gradlew --no-daemon run ;;
  batch) shift; exec python -m src.late_stage_batch "$@" ;;
  recover) shift; exec python -m src.stages.stage07_task_judge.recovery "$@" ;;
  *) exec python -m src "${@:-run}" ;;
esac
