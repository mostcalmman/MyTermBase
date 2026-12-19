#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
if command -v python3 >/dev/null 2>&1 && python3 -V >/dev/null 2>&1; then
    exec python3 merge.py "$@"
fi
exec python merge.py "$@"
