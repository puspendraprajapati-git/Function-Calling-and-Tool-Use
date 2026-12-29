
def add(a: float, b: float):
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float):
    """Subtract the second number from the first."""
    return a - b


def multiply(a: float, b: float):
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float):
    """Divide the first number by the second."""

    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


def power(a: float, b: float):
    """Calculate a raised to the power of b."""

    return a ** b
