import unittest

from src import calculator


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(calculator.add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(calculator.subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(calculator.multiply(10, 5), 50)

    def test_divide(self):
        self.assertEqual(calculator.divide(10, 5), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(10, 0)

    def test_power(self):
        self.assertEqual(calculator.power(2, 3), 8)

    def test_power_rejects_complex_result(self):
        with self.assertRaises(ValueError):
            calculator.power(-4, 0.5)

    def test_square_root(self):
        self.assertEqual(calculator.square_root(25), 5)

    def test_square_root_of_negative_number(self):
        with self.assertRaises(ValueError):
            calculator.square_root(-25)

    def test_cube_root(self):
        self.assertAlmostEqual(calculator.cube_root(27), 3)

    def test_negative_cube_root(self):
        self.assertAlmostEqual(calculator.cube_root(-27), -3)

    def test_factorial(self):
        self.assertEqual(calculator.factorial(5), 120)

    def test_factorial_rejects_negative_integer(self):
        with self.assertRaises(ValueError):
            calculator.factorial(-5)

    def test_factorial_rejects_float(self):
        with self.assertRaises(TypeError):
            calculator.factorial(5.5)

    def test_absolute(self):
        self.assertEqual(calculator.absolute(-10), 10)

    def test_percentage(self):
        self.assertEqual(calculator.percentage(200, 15), 30)

    def test_rejects_text_input(self):
        with self.assertRaises(TypeError):
            calculator.add("10", 5)

    def test_rejects_boolean_input(self):
        with self.assertRaises(TypeError):
            calculator.multiply(True, 5)

    def test_rejects_infinite_input(self):
        with self.assertRaises(ValueError):
            calculator.add(float("inf"), 5)

    def test_rejects_nan_input(self):
        with self.assertRaises(ValueError):
            calculator.add(float("nan"), 5)


if __name__ == "__main__":
    unittest.main()
