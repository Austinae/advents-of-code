
"""Day 07 solutions for Advent of Code 2025."""

from __future__ import annotations
from functools import lru_cache


def parse(raw: str):
    return raw.splitlines()


s = 0

def solve(data, r, c, visited):
    global s
    if r >= len(data) or c < 0 or c >= len(data[r]) or (r, c) in visited:
        return
    visited.add((r, c))
    if data[r][c] == "^":
        s += 1
        solve(data, r + 1, c + 1, visited)
        solve(data, r + 1, c - 1, visited)
    else:
        solve(data, r + 1, c, visited)

def part1(data):
    visited = set()
    start_c = data[0].find("S")
    solve(data, 1, start_c, visited)
    return s


def solve_part2(data, r, c):

    width = len(data[0])
    height = len(data)

    @lru_cache(None)
    def dfs(r, c):
        if r >= height or c < 0 or c >= width:
            return 1
        cell = data[r][c]
        if cell == "^":
            return dfs(r + 1, c - 1) + dfs(r + 1, c + 1)
        return dfs(r + 1, c)

    return dfs(r, c)


def part2(data):
    start_c = data[0].find("S")
    return solve_part2(data, 1, start_c)


def run(part: int, raw: str):
    data = parse(raw)
    if part == 1:
        return part1(data)
    if part == 2:
        return part2(data)
    raise ValueError(f"Unsupported part: {part}")
