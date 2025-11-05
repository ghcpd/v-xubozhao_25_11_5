
"""
Math Utility Functions
"""

def add(a, b):
    """
    Add two numeric values and return the result as a float.

    This function accepts int, float, and numeric strings (including
    strings with leading/trailing whitespace). It will convert inputs to
    float and return their sum as a float. If conversion to float fails,
    a TypeError is raised.

    Parameters:
        a (int | float | str): first addend; if a string it should represent
            a numeric value (e.g. "2" or "3.5").
        b (int | float | str): second addend; same rules as `a`.

    Returns:
        float: the sum of both numbers converted to float.
    """
    # Allow numbers and numeric strings; raise TypeError for others
    try:
        a_num = float(a)
        b_num = float(b)
    except (TypeError, ValueError):
        raise TypeError("Both a and b must be numbers or numeric strings")
    return a_num + b_num


def divide(a, b):
    """
    Divide two numbers and return a floating-point quotient.

    Parameters:
        a (int | float): dividend
        b (int | float): divisor; must not be zero

    Returns:
        float: floating point result of a / b

    Raises:
        ValueError: If `b` is zero.
    """
    try:
        a_num = float(a)
        b_num = float(b)
    except (TypeError, ValueError):
        raise TypeError("Both a and b must be numbers")

    if b_num == 0:
        raise ValueError("Division by zero not allowed")
    return a_num / b_num
