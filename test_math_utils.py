import pytest
import math_utils


def test_add_with_ints_and_floats():
    assert math_utils.add(2, 3) == 5.0
    assert math_utils.add(2.5, 1.25) == 3.75


def test_add_with_numeric_strings():
    assert math_utils.add("2", "3") == 5.0
    assert math_utils.add("2.5", 0.5) == 3.0


def test_add_negative_and_large():
    assert math_utils.add(-1, -2) == -3.0
    assert math_utils.add(1e18, 1e18) == 2e18


def test_add_invalid_input():
    with pytest.raises(ValueError):
        math_utils.add('x', 2)


def test_divide_normal_cases():
    assert math_utils.divide(6, 3) == 2.0
    assert math_utils.divide(7, 2) == 3.5
    assert math_utils.divide("9", "3") == 3.0


def test_divide_with_floats_and_negatives():
    assert math_utils.divide(5.5, 2) == 2.75
    assert math_utils.divide(-4, 2) == -2.0


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        math_utils.divide(1, 0)


def test_divide_invalid_input():
    with pytest.raises(ValueError):
        math_utils.divide('x', 1)


# Generate dynamic test data for random numeric strings
import random

def test_add_random_numeric_strings():
    for _ in range(10):
        a = random.uniform(-1000, 1000)
        b = random.uniform(-1000, 1000)
        s_a = str(a)
        s_b = str(b)
        assert math_utils.add(s_a, s_b) == pytest.approx(a + b)
