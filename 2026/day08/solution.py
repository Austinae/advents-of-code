"""Advent of Code 2026 - Day 08."""

import re

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401

PART2_START_OFFSET = 100_000_000_000_000


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def _parse_params(self, data: list[str]) -> tuple[str, int, int]:
        seed = start = length = None
        for line in data:
            if m := re.match(r"Seed:\s*(\S+)", line):
                seed = m.group(1)
            elif m := re.match(r"Password start:\s*(\d+)", line):
                start = int(m.group(1))
            elif m := re.match(r"Password length:\s*(\d+)", line):
                length = int(m.group(1))
        if seed is None or start is None or length is None:
            raise ValueError("missing seed, password start, or password length")
        return seed, start, length

    def _min_steps(self, seed: str, pos: int) -> int:
        base = len(seed)
        lo, hi = 0, 1
        while base + hi * (hi + 1) // 2 < pos:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if base + mid * (mid + 1) // 2 >= pos:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def _char_at(self, seed: str, pos: int) -> str:
        if pos <= len(seed):
            return seed[pos - 1]
        k = self._min_steps(seed, pos)
        prefix = len(seed) + (k - 1) * k // 2
        return self._char_at(seed, 2 * k - (pos - prefix))

    def _password(self, seed: str, start: int, length: int) -> str:
        return "".join(self._char_at(seed, start + i) for i in range(length))

    def part1(self, data):
        seed, start, length = self._parse_params(data)
        return self._password(seed, start, length)

    def part2(self, data):
        seed, start, length = self._parse_params(data)
        return self._password(seed, start + PART2_START_OFFSET, length)
