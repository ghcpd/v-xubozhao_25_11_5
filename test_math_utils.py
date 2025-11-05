import pytest
from math_utils import add, divide


def test_add_integers_returns_float():
    assert add(2, 3) == 5.0


def test_add_numeric_strings():
    assert add("2", "3") == 5.0


def test_add_mixed_types():
    assert add(2, "3.5") == 5.5


def test_add_negative_and_decimal():
    assert add("-1.2", -2.8) == -4.0


def test_add_invalid_input_raises_value_error():
    with pytest.raises(ValueError):
        add("a", 1)


def test_divide_integers_returns_float():
    assert divide(5, 2) == 2.5


def test_divide_numeric_strings():
    assert divide("10", "2") == 5.0


def test_divide_mixed_types():
    assert divide("7.5", 2.5) == 3.0


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_divide_invalid_input_raises_value_error():
    with pytest.raises(ValueError):
        divide("x", 5)


def test_divide_negative_numbers():
    assert divide(-10, 2) == -5.0


def test_add_large_numbers():
    large_sum = add(10**18, 1)
    assert large_sum == float(10**18 + 1)
