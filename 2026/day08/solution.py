"""Advent of Code 2026 - Day 08."""

import re

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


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

    def _extend(self, seed: str, min_len: int) -> str:
        s = seed
        step = 1
        while len(s) < min_len:
            i = step - 1
            block = s[i : i + step]
            if len(block) < step:
                break
            s += block[::-1]
            step += 1
        return s

    def part1(self, data):
        seed, start, length = self._parse_params(data)
        need = start + length - 1
        s = self._extend(seed, need)
        return s[start - 1 : start - 1 + length]

    def part2(self, data):
        raise NotImplementedError
