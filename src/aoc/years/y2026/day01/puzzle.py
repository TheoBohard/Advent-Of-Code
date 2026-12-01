# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Day 1: Dusty Shed."""

from math import prod
from typing import Counter
from aoc.parse import ints
from aoc.puzzle import Puzzle


class Day01(Puzzle):
    year = 2026
    day = 1
    title = "Dusty Shed"

    def part_one(self, data: str) -> int | str:
        values = ints(data)
        most_common = Counter[int](values).most_common(3)
        
        return prod(value for value, _ in most_common)

    
    def part_two(self, data: str) -> int | str:
        values = ints(data)
        least_common = Counter[int](values).most_common()[-3:]
        
        return prod(value for value, _ in least_common)
