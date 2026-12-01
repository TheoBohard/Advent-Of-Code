# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day {{day}}: {{title_md}}."""

from aoc.puzzle import Puzzle


class Day{{day_padded}}(Puzzle):
    year = {{year}}
    day = {{day}}
    title = "{{title}}"

    def part_one(self, data: str) -> int | str:
        raise NotImplementedError("{{year}} day {{day}} part 1 is not implemented")

    def part_two(self, data: str) -> int | str:
        raise NotImplementedError("{{year}} day {{day}} part 2 is not implemented")
