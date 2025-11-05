#!/usr/bin/env bash
set -euo pipefail

# activate venv if present
if [ -f ".venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
fi

# run pytest with coverage (use python -m to ensure correct environment)
python -m coverage run -m pytest -q
python -m coverage report -m > coverage.txt
python -m coverage html -d htmlcov

# print summary
cat coverage.txt

# Also dump a short log
python -m pytest -q | tee test_results.log

echo "Coverage report written to coverage.txt and htmlcov/"