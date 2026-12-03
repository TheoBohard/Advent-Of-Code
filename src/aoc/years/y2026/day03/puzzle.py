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
        rows = [line for line in data.splitlines() if line]
        trees = {
            (r, c)
            for r, row in enumerate[str](rows)
            for c, cell in enumerate[str](row)
            if cell == self.TREE_CHAR
        }

        points = list[tuple[int, int]](trees)
        total = 0

        for i, (r1, c1) in enumerate[tuple[int, int]](points):
            for r2, c2 in points[i + 1 :]:
                dr = r2 - r1
                dc = c2 - c1

                a = (r1 - dc, c1 + dr)
                b = (r2 - dc, c2 + dr)
                if a in trees and b in trees:
                    total += 1

                a = (r1 + dc, c1 - dr)
                b = (r2 + dc, c2 - dr)
                if a in trees and b in trees:
                    total += 1

        return total // 4
