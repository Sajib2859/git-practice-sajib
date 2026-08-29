def _validate_numbers(*values):
    """Raise TypeError if any value is not an int or float."""
    for value in values:
        if not isinstance(value, (int, float)):
            raise TypeError(f"Expected a number, got {type(value).__name__}")


def add(a, b):
    """Return the sum of a and b."""
    _validate_numbers(a, b)
    return a + b


def subtract(a, b):
    """Return a minus b."""
    _validate_numbers(a, b)
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    _validate_numbers(a, b)
    return a * b


def divide(a, b):
    """Return a divided by b. Raises ValueError on division by zero."""
    _validate_numbers(a, b)
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
