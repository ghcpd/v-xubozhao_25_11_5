import math
import random
import string
import pytest
from math_utils import add, divide


def random_number_pair():
    """Generate a pair of random numbers for testing."""
    # choose between int and float
    a = random.uniform(-1e6, 1e6)
    b = random.uniform(-1e6, 1e6)
    return a, b


def test_add_with_ints_and_floats():
    assert add(1, 2) == 3.0
    assert math.isclose(add(1.2, 3.4), 4.6)


def test_add_with_numeric_strings():
    assert add("2", "3") == 5.0
    assert add("2.5", 1) == 3.5
    assert add("   3 ", "4") == 7.0  # whitespace is allowed


def test_add_with_invalid_inputs():
    with pytest.raises(TypeError):
        add("one", 2)
    with pytest.raises(TypeError):
        add(None, 2)


def test_add_randomized():
    # dynamic testing: random pairs, ensure conversion to float yields expected
    for _ in range(50):
        a, b = random_number_pair()
        # create a numeric string variant sometimes
        a_in = str(a) if random.choice([True, False]) else a
        b_in = str(b) if random.choice([True, False]) else b
        expected = float(a) + float(b)
        assert math.isclose(add(a_in, b_in), expected)


def test_divide_regular_cases():
    assert divide(10, 2) == 5.0
    assert math.isclose(divide(7, 2), 3.5)
    assert divide(0, 5) == 0.0


def test_divide_negative_and_float():
    assert math.isclose(divide(-9, 3), -3.0)
    assert math.isclose(divide(1.5, 0.5), 3.0)


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(1, 0)
    with pytest.raises(ValueError):
        divide(1.0, 0.0)


def test_divide_invalid_input():
    with pytest.raises(TypeError):
        divide("one", 2)
    with pytest.raises(TypeError):
        divide(1, "two")


def test_divide_randomized():
    # dynamic test: generate many random cases excluding zeros for divisor
    for _ in range(50):
        a, b = random_number_pair()
        if b == 0:
            b = 1.0
        expected = float(a) / float(b)
        assert math.isclose(divide(a, b), expected)
