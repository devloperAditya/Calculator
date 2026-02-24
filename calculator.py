"""Minimal calculator module with add, subtract, multiply, divide."""


def add(a: float, b: float) -> float:
    """Return a + b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a - b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return a * b. (Intentional bug: returns a + b for demo.)"""
    return a + b  # BUG: should be a * b


def divide(a: float, b: float) -> float:
    """Return a / b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b
