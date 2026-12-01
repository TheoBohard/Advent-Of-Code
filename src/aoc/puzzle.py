# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Puzzle base class."""

from abc import ABC, abstractmethod
from pathlib import Path
import inspect

Answer = int | str


class Puzzle(ABC):
    """One day. `part_one` and `part_two` receive the raw puzzle text."""

    year: int
    day: int
    title: str

    @abstractmethod
    def part_one(self, data: str) -> Answer:
        """Solve part 1."""

    @abstractmethod
    def part_two(self, data: str) -> Answer:
        """Solve part 2."""

    def __str__(self) -> str:
        return f"{self.year} day {self.day}: {self.title}"

    def _resource(self, name: str) -> Path:
        return Path(inspect.getfile(type(self))).resolve().parent / name

    def example(self) -> str:
        path = self._resource("example.txt")
        if not path.is_file():
            raise FileNotFoundError(f"Missing example for {self}: {path}")
        return path.read_text(encoding="utf-8")

    def statement(self) -> str:
        path = self._resource("statement.md")
        if not path.is_file():
            raise FileNotFoundError(f"Missing statement for {self}: {path}")
        return path.read_text(encoding="utf-8")
