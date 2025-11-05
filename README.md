# Math Utils Library

This is a small math utility library.

## Functions

### add(a: int|float|str, b: int|float|str) -> float
Adds two numbers and returns **a float**.  
Example:
```python
from math_utils import add
print(add(2, "3"))  # 5.0
```

### divide(a: int|float|str, b: int|float|str) -> float
Divides two numbers and returns **a float**.  
Example:
```python
from math_utils import divide
print(divide(5, 2))  # 2.5
print(divide("10", "2"))  # 5.0
```

## Running tests

Install dependencies (or use the provided `setup.sh`), then run `run_tests.sh` to run the test suite and produce a coverage report (coverage.txt).
