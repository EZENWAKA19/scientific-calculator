import unittest
import math

from src import logarithms


class TestLogarithms(unittest.TestCase):

    def test_natural_log(self):
        self.assertAlmostEqual(logarithms.natural_log(math.e), 1)

    def test_common_log(self):
        self.assertAlmostEqual(logarithms.common_log(100), 2)

    def test_binary_log(self):
        self.assertAlmostEqual(logarithms.binary_log(8), 3)

    def test_custom_base_logarithm(self):
        self.assertAlmostEqual(logarithms.logarithm(16, 2), 4)

    def test_exponential(self):
        self.assertAlmostEqual(logarithms.exponential(1), math.e)

    def test_natural_log_zero(self):
        with self.assertRaises(ValueError):
            logarithms.natural_log(0)

    def test_natural_log_negative(self):
        with self.assertRaises(ValueError):
            logarithms.natural_log(-5)

    def test_common_log_zero(self):
        with self.assertRaises(ValueError):
            logarithms.common_log(0)

    def test_binary_log_negative(self):
        with self.assertRaises(ValueError):
            logarithms.binary_log(-8)

    def test_custom_log_invalid_base_one(self):
        with self.assertRaises(ValueError):
            logarithms.logarithm(10, 1)

    def test_custom_log_zero_base(self):
        with self.assertRaises(ValueError):
            logarithms.logarithm(10, 0)

    def test_custom_log_negative_base(self):
        with self.assertRaises(ValueError):
            logarithms.logarithm(10, -2)

    def test_custom_log_invalid_number(self):
        with self.assertRaises(ValueError):
            logarithms.logarithm(-10, 2)

    def test_rejects_text_input(self):
        with self.assertRaises(TypeError):
            logarithms.natural_log("10")

    def test_rejects_boolean_input(self):
        with self.assertRaises(TypeError):
            logarithms.common_log(True)

    def test_rejects_infinite_input(self):
        with self.assertRaises(ValueError):
            logarithms.natural_log(float("inf"))

    def test_rejects_nan_input(self):
        with self.assertRaises(ValueError):
            logarithms.common_log(float("nan"))

    def test_exponential_overflow(self):
        with self.assertRaises(OverflowError):
            logarithms.exponential(1000)


if __name__ == "__main__":
    unittest.main()
