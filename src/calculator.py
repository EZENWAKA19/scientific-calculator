import math

from .validation import (
    validate_number,
    validate_non_negative,
    validate_integer,
)


def add(a, b):
    """Return the sum of two numbers."""
    validate_number(a, "a")
    validate_number(b, "b")
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    validate_number(a, "a")
    validate_number(b, "b")
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    validate_number(a, "a")
    validate_number(b, "b")
    return a * b


def divide(a, b):
    """Divide the first number by the second."""
    validate_number(a, "a")
    validate_number(b, "b")

    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")

    return a / b


def power(base, exponent):
    """Raise a number to a specified power."""
    validate_number(base, "base")
    validate_number(exponent, "exponent")

    result = base ** exponent

    if isinstance(result, complex):
        raise ValueError("Complex results are not supported.")

    try:
        if not math.isfinite(result):
            raise OverflowError(
                "The result is outside the supported range."
            )
    except OverflowError:
        raise OverflowError(
            "The result is outside the supported range."
        ) from None

    return result


def square_root(number):
    """Calculate the square root of a non-negative number."""
    validate_non_negative(number, "number")
    return math.sqrt(number)


def cube_root(number):
    """Calculate the real cube root of a number."""
    validate_number(number, "number")

    if number < 0:
        return -((-number) ** (1 / 3))

    return number ** (1 / 3)


def factorial(number):
    """Calculate the factorial of a non-negative integer."""
    validate_integer(number, "number")

    if number < 0:
        raise ValueError(
            "Factorial requires a non-negative integer."
        )

    return math.factorial(number)


def absolute(number):
    """Return the absolute value of a number."""
    validate_number(number, "number")
    return abs(number)


def percentage(number, percent):
    """Calculate a percentage of a given number."""
    validate_number(number, "number")
    validate_number(percent, "percent")
    return (number * percent) / 100
