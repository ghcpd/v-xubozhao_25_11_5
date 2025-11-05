# Math Utils Library

This is a small math utility library.

## Functions

### add(a: int or float, b: int or float) -> float
Adds two numbers and returns the sum as a float.  
Example:
```python
from math_utils import add
print(add(2, 3))      # returns 5.0
print(add(2.5, 1.5))  # returns 4.0
```

### divide(a: int or float, b: int or float) -> float
Divides two numbers and returns the quotient as a float.  
Raises `ValueError` if the divisor is zero.  
Example:
```python
from math_utils import divide
print(divide(10, 2))   # returns 5.0
print(divide(7, 2))    # returns 3.5
print(divide(1, 0))    # raises ValueError
