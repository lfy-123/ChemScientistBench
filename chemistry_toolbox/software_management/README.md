# Chemistry software management

Use [the project installer](../../examples/guides/software.md) for a new checkout.
See [native software and scientific data](../../scripts/environment/NATIVE.md)
for exact input names, licence requirements and build recipes.

```bash
bash scripts/setup.sh                 # public components
# After staging the operator inputs:
bash scripts/setup.sh --full
```

The manager installs into `.cache/software/` by default. Conda environments
live in `.cache/envs/`. The installer reads **operator inputs** from
`.cache/packages/`; the internal `.cache/software/packages/` directory is
managed by the software manager. Do not copy source archives there by hand.

| Under `.cache/software/` | Contents |
|---|---|
| `installations/` | Installed native programs and patched KinBot source |
| `shared/` | gVisor, MPI and scientific data |
| `state/` | Local profiles and application state |
| `staging/`, `receipts/` | Temporary installations and their verification records |
| `packages/`, `sources/`, `build/` | Managed archives and maintenance inputs |
| `documentation/`, `validation/` | Optional offline documentation and checks |

For diagnostics, run from the repository root:

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
"$PY" -m chemistry_toolbox.software_management status
"$PY" -m chemistry_toolbox.software_management verify orca
"$PY" chemistry_toolbox/scripts/configure_toolbox_resources.py --verify-only --no-write
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
```

The [catalog](manifests/catalog.yaml) describes installation layouts. The
[setup selection](../../scripts/_support/install_native.py) is the subset used
by this release. An entrypoint check alone does not establish a successful
calculation. Prepared directories must be relocatable; archive handlers stage
and verify their contents before publishing them. Licence acceptance stays with
the operator. The optional `RESEARCHCHEMBENCH_SOFTWARE_ROOT` must be the same
during setup and evaluation.
