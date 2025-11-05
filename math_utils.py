
"""
Math Utility Functions
"""

def add(a, b):
    """
    Adds two numbers and returns the result.

    Parameters:
        a (int or float): first number.
        b (int or float): second number.
    Returns:
        float: the sum of both numbers as float.
    """
    return float(a) + float(b)


def divide(a, b):
    """
    Divides two numbers and returns the quotient.

    Parameters:
        a (int or float): dividend
        b (int or float): divisor
    Returns:
        float: the quotient of a divided by b
    
    Raises:
        ValueError: if b is zero
    """
    if b == 0:
        raise ValueError("Division by zero not allowed")
    return float(a) / float(b)
