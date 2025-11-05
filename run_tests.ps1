# Run tests script for Math Utils (PowerShell version)
# Executes the test suite and generates coverage report

param()

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Math Utils - Test Suite" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check if pytest is installed
$pytest_check = & python -m pytest --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: pytest is not installed" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first" -ForegroundColor Red
    exit 1
}

Write-Host "Running test suite with coverage..." -ForegroundColor Green
Write-Host ""

# Run pytest with coverage
& python -m pytest test_math_utils.py -v --tb=short --cov=math_utils --cov-report=term-missing --cov-report=html --cov-report=xml

# Generate text coverage report
Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Generating coverage report..." -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

& python -m pytest test_math_utils.py --cov=math_utils --cov-report=term-missing | Out-File coverage.txt

Write-Host "✓ Coverage report generated: coverage.txt" -ForegroundColor Green
Write-Host "✓ HTML coverage report generated: htmlcov/index.html" -ForegroundColor Green
Write-Host ""

# Display summary
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Test Suite Complete!" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Coverage Report:" -ForegroundColor Green
Get-Content coverage.txt | Select-Object -Last 20
Write-Host ""

Write-Host "To view detailed HTML coverage report:" -ForegroundColor Yellow
Write-Host "  Open: htmlcov/index.html" -ForegroundColor Yellow
Write-Host ""
