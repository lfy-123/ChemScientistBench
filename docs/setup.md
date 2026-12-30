# Environment

[ChemScientistBench](../README.md) · [All guides](README.md) · [简体中文](zh/setup.md)

**Environment** · [Software and weights](software.md) · [Run evaluations](run.md) · [Grading](grading.md) · [Repository map](architecture.md)

Run the following commands in Bash. If you already have a checkout, start in its root directory and skip this step.

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

## Check task packages

On Linux, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run this from the repository root. The first run downloads Python and dependencies as needed. You can skip this check if you are ready for a full installation.

```bash
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

Expect `80 tasks | both` and 80 lines with `status=preflight_ready`. The last lines give the paths to `eval_report.md` and `results.json`. The mock agent checks task loading only. No model calls or scientific calculations run. To check just one pair, see the [T03 command](../tasks/TASK_IDS.md).

## Prepare the host

- Use Linux x86-64 (reference: Ubuntu 22.04), Bash, Python 3.10+ and a short path without spaces. The exact kinetics lock needs an **x86-64-v4** CPU. Allow **120 GB free** for installation plus space for runs. Native builds use up to 24 cores.
- The default **per-run** allocation is 48 logical CPUs, 200 GiB RAM and no GPU. The host must allow user, mount and network namespaces and [gVisor](https://gvisor.dev/docs/user_guide/install/). A container that blocks these operations cannot run the reference sandbox.
- Install [Mamba](https://mamba.readthedocs.io/en/latest/installation/mamba-installation.html) or [Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html) (reference versions: 2.1.0 and 25.7.0 respectively) and [Node.js **24.14.0** with npm](https://nodejs.org/dist/v24.14.0/). The installer checks the exact Node version.
- Allow package downloads from conda-forge, PyPI, npm, GitHub, GitLab, GNU, Ubuntu archives, Open MPI, Google Cloud Storage and Hugging Face. Model endpoints are separate.

<details>
<summary>Ubuntu 22.04: install host utilities</summary>

Use the [system package list](../scripts/environment/system-requirements.txt) with an administrator, or run:

```bash
sudo apt-get update
sudo apt-get install -y $(sed '/^# Optional GUI tools/,$d; /^#/d' scripts/environment/system-requirements.txt)
```

The optional GUI packages are excluded. Node.js and the Conda manager are separate installations.

</details>

Check the host. On Ubuntu, look for `x86-64-v4 (supported, searched)`. The namespace probe creates a temporary network interface inside its own namespace. It should exit successfully with no output.

```bash
node --version
npm --version
mamba --version || conda --version
/lib64/ld-linux-x86-64.so.2 --help | grep x86-64-v4
unshare --user --map-root-user --mount --net --fork sh -ec '
  ip link set lo up
  ip link add csb0 type dummy
  ip addr add 192.0.2.1/24 dev csb0
  ip link set csb0 up'
df -h .
```

**Full setup:** follow [Software and weights](software.md) for the public or licensed installation. The steps below are for building, checking or repairing just the environments.

## Reproducing the three environments

Run the commands below **from the repository root** in Bash. Use Linux x86-64, Git and Mamba 2.1.0 or Conda (25.7.0). You need access to conda-forge, PyPI and GitHub, or equivalent cached packages. The exact kinetics lock includes x86-64-v4 builds. Use a compatible CPU for the reference installation. See the [host library list](../scripts/environment/system-requirements.txt) for optional native/GUI tools.

| Installed prefix under `.cache/envs/` | Python | Contents | Pip requirements |
|---|---:|---|---|
| `general-modern-openmpi5` | 3.11 | Editable benchmark, MCP, RDKit, quantum chemistry, NumPy 2 and OpenMPI 5 | [requirements.txt](../scripts/environment/general-modern-openmpi5/requirements.txt) |
| `molecular-simulation-openff` | 3.12 | OpenFF, ACPYPE, AmberTools 24.8, OpenMM, GROMACS, PLUMED and MDAnalysis | [requirements.txt](../scripts/environment/molecular-simulation-openff/requirements.txt) |
| `kinetics-legacy` | 3.11 | MPICH 4, xTB, CREST, CENSO, Pysisyphus, Sella and KinBot | [requirements.txt](../scripts/environment/reaction-kinetics/requirements.txt) |

### One-command installation

The full installer already runs this step. For **environments only**, run this command or use the manual alternative below.

```bash
bash chemistry_toolbox/scripts/build_environments.sh --from-lock all
```

The installer creates all three environments, applies the runtime patches, checks dependencies and compares each installed Conda build and Python package version with the [reference inventories](../scripts/environment/DEPENDENCIES.md). Success ends with `Built 3 environment(s)`. Existing prefixes are reused only if both inventories match. To deliberately replace one, for example, run `bash chemistry_toolbox/scripts/build_environments.sh --from-lock --recreate reaction-kinetics`; this deletes and rebuilds **only** `.cache/envs/kinetics-legacy`.

<details>
<summary><strong>Manual installation with three requirements.txt files</strong></summary>


Use the same Linux locks without the batch installer. Run the following blocks in order in the **same shell**. Replace `mamba` with `conda` if needed. Each prefix has its own Python, so activation is unnecessary. Conda installs Python, compiled libraries and scientific programs first. Each `requirements.txt` lists the remaining Python packages, including their pinned indirect dependencies. Use `--no-deps` to keep pip from replacing the Conda packages. The framework's `-e .` needs the checkout as the working directory.

```bash
mkdir -p .cache/{downloads,tmp}
export PYTHONNOUSERSITE=1 TMPDIR="$PWD/.cache/tmp"
export CONDA_PKGS_DIRS="$PWD/.cache/downloads/conda" PIP_CACHE_DIR="$PWD/.cache/downloads/pip"
spec="$PWD/scripts/environment"
scripts="$PWD/chemistry_toolbox/scripts"
general="$PWD/.cache/envs/general-modern-openmpi5"
md="$PWD/.cache/envs/molecular-simulation-openff"
kin="$PWD/.cache/envs/kinetics-legacy"

# 1. Framework and general chemistry
mamba create -y -p "$general" --file "$spec/general-modern-openmpi5/linux-64.explicit.txt"
"$general/bin/python" -m pip install --no-deps -r "$spec/general-modern-openmpi5/requirements.txt"

# 2. Molecular simulation
mamba create -y -p "$md" --file "$spec/molecular-simulation-openff/linux-64.explicit.txt"
"$md/bin/python" -m pip install --no-deps -r "$spec/molecular-simulation-openff/requirements.txt"

# 3. Kinetics (the source directory and installed prefix have different names)
mamba create -y -p "$kin" --file "$spec/reaction-kinetics/linux-64.explicit.txt"
"$kin/bin/python" -m pip install --no-deps -r "$spec/reaction-kinetics/requirements.txt"
"$kin/bin/python" "$scripts/patch_pysisyphus.py"
bash "$scripts/install_patched_kinbot.sh" "$kin"
install -m 0755 "$PWD/chemistry_toolbox/environment/shims/censo" "$kin/bin/censo"
```

Check the three manually installed prefixes. Each verification should print two `records match` lines.

```bash
"$general/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/general-modern-openmpi5"
"$md/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/molecular-simulation-openff"
"$kin/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/reaction-kinetics"
"$general/bin/python" -m pip check
"$kin/bin/python" -m pip check
"$md/bin/python" -c 'from openbabel import openbabel as ob; ob.OBMol()'
PATH="$md/bin:$PATH" "$md/bin/acpype" -h >/dev/null
```

For the molecular environment, `"$md/bin/python" -m pip check` reports that ACPYPE 2023.10.27 requires `openbabel-wheel`. Conda supplies Open Babel instead. The installer accepts only that message after testing the binding and CLI above. Do not install a second binding.

To resolve unpinned builds separately, use `bash chemistry_toolbox/scripts/build_environments.sh all` with fresh prefixes. This uses each `environment.yml` and `requirements.in`; versions may differ. Standard `setup.sh` requires exact lock matches and rejects different builds. See [environment details](../scripts/environment/README.md).

</details>

After either **locked** installation path, `bash scripts/setup.sh` verifies and reuses
the three prefixes, then installs the remaining components. Add `--full` if
you have staged the complete inputs. No separate local config file is needed.

## Command-line tools

The general environment installs `chemscientistbench`. To use its commands in the current shell:

```bash
source chemistry_toolbox/scripts/activate_toolbox_env.sh
csb-eval --help
```

| Command | Purpose |
|---|---|
| `csb` | Start the local web interface and API. |
| `csb-eval` | Run, inspect or resume evaluations. For the 40 paired tasks, use the [main launcher](run.md). |
| `csb-mcp-server`, `csb-mcp-install` | Start the MCP server or register it with an agent CLI. |
| `csb-tool`, `csb-software` | Inspect the tool catalog or manage scientific software. |

## Cache layout

Git ignores `.cache/`. It holds installed environments, software, model weights and reusable downloads. Use the table below to identify what you need to keep for evaluation and recovery.

| Under `.cache/` | Contents and lifecycle |
|---|---|
| `envs/` | Three installed Conda prefixes. Keep in place; rebuild from the locks if the project moves. |
| `harness/` | Three installed clients. Restore with `bash scripts/_support/install_harnesses.sh`. |
| `software/` | [Managed software tree](../chemistry_toolbox/software_management/README.md): `installations/`, `shared/` (gVisor, MPI, scientific data), `state/`, `receipts/` and internal archives. Preserve it. |
| `packages/` | The six private installation inputs. Back them up separately. **Do not** put them in `software/packages/`. |
| `models/` | `all-MiniLM-L6-v2/{model.onnx,tokenizer.json}`. Restore with the [model command](software.md). |
| `runtime/` | Semantic indexes, CLI state, `build-*.log` and `verification.json`. |
| `downloads/` | Conda, pip, npm and source downloads. Reusable for rebuilds. Clean only unused packages with the relevant package manager when idle. |
| `tmp/` | Recreated for installs, jobs and checks. May contain MPI sessions, locks and `.csb_recovery/` data. Clean only after processes exit and recovery is no longer needed. |
| `*.sock` | Process communication sockets, not installation inputs. Never remove a live socket. |

The optional pipeline separately uses `data_pipeline/.envs/`, `third_party/` and `.model_cache/` **under that directory**. The task check uses a uv-managed environment and writes summaries to `.cache/runtime/checks/`. [Custom environment and software roots](../scripts/environment/README.md) must be consistent at install and run time.

## Troubleshooting

| Symptom | Check |
|---|---|
| Build failed or slow | Inspect `.cache/runtime/build-<name>.log`. OpenMolcas downloads Libxc from GitLab. Correct the prerequisite and retry setup. For prefix mismatches use the [targeted rebuild](#reproducing-the-three-environments). |
| Sandbox fails | Check `unshare`, `ip`, `taskset` and host support for gVisor. The task check does not start the sandbox. |
| Missing chemistry program | Inspect `verification.json` and [required bundles](../scripts/environment/NATIVE.md); query `list_software` with `available_only=true`. |
| API errors | Verify base URL, model ID, client protocol and quota independently for research and grading. Preserve the run for recovery. |

<details>
<summary>Repeat installation checks without reinstalling</summary>

The last command checks the **full** resource set, including archive and per-variant hashes. Skip it on public-only installations.

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
"$PY" chemistry_toolbox/scripts/verify_toolbox.py --smoke --no-write
"$PY" chemistry_toolbox/scripts/configure_toolbox_resources.py --verify-only --no-write
```

</details>
