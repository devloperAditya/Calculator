"""Pytest tests for calculator module."""

import pytest

from calculator import add, subtract, multiply, divide


def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 1) == -1


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(0, 100) == 0


def test_divide():
    assert divide(6, 2) == 3.0
    assert divide(1, 2) == 0.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1, 0)
