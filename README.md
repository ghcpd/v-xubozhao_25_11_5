# Math Utils Library

This is a small math utility library.

## Functions

### add(a: int, b: int) -> float
Adds two numbers and returns **a float**.  
Example:
```python
from math_utils import add, divide
print(add(2, "3"))   # -> 5.0
print(add("2.5", 1.5))  # -> 4.0
print(divide(5, 2))    # -> 2.5

The function accepts ints, floats, or numeric strings and returns the numeric sum as a float.

## Installation

Use the provided `setup.sh` to create a virtual environment and install dependencies from `requirements.txt`.

## Running tests

Run `bash run_tests.sh` to install dependencies (if needed), run the test suite, and produce a coverage report in `coverage.txt`.
