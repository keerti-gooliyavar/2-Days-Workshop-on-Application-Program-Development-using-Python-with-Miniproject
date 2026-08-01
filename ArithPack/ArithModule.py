# ArithModule provides basic arithmetic functions.


def sum(a, b):
    """Return the sum of a and b."""
    return a + b


def sub(a, b):
    """Return the difference of a and b (a - b)."""
    return a - b


def mul(a, b):
    """Return the product of a and b."""
    return a * b


def div(a, b):
    """Return the quotient of a divided by b.

    If b is zero, a ValueError is raised.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


def mod(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Modulo by zero is not allowed.")
    return a % b
