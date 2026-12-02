# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day lookup."""

import importlib
import inspect
import pkgutil

from aoc import years as years_package
from aoc.puzzle import Puzzle


def discover() -> dict[tuple[int, int], type[Puzzle]]:
    """Map `(year, day)` to a Puzzle subclass."""
    found: dict[tuple[int, int], type[Puzzle]] = {}
    for year_module in pkgutil.iter_modules(years_package.__path__):
        if not year_module.name.startswith("y"):
            continue
        year_pkg = importlib.import_module(f"aoc.years.{year_module.name}")
        for day_module in pkgutil.iter_modules(year_pkg.__path__):
            module = importlib.import_module(
                f"aoc.years.{year_module.name}.{day_module.name}"
            )
            for obj in vars(module).values():
                if not _is_puzzle_class(obj):
                    continue
                key = (obj.year, obj.day)
                if key in found:
                    previous = found[key]
                    raise RuntimeError(
                        f"Duplicate puzzle for {obj.year} day {obj.day}: "
                        f"{previous.__module__} and {obj.__module__}"
                    )
                found[key] = obj
    return found


def get(year: int, day: int) -> Puzzle:
    puzzles = discover()
    try:
        cls = puzzles[(year, day)]
    except KeyError:
        known = ", ".join(f"{y} day {d}" for y, d in sorted(puzzles)) or "none"
        raise KeyError(f"No puzzle for {year} day {day}. Known: {known}") from None
    return cls()


def _is_puzzle_class(obj: object) -> bool:
    return (
        isinstance(obj, type)
        and issubclass(obj, Puzzle)
        and obj is not Puzzle
        and not inspect.isabstract(obj)
    )
