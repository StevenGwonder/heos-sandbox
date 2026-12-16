import unittest

from sandbox_math import add, divide


class TestSandboxMath(unittest.TestCase):
    def test_add_ints(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(0, 7), 7)

    def test_add_negatives(self):
        self.assertEqual(add(-4, -6), -10)
        self.assertEqual(add(-4, 9), 5)

    def test_add_floats(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)
        self.assertAlmostEqual(add(-1.5, 2.25), 0.75)

    def test_divide_even(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_non_integer(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
