# ChemScientistBench three-layer chemistry toolbox

Agents can run calculations through the [MCP server](mcp/README.md) in three ways:

1. 81 predefined Scientific/Data Actions for validated common operations;
2. reviewed software-native commands for Agent-authored input decks when no Action fits;
3. Agent-authored Python programs in explicitly selected chemistry runtimes.

No layer selects a workflow, software, method, or scientific parameter for the
Agent, and there is no automatic fallback. The [public manifest](config/public_toolbox_manifest_v2.json)
lists 53 software/tool families. The MCP inventory distinguishes these entries
from locally available ones (`available_only=true`). See the [tool catalog](mcp/TOOL_CATALOG.md).

## Directory layout

```text
chemistry_toolbox/
├── src/                        protocol-independent Action and Backend core
├── mcp/                        FastMCP transport and Agent integration
├── config/                     versioned runtime, software, and resource manifests
├── environment/                runtime mapping and executable shims
├── software_management/        software installation and verification
├── native_software_docs/       generated, Agent-searchable native software manuals
├── examples/                   native inputs and usage examples
├── scripts/                    setup, audit, smoke, and report commands
└── patches/                    reviewed upstream compatibility patches
```

## Validate the toolbox

Check the 81 Action IDs, 53 software families, and MCP registration against the release manifest and server specifications:

```bash
bash chemistry_toolbox/scripts/run_toolbox_tests.sh
```

`config/native_software_guides.yaml` is the versioned, machine-readable source
for exact native command syntax, input mode, required files, output behavior,
and examples. It is validated against BackendSpec executables and explicitly
configured runtime-only commands.

The default check needs only the framework environment. After installing the
chemistry runtimes, add `--smoke` to exercise local calculations and file collection.

## Local installation

Run
[`bash scripts/setup.sh`](../examples/guides/software.md) from the repository root. The installer uses these paths relative to that root:

- `.cache/software`: installed scientific programs and local documentation
- `.cache/models`: MiniLM tool retrieval weights and tokenizer
- `.cache/envs/general-modern-openmpi5`: framework, development, and audit environment
- `.cache/envs/*`: three chemistry environments, including the framework environment
- `.cache/harness/*`: pinned research and judge CLIs (installed separately from Conda)

See the [environment specifications](../scripts/environment/README.md) and
[software installation guide](software_management/README.md) for setup.
