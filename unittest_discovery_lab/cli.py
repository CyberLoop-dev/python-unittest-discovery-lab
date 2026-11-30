from __future__ import annotations

import argparse
import sys
import unittest
from collections.abc import Iterator, Sequence


def iter_cases(suite: unittest.TestSuite) -> Iterator[unittest.TestCase]:
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from iter_cases(item)
        else:
            yield item


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="unittest-discovery-lab",
        description="Preview which tests unittest discovers from a directory.",
    )
    parser.add_argument("--start-directory", default="examples/tests")
    parser.add_argument("--pattern", default="test*.py")
    parser.add_argument("--top-level-directory", default="examples")
    parser.add_argument("--run", action="store_true", help="Run the discovered suite after listing it.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    loader = unittest.defaultTestLoader
    try:
        suite = loader.discover(
            start_dir=args.start_directory,
            pattern=args.pattern,
            top_level_dir=args.top_level_directory or None,
        )
        cases = list(iter_cases(suite))
    except (ImportError, OSError, TypeError, ValueError) as error:
        print(f"Discovery failed: {error}", file=sys.stderr)
        return 2

    print(f"Start directory: {args.start_directory}")
    print(f"Pattern: {args.pattern}")
    print(f"Top-level directory: {args.top_level_directory or '(automatic)'}")
    print(f"Discovered {len(cases)} test case(s):")
    for case in cases:
        print(" - " + case.id())

    if not args.run:
        print("List-only mode. Add --run to execute the discovered suite.")
        return 0

    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1
