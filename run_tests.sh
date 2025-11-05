#!/bin/bash
# Run tests script for Math Utils
# Executes the test suite and generates coverage report

set -e

echo "=========================================="
echo "Math Utils - Test Suite"
echo "=========================================="
echo ""

# Check if pytest is installed
if ! python -m pytest --version &> /dev/null; then
    echo "ERROR: pytest is not installed"
    echo "Please run setup.sh first"
    exit 1
fi

echo "Running test suite with coverage..."
echo ""

# Run pytest with coverage
python -m pytest test_math_utils.py -v --tb=short --cov=math_utils --cov-report=term-missing --cov-report=html --cov-report=xml

# Generate text coverage report
echo ""
echo "=========================================="
echo "Generating coverage report..."
echo "=========================================="
echo ""

python -m pytest test_math_utils.py --cov=math_utils --cov-report=term-missing > coverage.txt 2>&1

echo "✓ Coverage report generated: coverage.txt"
echo "✓ HTML coverage report generated: htmlcov/index.html"
echo ""

# Display summary
echo "=========================================="
echo "Test Suite Complete!"
echo "=========================================="
echo ""
echo "Coverage Report:"
tail -20 coverage.txt
echo ""
echo "To view detailed HTML coverage report:"
echo "  Open: htmlcov/index.html"
echo ""
