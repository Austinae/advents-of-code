
"""Day 01 solutions for Advent of Code 2025."""

from __future__ import annotations
from utils import lines
from pydantic import BaseModel

class Step(BaseModel):
    direction: str
    distance: int

def parse(raw: str):
    steps: list[Step] = []
    for token in lines(raw):            # splits into stripped, non-empty lines
        direction = token[0]            # "R" or "L"
        distance = int(token[1:])       # rest of the string
        steps.append(Step(direction=direction, distance=distance))
    return list(steps)


def part1(steps: list[Step]):
    pos = 50
    hits = 0
    for step in steps:
        pos = (pos + step.distance) % 100 if step.direction == "R" else (pos - step.distance) % 100
        if pos == 0:
            hits += 1
    return hits


def part2(steps: list[Step]):
    pos = 50
    hits = 0
    for step in steps:
        d = step.distance
        if step.direction == "L":
            first = pos if pos > 0 else 100
            if d >= first:
                hits += 1 + (d - first) // 100
            pos = (pos - d) % 100
        else:
            first = (100 - pos) if pos > 0 else 100
            if d >= first:
                hits += 1 + (d - first) // 100
            pos = (pos + d) % 100
    return hits


def part3(steps: list[Step]):
    return "TODO: implement part 3"


def run(part: int, raw: str):
    moves = parse(raw)
    if part == 1:
        return part1(moves)
    if part == 2:
        return part2(moves)
    if part == 3:
        return part3(moves)
    raise ValueError(f"Unsupported part: {part}")
