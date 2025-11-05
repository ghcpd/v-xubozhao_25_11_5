#!/usr/bin/env bash
set -euo pipefail
# Prevent setuptools-entrypoint pytest plugins from auto loading (fixes pytest-flask/Flask mismatches)
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
# Run tests with coverage and write a summarized coverage report and full pytest output
python -m pytest --maxfail=1 -q --disable-warnings --cov=math_utils --cov-report=term > test_output.log
python -m pytest --maxfail=1 -q --disable-warnings --cov=math_utils --cov-report=term | tee coverage.txt
# Also produce a machine-readable xml report
python -m pytest --maxfail=1 -q --disable-warnings --junitxml=report.xml || true

echo "Test output logged to test_output.log"
echo "Coverage summary saved to coverage.txt"
# Create a final readable report
cat test_output.log > report.log
echo "Final report saved to report.log"
