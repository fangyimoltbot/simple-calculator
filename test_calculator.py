import unittest

from calculator import add, subtract, multiply, divide, calculate


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_divide(self):
        self.assertEqual(divide(12, 3), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_calculate_dispatch(self):
        self.assertEqual(calculate(8, "+", 2), 10)
        self.assertEqual(calculate(8, "-", 2), 6)
        self.assertEqual(calculate(8, "*", 2), 16)
        self.assertEqual(calculate(8, "/", 2), 4)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)


if __name__ == "__main__":
    unittest.main()
