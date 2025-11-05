#!/usr/bin/env bash
# Create a virtualenv and install required packages
set -euo pipefail
PYTHON=${PYTHON:-python3}
VENV_DIR=.venv
if [ ! -d "$VENV_DIR" ]; then
    $PYTHON -m venv "$VENV_DIR"
fi
source "$VENV_DIR/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt
echo "Environment ready (virtualenv: $VENV_DIR)"
