#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLBOX_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PROJECT_ROOT="$(cd "${TOOLBOX_ROOT}/.." && pwd)"
SPEC_ROOT="${PROJECT_ROOT}/scripts/environment"
TARGET_ROOT="${RESEARCHCHEMBENCH_ENV_ROOT:-${PROJECT_ROOT}/.cache/envs}"
SOFTWARE_ROOT="${RESEARCHCHEMBENCH_SOFTWARE_ROOT:-${PROJECT_ROOT}/.cache/software}"
MANAGER="${RCB_CONDA_MANAGER:-$(command -v mamba || command -v conda)}"

# pip resolves local editable requirements against the current directory, so
# make builds independent of where this script was invoked from.
cd "${PROJECT_ROOT}"
export PYTHONNOUSERSITE=1 PIP_CONFIG_FILE=/dev/null PIP_DISABLE_PIP_VERSION_CHECK=1
export PIP_INDEX_URL="${RCB_PIP_INDEX_URL:-https://pypi.org/simple}"
unset PIP_EXTRA_INDEX_URL

ALL_ENVIRONMENTS=(
  general-modern-openmpi5
  molecular-simulation-openff
  reaction-kinetics
)

usage() {
  echo "Usage: $0 [--recreate] [--from-lock] [all|ENV ...]"
  echo "Target root: RESEARCHCHEMBENCH_ENV_ROOT (default: ${PROJECT_ROOT}/.cache/envs)"
  echo "Conda manager: RCB_CONDA_MANAGER (default: mamba, then conda)"
  echo "Available environments: ${ALL_ENVIRONMENTS[*]}"
}

recreate=0
from_lock=0
selected=()
while (($#)); do
  case "$1" in
    --recreate) recreate=1 ;;
    --from-lock) from_lock=1 ;;
    -h|--help) usage; exit 0 ;;
    all) selected=("${ALL_ENVIRONMENTS[@]}") ;;
    *) selected+=("$1") ;;
  esac
  shift
done
if ((${#selected[@]} == 0)); then
  selected=("${ALL_ENVIRONMENTS[@]}")
fi

mkdir -p "${TARGET_ROOT}"
for name in "${selected[@]}"; do
  spec_dir="${SPEC_ROOT}/${name}"
  case "${name}" in
    reaction-kinetics) target_name="kinetics-legacy" ;;
    *) target_name="${name}" ;;
  esac
  prefix="${TARGET_ROOT}/${target_name}"
  lock_file="${spec_dir}/linux-64.explicit.txt"
  if [[ ! -f "${spec_dir}/environment.yml" ]]; then
    echo "Unknown environment: ${name}" >&2
    usage >&2
    exit 2
  fi
  if ((recreate)) && [[ -x "${prefix}/bin/python" ]]; then
    "${MANAGER}" env remove -y -p "${prefix}"
  fi
  if [[ ! -x "${prefix}/bin/python" ]]; then
    if ((from_lock)); then
      [[ -s "${lock_file}" ]] || { echo "Missing exact lock: ${lock_file}" >&2; exit 2; }
      "${MANAGER}" create -y -p "${prefix}" --file "${lock_file}"
    else
      "${MANAGER}" env create -y -p "${prefix}" -f "${spec_dir}/environment.yml"
    fi
  else
    if ((from_lock)); then
      "${prefix}/bin/python" -I "${SCRIPT_DIR}/verify_environment_lock.py" "$spec_dir" || {
        echo "Rebuild this prefix with --from-lock --recreate $name" >&2
        exit 1
      }
      continue
    fi
    "${MANAGER}" env update -p "${prefix}" -f "${spec_dir}/environment.yml" --prune
  fi
  if ((from_lock)); then
    "${prefix}/bin/python" -m pip install --no-deps -r "${spec_dir}/requirements.txt"
  else
    "${prefix}/bin/python" -m pip install -r "${spec_dir}/requirements.in"
  fi
  if [[ "$name" == molecular-simulation-openff ]]; then
    "${prefix}/bin/python" -c 'from openbabel import openbabel as ob; ob.OBMol()'
    PATH="${prefix}/bin:$PATH" "${prefix}/bin/acpype" -h >/dev/null
  fi
  if [[ "${name}" == "reaction-kinetics" ]]; then
    "${prefix}/bin/python" "${SCRIPT_DIR}/patch_pysisyphus.py"
    "${SCRIPT_DIR}/install_patched_kinbot.sh" "${prefix}"
    install -m 0755 "${TOOLBOX_ROOT}/environment/shims/censo" "${prefix}/bin/censo"
    if [[ -s "$SOFTWARE_ROOT/state/censo/home/.censo2rc" ]]; then
      echo "Using existing CENSO configuration."
    elif [[ -x "$SOFTWARE_ROOT/installations/orca/6.1.1/orca" && -x "$SOFTWARE_ROOT/shared/mpi/openmpi/4.1.8-fortran/bin/mpirun" ]]; then
      RESEARCHCHEMBENCH_SOFTWARE_ROOT="$SOFTWARE_ROOT" "${prefix}/bin/python" "${SCRIPT_DIR}/configure_censo_runtime.py" \
        --project-root "${PROJECT_ROOT}" --environment-root "${TARGET_ROOT}"
    else
      echo "CENSO configuration deferred: install ORCA 6.1.1 and OpenMPI 4.1.8, then run configure_censo_runtime.py."
    fi
  fi
  if ! check_output="$("${prefix}/bin/python" -m pip check 2>&1)"; then
    # ACPYPE names the PyPI wheel; the Conda binding and CLI are tested above.
    if [[ "$name" == "molecular-simulation-openff" && "$check_output" == 'acpype 2023.10.27 requires openbabel-wheel, which is not installed.' ]]; then
      check_output="ACPYPE uses Conda Open Babel (binding and CLI verified)."
    else
      echo "$check_output" >&2
      exit 1
    fi
  fi
  echo "$check_output"
  if ((from_lock)); then
    "${prefix}/bin/python" -I "${SCRIPT_DIR}/verify_environment_lock.py" "$spec_dir"
  fi
done

echo "Built ${#selected[@]} environment(s) under ${TARGET_ROOT}."
