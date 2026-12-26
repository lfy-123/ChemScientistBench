#!/usr/bin/env bash
# Only the standalone ORCA driver is used; install the reviewed source plus local patch.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
target="${RESEARCHCHEMBENCH_SOFTWARE_ROOT:-$root/.cache/software}/installations/pyfrag/2019"
[[ -x "$target/bin/pyfrag-orca" ]] && exit 0
mkdir -p "$(dirname "$target")"
stage="$(mktemp -d "$target.XXXXXX")"
trap 'rm -rf "$stage"' EXIT
file=host/standalone/orca/pyfrag.py
mkdir -p "$stage/bin" "$stage/source/host/standalone/orca"
curl -fsSL --retry 3 "https://raw.githubusercontent.com/TheoChem-VU/PyFrag/af2a122d7676ee1578ac895ac4f076fdecaccdf5/$file" -o "$stage/source/$file"
echo "ea0da24b14f1abd67cd4f566273982915c1bcbab05283200bc0f0d64c295b4cc  $stage/source/$file" | sha256sum -c -
patch -s -d "$stage/source" -p1 < "$root/chemistry_toolbox/patches/pyfrag-v1.0.0-python3-orca6.patch"
cat > "$stage/bin/pyfrag-orca" <<'SH'
#!/usr/bin/env bash
exec "${CHEMGRAPH_PYFRAG_PYTHON:-python3}" "$(dirname "$0")/../source/host/standalone/orca/pyfrag.py" "$@"
SH
chmod +x "$stage/bin/pyfrag-orca"
mv -T "$stage" "$target"
