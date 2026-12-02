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

    def part_two(self, data: str) -> int:
        index = {color: i for i, color in enumerate[str](self.PATTERN)}
        counts = [0] * len(self.PATTERN)

        for color in data.strip():
            counts[index[color]] += 1

        position = 0
        total = 0
        remaining = sum(counts)

        while remaining:
            for step in range(len(self.PATTERN), 0, -1):
                target = (position + step) % len(self.PATTERN)
                if counts[target]:
                    counts[target] -= 1
                    total += step
                    position = target
                    remaining -= 1
                    break

        return total
