# Math Utils Library

This is a small math utility library.

## Functions

### add(a: int|float|str, b: int|float|str) -> float
Adds two numbers and returns a float. Numeric strings are accepted and converted.
Example:
```python
from math_utils import add, divide
print(add(2, "3"))  # 5.0
print(add("2.5", 0.5))  # 3.0
print(divide(7, 2))  # 3.5
print(divide("9", "3"))  # 3.0
```
