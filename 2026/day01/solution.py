"""Advent of Code 2026 - Day 01."""

from collections import Counter
from math import prod
from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        """Parse once, cheaply. Keep the shape that suits the puzzle."""
        lines = raw.splitlines()
        c = Counter(lines)
        return sorted(c.items(), key=lambda x: x[1], reverse=True)

    def part1(self, data):
        top_3 = [int(x[0]) for x in data[:3]]
        return prod(top_3)

    def part2(self, data):
        bot_3 = [int(x[0]) for x in data[-3:]]
        return prod(bot_3)
