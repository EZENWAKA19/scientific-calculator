import unittest
import math

from src import trigonometry


class TestTrigonometry(unittest.TestCase):

    def test_degrees_to_radians(self):
        self.assertAlmostEqual(
            trigonometry.degrees_to_radians(180), math.pi
        )

    def test_radians_to_degrees(self):
        self.assertAlmostEqual(
            trigonometry.radians_to_degrees(math.pi), 180
        )

    def test_sine_degrees(self):
        self.assertAlmostEqual(trigonometry.sine(30), 0.5)

    def test_sine_radians(self):
        self.assertAlmostEqual(
            trigonometry.sine(math.pi / 6, unit="radians"), 0.5
        )

    def test_cosine_degrees(self):
        self.assertAlmostEqual(trigonometry.cosine(60), 0.5)

    def test_cosine_radians(self):
        self.assertAlmostEqual(
            trigonometry.cosine(math.pi / 3, unit="radians"), 0.5
        )

    def test_tangent_degrees(self):
        self.assertAlmostEqual(trigonometry.tangent(45), 1)

    def test_tangent_radians(self):
        self.assertAlmostEqual(
            trigonometry.tangent(math.pi / 4, unit="radians"), 1
        )

    def test_tangent_undefined_at_90_degrees(self):
        with self.assertRaises(ValueError):
            trigonometry.tangent(90)

    def test_invalid_angle_unit(self):
        with self.assertRaises(ValueError):
            trigonometry.sine(30, unit="gradians")

    def test_inverse_sine(self):
        self.assertAlmostEqual(trigonometry.inverse_sine(0.5), 30)

    def test_inverse_cosine(self):
        self.assertAlmostEqual(trigonometry.inverse_cosine(0.5), 60)

    def test_inverse_tangent(self):
        self.assertAlmostEqual(trigonometry.inverse_tangent(1), 45)

    def test_inverse_sine_out_of_range(self):
        with self.assertRaises(ValueError):
            trigonometry.inverse_sine(2)

    def test_inverse_cosine_out_of_range(self):
        with self.assertRaises(ValueError):
            trigonometry.inverse_cosine(-2)

    def test_rejects_text_input(self):
        with self.assertRaises(TypeError):
            trigonometry.sine("30")

    def test_rejects_boolean_input(self):
        with self.assertRaises(TypeError):
            trigonometry.cosine(True)

    def test_rejects_infinite_angle(self):
        with self.assertRaises(ValueError):
            trigonometry.sine(float("inf"))


if __name__ == "__main__":
    unittest.main()
