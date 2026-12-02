
"""Day 22 solutions for Advent of Code 2025."""

from __future__ import annotations


def parse(raw: str):
    """Prepare the puzzle input for solving."""
    return raw.rstrip("\n")


def part1(data):
    return "TODO: implement part 1"


def part2(data):
    return "TODO: implement part 2"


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
