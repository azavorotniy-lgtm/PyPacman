#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

PYTHON="${PYTHON:-python3.12}"

if ! command -v "$PYTHON" >/dev/null 2>&1; then
  echo "Error: $PYTHON not found. Install Python 3.12 first." >&2
  exit 1
fi

if ! "$PYTHON" -m venv --help >/dev/null 2>&1; then
  echo "Error: python3.12-venv is required (e.g. apt install python3.12-venv)." >&2
  exit 1
fi

"$PYTHON" -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

echo "Python $("$PYTHON" --version) virtual environment ready."
echo "Pygame $($(.venv/bin/python -c 'import pygame; print(pygame.version.ver)'))"
echo "Interpreter: $(pwd)/.venv/bin/python"
