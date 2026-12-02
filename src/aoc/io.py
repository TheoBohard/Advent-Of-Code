# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Puzzle input files."""

from pathlib import Path

from aoc.puzzle import Puzzle


def repo_root() -> Path:
    """Directory that contains pyproject.toml."""
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").is_file():
            return parent
    raise FileNotFoundError("Could not find the repository root (pyproject.toml)")


def input_path(year: int, day: int, root: Path | None = None) -> Path:
    base = root if root is not None else repo_root()
    return base / "inputs" / str(year) / f"day{day:02}.txt"


def read_input(
    year: int, day: int, path: Path | None = None, root: Path | None = None
) -> str:
    """Read a puzzle input. `path` overrides the usual location."""
    source = path if path is not None else input_path(year, day, root)
    if not source.is_file():
        expected = input_path(year, day, root)
        raise FileNotFoundError(
            f"No input file at {source}. "
            f"Save your puzzle input to {expected}, or pass --example."
        )
    return source.read_text(encoding="utf-8")


def read_puzzle_data(
    puzzle: Puzzle,
    *,
    example: bool = False,
    path: Path | None = None,
    root: Path | None = None,
) -> tuple[str, str]:
    """Return `(label, text)` for a run."""
    if example:
        return "example", puzzle.example()
    if path is not None:
        return str(path), read_input(puzzle.year, puzzle.day, path, root)
    conventional = input_path(puzzle.year, puzzle.day, root)
    return str(conventional), read_input(puzzle.year, puzzle.day, None, root)
