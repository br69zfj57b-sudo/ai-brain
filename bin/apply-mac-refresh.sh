#!/usr/bin/env bash
# Run on the box: safely apply a Mac refresh archive to the copied sources, then sync.
set -euo pipefail
SELF="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$SELF/.." && pwd)"
export PYTHONPATH="$ROOT"
exec python3 -m brain.mac_apply "$@"
