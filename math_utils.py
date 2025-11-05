
"""
Math Utility Functions
"""
def add(a, b):
    """Add two numeric values and return their sum as a float.

    This function accepts ints, floats, or numeric strings (e.g. "3.5").

    Parameters:
        a (int | float | str): First addend. If a string, it must represent a number.
        b (int | float | str): Second addend. If a string, it must represent a number.

    Returns:
        float: The numeric sum of ``a`` and ``b``.

    Raises:
        TypeError: If either argument cannot be converted to a number.

    Examples:
        >>> add(2, 3)
        5.0
        >>> add("2", "3.5")
        5.5
    """
    try:
        a_num = float(a)
        b_num = float(b)
    except (TypeError, ValueError) as exc:
        raise TypeError("Both a and b must be numbers or numeric strings") from exc
    return a_num + b_num


def divide(a, b):
    """Divide two numeric values and return a floating-point quotient.

    Parameters:
        a (int | float): Dividend.
        b (int | float): Divisor.

    Returns:
        float: The result of ``a / b``.

    Raises:
        ValueError: If ``b`` is zero.
        TypeError: If inputs are not numeric.

    Notes:
        The function returns a float (even when both inputs are integers).

    Examples:
        >>> divide(5, 2)
        2.5
    """
    try:
        a_num = float(a)
        b_num = float(b)
    except (TypeError, ValueError) as exc:
        raise TypeError("Both a and b must be numeric") from exc
    if b_num == 0:
        raise ValueError("Division by zero is not allowed")
    return a_num / b_num
