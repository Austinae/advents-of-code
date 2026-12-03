"""Advent of Code 2026 - Day 03."""

import enum
from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def part1(self, data):
        total = 0
        amount_rows = len(data)
        amount_cols = len(data[0])
        for x, row in enumerate(data):
            for y, char in enumerate(row):
                if char != "#":
                    continue
                # check squares of size 1, size 2, ..., size n
                # until reach border of forest
                i = 0
                while i >= 0:
                    i += 1
                    # if bottom is out of bounds
                    if x + i >= amount_rows:
                        break
                    # if right is out of bounds
                    if y + i >= amount_cols:
                        break

                    # check top right, bottom right, bottom left
                    if data[x][y+i] == data[x+i][y+i] == data[x+i][y] == "#":
                        total += 1
        return total

    def part2(self, data):
        raise NotImplementedError
