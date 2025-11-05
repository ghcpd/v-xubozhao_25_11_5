# Math Utils Library

This is a small math utility library.

## Functions

### add(a: int | float | str, b: int | float | str) -> float
Adds two numbers and returns a float. The function accepts ints, floats, and
numeric strings (strings that parse to numbers). Examples:
```python
from math_utils import add, divide
print(add(2, 3))      # -> 5.0
print(add(2, "3"))  # -> 5.0 (numeric string parsed)
print(add("1.5", 2)) # -> 3.5

print(divide(10, 2))  # -> 5.0
print(divide(7, 2))   # -> 3.5
```

## Setup

Create a python virtual environment and install dependencies (bash):

```bash
./setup.sh
```

## Run tests and coverage

```bash
./run_tests.sh
```

Coverage report will be saved to `coverage.txt` and an HTML report will be under `htmlcov/`.

> Note for Windows users: if pytest errors while loading external plugins (for example a mismatch between pytest-flask and Flask), run pytest via the Python module and disable plugin autoload in PowerShell:
>
> ```powershell
> $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = '1'; 
> python -m pytest -v
> ```
