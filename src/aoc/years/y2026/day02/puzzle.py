# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day 2: Fulminating Farmland."""

from aoc.puzzle import Puzzle


class Day02(Puzzle):
    year = 2026
    day = 2
    title = "Fulminating Farmland"
    PATTERN = "roygbv"


    def part_one(self, data: str) -> int | str:
        position = 0
        total = 0
        cycle = len(self.PATTERN)

        for color in data.strip():
            target = self.PATTERN.index(color)
            total += (target - position - 1) % cycle + 1
            position = target
        return total

    def part_two(self, data: str) -> int | str:
        raise NotImplementedError("2026 day 2 part 2 is not implemented")
