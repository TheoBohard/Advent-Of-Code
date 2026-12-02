# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Runner, parsers, and day creation."""

from contextlib import redirect_stderr, redirect_stdout
import io
import tempfile
import unittest
from pathlib import Path

from aoc.cli import main
from aoc.parse import blocks, ints, lines
from aoc.registry import discover, get
from aoc.scaffold import scaffold_day


class ParseTests(unittest.TestCase):
    def test_lines_keep_blank_lines(self) -> None:
        self.assertEqual(lines("a\n\nb\n"), ["a", "", "b"])

    def test_blocks_split_on_blank_lines(self) -> None:
        self.assertEqual(blocks("a\nb\n\nc\n"), ["a\nb", "c"])

    def test_ints_keep_sign_and_order(self) -> None:
        self.assertEqual(ints("id 10, next -3, then 4"), [10, -3, 4])


class RegistryTests(unittest.TestCase):
    def test_day01_is_discovered(self) -> None:
        puzzles = discover()
        self.assertIn((2026, 1), puzzles)
        puzzle = get(2026, 1)
        self.assertEqual(puzzle.title, "Dusty Shed")
        self.assertEqual(puzzle.year, 2026)
        self.assertEqual(puzzle.day, 1)

    def test_missing_day_names_what_exists(self) -> None:
        with self.assertRaises(KeyError) as caught:
            get(2026, 25)
        self.assertIn("2026 day 1", str(caught.exception))


class CliTests(unittest.TestCase):
    def test_list_prints_dusty_shed(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["list"])
        self.assertEqual(code, 0)
        self.assertIn("2026", output.getvalue())
        self.assertIn("Dusty Shed", output.getvalue())

    def test_run_example_reports_both_parts_unsolved(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["run", "2026", "1", "--example"])
        text = output.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("Day 1: Dusty Shed", text)
        self.assertIn("source: example", text)
        self.assertIn("part 1  not implemented", text)
        self.assertIn("part 2  not implemented", text)

    def test_missing_input_is_a_clean_error(self) -> None:
        error = io.StringIO()
        with redirect_stderr(error):
            code = main(["run", "2026", "1"])
        self.assertEqual(code, 1)
        self.assertIn("inputs/2026/day01.txt", error.getvalue())

    def test_statement_prints_the_title(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["statement", "2026", "1"])
        self.assertEqual(code, 0)
        self.assertIn("Dusty Shed", output.getvalue())
        self.assertIn("Part 1", output.getvalue())


class ScaffoldTests(unittest.TestCase):
    def test_scaffold_writes_a_day_package(self) -> None:
        root = Path(self._tmp())
        created = scaffold_day(root, 2026, 2, 'Quote "test"')
        puzzle = (created / "puzzle.py").read_text(encoding="utf-8")
        init = (created / "__init__.py").read_text(encoding="utf-8")
        self.assertIn("class Day02", puzzle)
        self.assertIn('title = "Quote \\"test\\""', puzzle)
        self.assertIn("NotImplementedError", puzzle)
        self.assertIn("Copyright (c) 2026 Théo Bohard", puzzle)
        self.assertIn("Day02", init)
        self.assertTrue((created / "example.txt").is_file())
        self.assertTrue((created / "statement.md").is_file())
        self.assertIn(
            'Quote "test"', (created / "statement.md").read_text(encoding="utf-8")
        )
        self.assertTrue((root / "inputs" / "2026" / ".gitkeep").is_file())

    def test_scaffold_refuses_to_overwrite(self) -> None:
        root = Path(self._tmp())
        scaffold_day(root, 2015, 25, "Last Day")
        with self.assertRaises(FileExistsError):
            scaffold_day(root, 2015, 25, "Last Day")

    def test_scaffold_rejects_a_day_past_25(self) -> None:
        root = Path(self._tmp())
        with self.assertRaises(ValueError):
            scaffold_day(root, 2026, 26, "Nope")

    def _tmp(self) -> str:
        return self.enterContext(tempfile.TemporaryDirectory())


if __name__ == "__main__":
    unittest.main()
