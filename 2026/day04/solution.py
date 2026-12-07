"""Advent of Code 2026 - Day 04."""

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def _min_period(self, s: str) -> int:
        n = len(s)
        for p in range(1, n + 1):
            if all(
                len({s[i] for i in range(r, n, p) if s[i] != "?"}) <= 1
                for r in range(p)
            ):
                return p
        return n

    def part1(self, data):
        return sum(self._min_period(line) for line in data)

    def part2(self, data):
        return self._min_period("".join(data))


'''
the shortest instruction is the smallest period p
the printer repeats a pattern of length p to n

we could split indices into p columns so that column r is r, r+p, r+2p..
every known letter in one column must match. two different letters terminate that p loop
do not only test divisors of n. rgb works for length 10 on rgbrgbrgbr. three does not divide ten
try p from 1 up to n. take the first p that passes. add p for every line
'''
