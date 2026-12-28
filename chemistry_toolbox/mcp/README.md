# Chemistry toolbox MCP server

The [MCP catalog](TOOL_CATALOG.md) lists the tools available to an agent. Every task has access to the same catalog. Installed backends depend on the [software profile](../../docs/software.md).

## Execution options

- **Predefined actions.** Follow the [catalog’s selection policy](TOOL_CATALOG.md#predefined-actions). Specify `backend_id` for `agent_backend_required`. Actions marked `fixed_source` or `internal_deterministic` use a fixed provider.
- **Native commands.** The agent supplies arguments and input files for a supported executable. Commands run without a shell.
- **Python programs.** The agent writes a script and chooses a chemistry runtime.

Native commands and Python jobs run asynchronously. The server records job status, logs, resource use and output hashes.

## Implementation

- [Action and backend definitions](../src/) describe the operations and their inputs.
- [Runtime profiles](../config/mcp_profiles.yaml) isolate dependencies.
- [Native invocation guides](../config/native_software_guides.yaml) specify command syntax, input files and output formats.

## Check the installation

Run from the repository root:

```bash
.cache/envs/general-modern-openmpi5/bin/python -m chemistry_toolbox.mcp.tool_manager validate
.cache/envs/general-modern-openmpi5/bin/python -m chemistry_toolbox.mcp.tool_manager missing
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/check_mcp_tools.py --smoke
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/verify_toolbox.py --smoke
```

To export a local catalog including availability, run:

```bash
.cache/envs/general-modern-openmpi5/bin/python -m chemistry_toolbox.mcp.tool_manager catalog --output .cache/local-tool-catalog.md
```

## Extend the toolbox

To add a new action, define or revise an `ActionSpec`, define a
`BackendSpec`, implement the backend-local handler, assign the backend to exactly
one runtime, and add a conformance test. A paper-specific or uncommon operation
does not require a new Action: use a reviewed native command or an Agent-authored
program. New executable software must have a BackendSpec executable plus a
reviewed invocation guide; do not add a software-named workflow or hidden recipe.
