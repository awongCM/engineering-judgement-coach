#!/usr/bin/env bash
# Sync canonical Coach skill into the Claude directory plugin package.
# Canonical source: .agents/skills/engineering-judgement-coach/
# Claude package:   plugins/engineering-judgement-coach/skills/...
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/.agents/skills/engineering-judgement-coach/"
DST="$ROOT/plugins/engineering-judgement-coach/skills/engineering-judgement-coach/"

if [[ ! -d "$SRC" ]]; then
  echo "Missing canonical skill at $SRC" >&2
  exit 1
fi

mkdir -p "$DST"
rsync -a --delete "$SRC" "$DST"

if find "$DST" -type l | grep -q .; then
  echo "Refusing to leave symlinks in Claude plugin package:" >&2
  find "$DST" -type l >&2
  exit 1
fi

echo "Synced $SRC -> $DST"
