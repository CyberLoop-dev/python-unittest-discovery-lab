import unittest


class MathExamples(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(2 + 3, 5)

    def test_integer_division(self):
        self.assertEqual(8 // 2, 4)
