import unittest

from unittest_discovery_lab.cli import build_parser, iter_cases


class DiscoveryCliTests(unittest.TestCase):
    def test_default_pattern(self):
        args = build_parser().parse_args([])
        self.assertEqual(args.pattern, "test*.py")
        self.assertFalse(args.run)

    def test_flatten_nested_suite(self):
        suite = unittest.TestSuite([
            unittest.TestSuite([unittest.FunctionTestCase(lambda: None)]),
        ])
        self.assertEqual(len(list(iter_cases(suite))), 1)


if __name__ == "__main__":
    unittest.main()
