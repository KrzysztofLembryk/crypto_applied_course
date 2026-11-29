#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p corpuses

if [[ -x "venv/bin/python" ]]; then
    PYTHON="venv/bin/python"
else
    PYTHON="python3"
fi

echo "=== Vigenère ==="
"$PYTHON" vigenere_break.py

echo "=== Hill climbing ==="
"$PYTHON" hill_climb.py