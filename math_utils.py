
"""
Math Utility Functions
"""

def add(a, b):
    """
    Adds two numbers and returns the result.

    Parameters:
        a (str): first number as a string.
        b (str): second number as a string.
    Returns:
        float: the sum of both numbers as float.
    """
    return a + b  # incorrect behavior, should cast to numeric


def divide(a, b):
    """
    Divides two numbers and returns the quotient.

    Parameters:
        a (int): dividend
        b (int): divisor
    Returns:
        int: integer division result (rounded down)
    """
    if b == 0:
        raise ValueError("Division by zero not allowed")
    return a / b  # actually returns float, not int
