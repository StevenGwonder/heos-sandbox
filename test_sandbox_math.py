import unittest

from sandbox_math import add, multiply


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

    def test_multiply_positives(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertAlmostEqual(multiply(2.5, 4.0), 10.0)

    def test_multiply_negative_result(self):
        self.assertEqual(multiply(-3, 5), -15)
        self.assertEqual(multiply(6, -2), -12)

    def test_multiply_zero(self):
        self.assertEqual(multiply(0, 7), 0)
        self.assertEqual(multiply(7, 0), 0)
        self.assertEqual(multiply(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
