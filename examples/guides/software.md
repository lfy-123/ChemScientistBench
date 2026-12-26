# Software and weights

[ChemScientistBench](../../README.md) · [简体中文](software_zh.md)

[Environment](setup.md) · **Software and weights** · [Run evaluations](run.md) · [Grading and replication](grading.md) · [Repository map](architecture.md)

## Choose a software profile

**Public components** — no credentials or private inputs required. Start with an empty `.cache/packages/`. The installer will also use any inputs you have already staged.

```bash
bash scripts/setup.sh
```

**Complete inventory** — first obtain ORCA 6.1.1, Gaussian 16 C.01, VASP 6.3.2 and potentials, and the Multiwfn 2026.7.15 Linux noGUI ZIP. Follow the [vendor links, build instructions and copy commands](../../scripts/environment/NATIVE.md#full-setup-prepare-six-inputs). Keep all six inputs private:

```text
.cache/packages/
├── orca/
├── orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run
├── gaussian/install/g16/
├── vasp/
├── potpaw54.zip
└── Multiwfn_2026.7.15_bin_Linux_noGUI.zip
```

Use the whole ORCA installation **and** the original installer. Gaussian needs `g16` and `formchk`; VASP needs `bin/{vasp_std,vasp_ncl}` and `testsuite/POTCARS/POTCAR.Si`. The installer does not accept licenses or fetch restricted files for you.

```bash
bash scripts/setup.sh --full
```

You can start with `--full` or add the inputs after a public installation. Matching environments are reused. The [installer](../../scripts/setup.sh) replays three environment locks, installs gVisor and three agent CLIs, builds native software, downloads MiniLM, builds search indexes and tests the installation. See [component sources](#component-sources) and [manual setup](setup.md#reproducing-the-three-environments).

## Verify the installation

```bash
bash scripts/run_main40.sh --dry-run
```

Check **both** the installer and the task preflight:

| Check | Expected result |
|---|---|
| `scripts/setup.sh` | `Setup passed`, both MCP discovery modes and seven sample calculations. Inspect `.cache/runtime/verification.json`. |
| Public installation | Check which backends are available locally. Operations that require Gaussian, Multiwfn, ORCA or VASP need the corresponding private inputs. |
| `--full` | **48/48** backend probes and **8/8** registered resources. |
| Task preflight | **80** ready entries. No model or judge calls. |

Automated grading also requires [Linux Landlock](../../evaluation/scoring/sandbox.py). Check it in a disposable Python process; expect `Landlock OK`. A blocked syscall requires a compatible host or a research-only run (`--no-score`).

```bash
.cache/envs/general-modern-openmpi5/bin/python -c \
  'from evaluation.scoring.sandbox import restrict; restrict([], []); print("Landlock OK")'
```

These probes do not cover every method. Record the actual software availability when comparing runs; the catalog alone does not guarantee a backend is installed.

## Component sources

| Component | How it is obtained | Used for |
|---|---|---|
| [Public builds and scientific data](../../scripts/environment/NATIVE.md#automatic-components) | `setup.sh` builds or installs AutoMeKin, BAGEL, Critic2, OpenMolcas, Open MPI 4.1.8, patched KinBot and PyFrag. GPAW setups and NWChem basis data come from the environments. | Native calculations and data |
| [Operator inputs](../../scripts/environment/NATIVE.md#full-setup-prepare-six-inputs) | Obtain authorized copies, stage them in `.cache/packages/` and use `--full`. | ORCA, Gaussian, VASP and potentials, Multiwfn |
| [MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) | [Installer](../../chemistry_toolbox/scripts/cache_minilm_model.py) fetches the quantized AVX2 ONNX model and tokenizer, checks SHA-256, then indexes actions and manuals. | CPU semantic retrieval |
| OpenFF NAGL | `openff-nagl-models` 2025.9.0 is in the [molecular lock](../../scripts/environment/molecular-simulation-openff/linux-64.explicit.txt). | Molecular charge assignment |
| Research and judge models | Supply model IDs, API endpoints and credentials. The installer does not download LLM weights. | Inference and grading |
| MinerU | [Pipeline setup](../../data_pipeline/README.md) downloads parser weights only when building tasks. | Optional document parsing |

**Counting tools.** The 53 families include native programs and analysis tools. The 48 backend probes and [8 registered resources](../../chemistry_toolbox/config/toolbox_resources.json) count different things. No CSD database is bundled; use authorized local CIFs where applicable. PubChem requires network access. The sandbox does not give the agent general web search.

To restore just MiniLM and rebuild its indexes after installing the general environment:

```bash
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/cache_minilm_model.py
```

## External agent CLIs

The installer uses [npm locks](../../scripts/environment/harnesses/) for the first two clients and verifies the Antigravity archive by SHA-256. No client binaries are distributed. Grading uses Codex CLI 0.165.0. `--effort` controls Codex, Claude Code and Antigravity.

| `RCB_AGENT` | Harness | Version | Research endpoint |
|---|---|---|---|
| `codex` | Codex CLI | 0.165.0 | Responses API |
| `claude` | Claude Code | 2.1.312 | Anthropic Messages |
| `antigravity` | Antigravity CLI (`agy`) | 1.5.0 | Gemini-compatible endpoint |

All Gemini models in the paper ran through Antigravity CLI 1.5.0 (`RCB_AGENT=antigravity`).

Use a base URL, not a method such as `/messages` or `:generateContent`. The launcher keeps the Codex base path and strips a trailing `/v1` for Claude Code and Antigravity.

<details>
<summary>Install or verify just the clients</summary>

```bash
bash scripts/_support/install_harnesses.sh
.cache/harness/codex-0.165.0/node_modules/.bin/codex --version
.cache/harness/claude-2.1.312/node_modules/.bin/claude --version
.cache/harness/antigravity-1.5.0/bin/agy --version
```

</details>
