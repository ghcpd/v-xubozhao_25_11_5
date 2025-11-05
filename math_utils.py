
"""
Math Utility Functions
"""

def add(a, b):
    """
    Adds two numbers and returns the result as a float.

    Parameters:
        a (int|float|str): first number or a numeric string.
        b (int|float|str): second number or a numeric string.
    Returns:
        float: the sum of both numbers as float.

    Raises:
        ValueError: if either argument cannot be converted to a float.
    """
    try:
        return float(a) + float(b)
    except (TypeError, ValueError):
        raise ValueError("Both arguments must be numbers or numeric strings")


def divide(a, b):
    """
    Divides two numbers and returns the quotient as a float.

    Parameters:
        a (int|float|str): dividend
        b (int|float|str): divisor
    Returns:
        float: the quotient of the division.

    Raises:
        ValueError: if divisor is zero or if arguments are not numeric.
    """
    try:
        numerator = float(a)
        denominator = float(b)
    except (TypeError, ValueError):
        raise ValueError("Both arguments must be numbers or numeric strings")

    if denominator == 0:
        raise ValueError("Division by zero not allowed")
    return numerator / denominator
