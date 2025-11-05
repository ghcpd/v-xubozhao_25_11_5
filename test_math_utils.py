import pytest
import math
from math_utils import add, divide


def test_add_integers():
    assert add(2, 3) == 5.0


def test_add_floats_and_strings():
    assert add("2.5", 1.5) == 4.0
    assert add("-1", "1") == 0.0


def test_add_invalid():
    with pytest.raises(TypeError):
        add("not a number", 1)


def test_divide_basic():
    assert divide(6, 3) == 2.0
    assert math.isclose(divide(5, 2), 2.5)


def test_divide_with_floats():
    assert divide("7.5", "2.5") == 3.0


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_divide_invalid_inputs():
    with pytest.raises(TypeError):
        divide("abc", 1)


def test_roundtrip_random():
    # dynamically generate test data
    import random

    for _ in range(50):
        a = random.uniform(-1000, 1000)
        b = random.uniform(0.1, 1000)
        assert math.isclose(divide(add(a, 0), b), a / b)
