import unittest


class TextExamples(unittest.TestCase):
    def test_strip(self):
        self.assertEqual("  lab  ".strip(), "lab")
