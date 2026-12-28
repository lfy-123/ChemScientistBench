# Chemistry toolbox

The [MCP server](mcp/README.md) lets agents choose their own methods, software and calculation parameters.

- **Predefined actions:** [browse the catalog](mcp/TOOL_CATALOG.md) to find tools for tasks such as generating conformers or calculating molecular energies.
- **Native commands:** prepare input files and run a supported program. See the [software manuals](native_software_docs/) and [example inputs](examples/native/).
- **Python analysis:** write a script and choose a [chemistry environment](../scripts/environment/README.md) to run it in.

Use `list_software` with `available_only=true` to see which programs are installed locally.

## Directory layout

```text
chemistry_toolbox/
├── src/                        protocol-independent Action and Backend core
├── mcp/                        FastMCP transport and agent integration
├── config/                     versioned runtime, software, and resource manifests
├── environment/                runtime mapping and executable shims
├── software_management/        software installation and verification
├── native_software_docs/       generated, searchable software manuals
├── examples/                   native inputs and usage examples
├── scripts/                    setup, audit, smoke, and report commands
└── patches/                    reviewed upstream compatibility patches
```

## Validate the toolbox

Check the tools and MCP registration against the [public manifest](config/public_toolbox_manifest_v2.json):

```bash
bash chemistry_toolbox/scripts/run_toolbox_tests.sh
```

The default check needs only the framework environment. After installing the
chemistry runtimes, add `--smoke` to exercise local calculations and file collection.

## Local installation

Run
[`bash scripts/setup.sh`](../docs/software.md) from the repository root. The installer uses these paths relative to that root:

- `.cache/software`: installed scientific programs and local documentation
- `.cache/models`: MiniLM tool retrieval weights and tokenizer
- `.cache/envs/general-modern-openmpi5`: framework, development, and audit environment
- `.cache/envs/*`: three chemistry environments, including the framework environment
- `.cache/harness/*`: pinned research and judge CLIs (installed separately from Conda)

See the [environment specifications](../scripts/environment/README.md) and
[software installation guide](software_management/README.md) for setup.
