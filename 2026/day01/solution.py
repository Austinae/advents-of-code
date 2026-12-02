"""Advent of Code 2026 - Day 01."""

from collections import Counter
from math import prod
from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        """Parse once, cheaply. Keep the shape that suits the puzzle."""
        return raw.splitlines()

    def part1(self, data):
        counts = Counter(data)
        top_3 = counts.most_common(3)
        top_3 = [int(x[0]) for x in top_3]
        return prod(top_3)

    def part2(self, data):
        raise NotImplementedError
