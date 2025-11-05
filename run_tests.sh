#!/usr/bin/env bash
set -euo pipefail

# Activate venv if exists, otherwise set up a new one
if [ -d "venv" ]; then
    # shellcheck source=/dev/null
    source venv/bin/activate
else
    python -m venv venv
    # shellcheck source=/dev/null
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
fi

# Run tests with coverage
coverage run -m pytest -q 2>&1 | tee pytest_output.txt
coverage report -m > coverage.txt

# Print a short summary
echo "Tests finished. Coverage summary:"
cat coverage.txt

echo "Detailed pytest output saved to pytest_output.txt"