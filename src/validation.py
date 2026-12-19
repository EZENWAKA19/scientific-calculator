import math
from numbers import Real


def validate_number(value, name="value"):
    """Ensure a value is a finite real number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number.")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")

    return value


def validate_positive(value, name="value"):
    """Ensure a value is a finite number greater than zero."""
    validate_number(value, name)

    if value <= 0:
        raise ValueError(f"{name} must be greater than zero.")

    return value


def validate_non_negative(value, name="value"):
    """Ensure a value is a finite number greater than or equal to zero."""
    validate_number(value, name)

    if value < 0:
        raise ValueError(f"{name} must not be negative.")

    return value


def validate_integer(value, name="value"):
    """Ensure a value is an integer, excluding Boolean values."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")

    return value
