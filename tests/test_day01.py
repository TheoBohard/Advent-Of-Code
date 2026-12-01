# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day 1 sample and placeholders."""

import unittest

from aoc.parse import ints
from aoc.years.y2026.day01.puzzle import Day01


EXAMPLE_PREFIX = [57, 57, 55, 57]
EXAMPLE_LENGTH = 21


class Day01Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.puzzle = Day01()
        self.example = self.puzzle.example()

    def test_example_is_the_published_sample(self) -> None:
        values = ints(self.example)
        self.assertEqual(values[:4], EXAMPLE_PREFIX)
        self.assertEqual(len(values), EXAMPLE_LENGTH)
        self.assertEqual(values[-1], 76)

    def test_statement_is_dusty_shed(self) -> None:
        text = self.puzzle.statement()
        self.assertIn("Dusty Shed", text)
        self.assertIn("three most common", text)

    def test_part_one_is_not_implemented(self) -> None:
        with self.assertRaises(NotImplementedError):
            self.puzzle.part_one(self.example)

    def test_part_two_is_not_implemented(self) -> None:
        with self.assertRaises(NotImplementedError):
            self.puzzle.part_two(self.example)


if __name__ == "__main__":
    unittest.main()
