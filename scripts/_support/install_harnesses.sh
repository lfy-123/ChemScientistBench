#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ "$(node --version)" == "v24.14.0" ]] || {
  echo "Node.js 24.14.0 is required (current: $(node --version))." >&2
  exit 2
}

for name in codex-0.165.0 claude-2.1.312; do
  target="$ROOT/.cache/harness/$name"
  if [[ -x "$target/node_modules/.bin/${name%%-*}" ]] && cmp -s "$ROOT/scripts/environment/harnesses/$name/package-lock.json" "$target/package-lock.json"; then
    continue
  fi
  mkdir -p "$target"
  cp "$ROOT/scripts/environment/harnesses/$name/package.json" \
    "$ROOT/scripts/environment/harnesses/$name/package-lock.json" "$target/"
  npm ci --no-audit --no-fund --prefix "$target"
done

RCB_ROOT="$ROOT" python3 "$ROOT/scripts/_support/install_antigravity_cli.py" "$ROOT"
