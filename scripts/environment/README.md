# Installation dependencies

See the [one-command and manual instructions](../../README.md#reproducing-the-three-environments)
and the [dependency index](DEPENDENCIES.md). Both installation paths use the
same three Linux x86-64 environments. The framework and MCP server are installed
in `general-modern-openmpi5`. The `reaction-kinetics` specification creates
`kinetics-legacy`. Keep new installation requirements and lock files in
this directory, grouped by environment or tool.

| Environment or component | Files |
|---|---|
| Framework and general chemistry | [general-modern-openmpi5](general-modern-openmpi5/) |
| Molecular simulation | [molecular-simulation-openff](molecular-simulation-openff/) |
| Reaction kinetics | [reaction-kinetics](reaction-kinetics/) |
| Agent CLI npm manifests and locks | [harnesses](harnesses/) |
| Public software builds and licensed inputs | [Native installation](NATIVE.md), [BAGEL package lock](bagel-linux-64.txt) |
| Host libraries | [system-requirements.txt](system-requirements.txt) |
| Standalone pip lists for partial setups | [Framework](requirements-framework.txt) and [chemistry](requirements-chemistry.txt). Do not install these over the three locked environments. |

| File per environment | Purpose |
|---|---|
| `linux-64.explicit.txt` | Exact Conda package URLs, builds and archive checksums. |
| `requirements.txt` | Pinned pip-only dependencies for that Conda lock. Install with `--no-deps` from the checkout root; `-e .` installs the benchmark. The patched KinBot source is installed separately. |
| `linux-64.pip-freeze.txt` | Expected versions of **all** Python distributions, including those provided by Conda. For comparison only, not a pip input. |
| `environment.yml`, `requirements.in` | Direct dependencies for a new solve, with no guarantee of matching the reference builds. |

[environments.yaml](../../chemistry_toolbox/environment/environments.yaml) maps logical runtimes to prefixes.
[lock-manifest.json](lock-manifest.json) contains SHA-256 checksums and line
counts for the nine replay and comparison files.

The installer and runtime accept `RESEARCHCHEMBENCH_ENV_ROOT` instead of
`.cache/envs` and `RESEARCHCHEMBENCH_SOFTWARE_ROOT` instead of `.cache/software`.
Use the same absolute paths at install and run time. For the manual instructions,
substitute the custom environment root in all prefix paths.

Maintainers: after intentionally changing the reference environments, run
`bash chemistry_toolbox/scripts/capture_environment_locks.sh` from the
repository root. This rewrites the lock files, Python inventories and manifest.
Validate by installing into an empty environment root before publishing.

## Compatibility boundaries

- OpenFF/AmberTools requires NumPy 1.x, so it is separate from the modern
  NumPy 2.x quantum-analysis runtime.
- CREST and xTB use the MPICH-4 reaction/kinetics environment.
- AmberTools 24.8 declares a conflict with the standalone Packmol package.
  Packmol is therefore installed once in the general environment and shared
  with the molecular-dynamics runtime through its configured PATH.
- ACPYPE 2023.10.27 uses Conda's Open Babel and AmberTools in the molecular
  environment. Its pip metadata names `openbabel-wheel`; the installer tests
  the Conda binding and CLI and accepts only that specific packaging warning.
  Do not install a second Open Babel binding over the Conda package.
- OpenFF 2.3 force fields use NAGL charges, so only the molecular environment
  needs PyTorch.
