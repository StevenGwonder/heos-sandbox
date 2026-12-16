def add(a, b):
    """Return the sum of a and b."""
    return a + b


def divide(a, b):
    """Return the quotient of a divided by b, raising ValueError when b is 0."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
