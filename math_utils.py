"""
Math Utility Functions
"""

from typing import Union

NumberLike = Union[int, float, str]


def _to_float(value: NumberLike) -> float:
    """
    Convert a value to float if possible.

    Parameters:
        value (int|float|str): A numeric value or a string that represents a number.

    Returns:
        float: The converted float value.

    Raises:
        ValueError: If the value cannot be converted to float.
    """
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError(f"Value {value!r} is not a valid number")


def add(a: NumberLike, b: NumberLike) -> float:
    """
    Add two numbers and return the result as a float.

    Parameters:
        a (int|float|str): First addend as a number or numeric string.
        b (int|float|str): Second addend as a number or numeric string.

    Returns:
        float: Sum of the two inputs.

    Examples:
        >>> add(2, 3)
        5.0
        >>> add(2, "3")
        5.0
    """
    a_val = _to_float(a)
    b_val = _to_float(b)
    return a_val + b_val


def divide(a: NumberLike, b: NumberLike) -> float:
    """
    Divide two numbers and return the quotient as a float.

    Parameters:
        a (int|float|str): Dividend as a number or numeric string.
        b (int|float|str): Divisor as a number or numeric string.

    Returns:
        float: Division result as a float.

    Raises:
        ValueError: If divisor is zero or inputs are not numeric.

    Examples:
        >>> divide(5, 2)
        2.5
        >>> divide("10", "2")
        5.0
    """
    a_val = _to_float(a)
    b_val = _to_float(b)

    if b_val == 0:
        raise ValueError("Division by zero not allowed")
    return a_val / b_val
