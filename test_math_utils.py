"""
Comprehensive test suite for math_utils module.
Tests all functions with edge cases and invalid inputs.
"""

import pytest
from math_utils import add, divide


class TestAdd:
    """Test suite for add function."""

    def test_add_positive_integers(self):
        """Test adding two positive integers."""
        assert add(2, 3) == 5.0
        assert add(10, 20) == 30.0

    def test_add_negative_integers(self):
        """Test adding negative integers."""
        assert add(-2, -3) == -5.0
        assert add(-10, 5) == -5.0

    def test_add_floats(self):
        """Test adding floating point numbers."""
        assert add(2.5, 3.5) == 6.0
        assert add(1.1, 2.2) == pytest.approx(3.3)

    def test_add_mixed_types(self):
        """Test adding mixed integer and float types."""
        assert add(2, 3.5) == 5.5
        assert add(1.5, 2) == 3.5

    def test_add_string_numbers(self):
        """Test adding string representations of numbers."""
        assert add("2", "3") == 5.0
        assert add("1.5", "2.5") == 4.0

    def test_add_zero(self):
        """Test adding with zero."""
        assert add(0, 5) == 5.0
        assert add(0, 0) == 0.0
        assert add(-5, 0) == -5.0

    def test_add_large_numbers(self):
        """Test adding large numbers."""
        assert add(1000000, 2000000) == 3000000.0

    def test_add_returns_float(self):
        """Test that add always returns a float."""
        result = add(2, 3)
        assert isinstance(result, float)

    def test_add_invalid_string_raises_error(self):
        """Test that invalid strings raise ValueError."""
        with pytest.raises(ValueError):
            add("abc", "3")

    def test_add_none_raises_error(self):
        """Test that None input raises TypeError."""
        with pytest.raises(TypeError):
            add(None, 5)


class TestDivide:
    """Test suite for divide function."""

    def test_divide_positive_integers(self):
        """Test dividing two positive integers."""
        assert divide(10, 2) == 5.0
        assert divide(20, 4) == 5.0

    def test_divide_negative_numbers(self):
        """Test dividing with negative numbers."""
        assert divide(-10, 2) == -5.0
        assert divide(10, -2) == -5.0
        assert divide(-10, -2) == 5.0

    def test_divide_floats(self):
        """Test dividing floating point numbers."""
        assert divide(7.5, 2.5) == 3.0
        assert divide(3.3, 1.1) == pytest.approx(3.0)

    def test_divide_mixed_types(self):
        """Test dividing mixed integer and float types."""
        assert divide(7, 2.0) == 3.5
        assert divide(10.0, 4) == 2.5

    def test_divide_string_numbers(self):
        """Test dividing string representations of numbers."""
        assert divide("10", "2") == 5.0
        assert divide("7", "2") == 3.5

    def test_divide_by_zero_raises_error(self):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Division by zero not allowed"):
            divide(10, 0)

    def test_divide_zero_by_number(self):
        """Test dividing zero by a number."""
        assert divide(0, 5) == 0.0

    def test_divide_returns_float(self):
        """Test that divide always returns a float."""
        result = divide(10, 2)
        assert isinstance(result, float)

    def test_divide_fractional_result(self):
        """Test division with fractional results."""
        assert divide(7, 2) == 3.5
        assert divide(1, 3) == pytest.approx(0.333333, rel=1e-5)

    def test_divide_very_small_result(self):
        """Test division resulting in very small numbers."""
        result = divide(1, 1000000)
        assert result == pytest.approx(0.000001)

    def test_divide_invalid_string_raises_error(self):
        """Test that invalid strings raise ValueError."""
        with pytest.raises(ValueError):
            divide("abc", "2")

    def test_divide_none_raises_error(self):
        """Test that None input raises TypeError."""
        with pytest.raises(TypeError):
            divide(None, 5)


class TestIntegration:
    """Integration tests combining multiple functions."""

    def test_add_then_divide(self):
        """Test adding two numbers then dividing the result."""
        sum_result = add(10, 20)
        division_result = divide(sum_result, 2)
        assert division_result == 15.0

    def test_divide_then_add(self):
        """Test dividing then adding the result."""
        division_result = divide(10, 2)
        add_result = add(division_result, 5)
        assert add_result == 10.0


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
