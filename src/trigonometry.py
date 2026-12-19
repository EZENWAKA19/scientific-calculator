import math

from .validation import validate_number


def degrees_to_radians(angle):
    """Convert an angle from degrees to radians."""
    validate_number(angle, "angle")
    return math.radians(angle)


def radians_to_degrees(angle):
    """Convert an angle from radians to degrees."""
    validate_number(angle, "angle")
    return math.degrees(angle)


def _prepare_angle(angle, unit):
    """Validate an angle and convert it to radians if necessary."""
    validate_number(angle, "angle")

    if unit == "degrees":
        return math.radians(angle)

    if unit == "radians":
        return angle

    raise ValueError("Unit must be 'degrees' or 'radians'.")


def sine(angle, unit="degrees"):
    """Calculate the sine of an angle."""
    angle = _prepare_angle(angle, unit)
    return math.sin(angle)


def cosine(angle, unit="degrees"):
    """Calculate the cosine of an angle."""
    angle = _prepare_angle(angle, unit)
    return math.cos(angle)


def tangent(angle, unit="degrees"):
    """Calculate the tangent of an angle."""
    angle = _prepare_angle(angle, unit)

    if math.isclose(math.cos(angle), 0.0, abs_tol=1e-12):
        raise ValueError("Tangent is undefined at this angle.")

    return math.tan(angle)


def inverse_sine(value):
    """Calculate inverse sine and return the result in degrees."""
    validate_number(value, "value")
    return math.degrees(math.asin(value))


def inverse_cosine(value):
    """Calculate inverse cosine and return the result in degrees."""
    validate_number(value, "value")
    return math.degrees(math.acos(value))


def inverse_tangent(value):
    """Calculate inverse tangent and return the result in degrees."""
    validate_number(value, "value")
    return math.degrees(math.atan(value))
