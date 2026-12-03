# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day 3: Foggy Forest."""

from aoc.puzzle import Puzzle


class Day03(Puzzle):
    year = 2026
    day = 3
    title = "Foggy Forest"
    TREE_CHAR = "#"

    def part_one(self, data: str) -> int | str:
        rows = [line for line in data.splitlines() if line]
        trees = [{c for c, cell in enumerate[str](row) if cell == self.TREE_CHAR} for row in rows]

        total = 0

        for r, top in enumerate[set[int]](trees):
            for c in top:
                for other in top:
                    if other <= c:
                        continue
                    side = other - c
                    below = r + side
                    if below < len(trees) and c in trees[below] and other in trees[below]:
                        total += 1
        return total

    def part_two(self, data: str) -> int | str:
        raise NotImplementedError("2026 day 3 part 2 is not implemented")
