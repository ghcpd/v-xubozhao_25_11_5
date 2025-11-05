#!/usr/bin/env bash
set -euo pipefail
VENV_DIR=.venv
if [ -d "$VENV_DIR" ]; then
    source "$VENV_DIR/bin/activate"
fi

# Run tests with coverage
coverage run -m pytest -q
coverage report -m > coverage.txt
coverage xml -o coverage.xml || true
pytest -q | tee report.log || true
echo "Coverage summary written to coverage.txt"
