
"""Day 04 solutions for Advent of Code 2025."""

from __future__ import annotations
from utils import lines
import numpy as np

def parse(raw: str):
    """Prepare the puzzle input for solving."""
    roll_map = []
    for line in lines(raw):
        t = []
        for val in line:
            t.append(val)
        roll_map.append(t)
    return roll_map


def has_less_adjacent_rolls(m: list[list[str]], i: int, j: int, t: int) -> int:
    """Helper to count '@' adjacent cells for cell at m[i][j]."""
    rows = len(m)
    cols = len(m[0])
    count = 0
    for dx, dy in [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]:
        ni, nj = i + dx, j + dy
        if 0 <= ni < rows and 0 <= nj < cols and m[ni][nj] == "@":
            count += 1
            if count > t:
                return False
    return True

def count_adjacent_rolls(m: list[list[str]], t: int, debug: bool = False):
    """
    Args:
    - m, matrix of floor plan.
    - t, threadshold of adjacent rolls to be satisfied.
    """
    ans = []
    rows = len(m)
    cols = len(m[0])
    for i in range(rows):
        for j in range(cols):
            if m[i][j] == "@" and has_less_adjacent_rolls(m, i, j, t):
                ans.append((i, j))
    if debug:
        print()
        for row in m:
            print("".join(row))
    return ans

def part1(data: np.ndarray):
    return len(count_adjacent_rolls(data, 3))


def part2(data):
    ans = 0
    cs = count_adjacent_rolls(data, 3)
    while len(cs):
        # iteratively modify the grid to account for the removed rolls
        ans += len(cs)
        for c in cs:
            i,j=c
            data[i][j] = "."
        cs = count_adjacent_rolls(data, 3)
    return ans


def part3(data):
    return "TODO: implement part 3"


def run(part: int, raw: str):
    data = parse(raw)
    if part == 1:
        return part1(data)
    if part == 2:
        return part2(data)
    if part == 3:
        return part3(data)
    raise ValueError(f"Unsupported part: {part}")
