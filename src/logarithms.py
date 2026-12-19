import math

from .validation import validate_number, validate_positive


def natural_log(number):
    """Calculate the natural logarithm of a positive number."""
    validate_positive(number, "number")
    return math.log(number)


def common_log(number):
    """Calculate the base-10 logarithm of a positive number."""
    validate_positive(number, "number")
    return math.log10(number)


def binary_log(number):
    """Calculate the base-2 logarithm of a positive number."""
    validate_positive(number, "number")
    return math.log2(number)


def logarithm(number, base):
    """Calculate the logarithm of a number to a specified base."""
    validate_positive(number, "number")
    validate_positive(base, "base")

    if base == 1:
        raise ValueError("Logarithm base cannot be 1.")

    return math.log(number, base)


def exponential(number):
    """Calculate e raised to the power of a number."""
    validate_number(number, "number")

    try:
        return math.exp(number)
    except OverflowError:
        raise OverflowError(
            "The exponential result is outside the supported range."
        ) from None
