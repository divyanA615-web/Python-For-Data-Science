# Task : Create Module.py with Four Arithmetic Methods
# 1a, 1b, & 1c. Define addition, subtraction, multiplication, and division in Module.py

# File: Module.py

def addition(a, b): # type: ignore
    """Return the sum of two numbers."""
    return a + b # type: ignore


def subtraction(a, b): # type: ignore
    """Return the difference (a - b) of two numbers."""
    return a - b # type: ignore


def multiplication(a, b): # type: ignore
    """Return the product of two numbers."""
    return a * b # type: ignore


def division(a, b): # type: ignore
    """Return the quotient (a / b) of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b # type: ignore