"""Advent of Code 2026 - Day 07."""

import re
from typing import Literal

from pydantic import BaseModel

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class AbsoluteFlow(BaseModel):
    type: Literal["absolute"] = "absolute"
    x: int
    y: int


class MidpointFlow(BaseModel):
    type: Literal["midpoint"] = "midpoint"
    a: str
    b: str


class RelativeFlow(BaseModel):
    type: Literal["relative"] = "relative"
    dx: int
    dy: int
    ref: str


TypeFlow = AbsoluteFlow | MidpointFlow | RelativeFlow


class LavaFlows:
    def __init__(self, data: list[str]) -> None:
        self.bank = self.parse(data)

    def parse(self, data: list[str]) -> dict[str, TypeFlow]:
        bank: dict[str, TypeFlow] = {}
        absolute = r"([A-Z]+) is at (\d+),(\d+)"
        midpoint = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"
        relative = r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)"
        for text in data:
            if match := re.search(absolute, text):
                label, x, y = match.groups()
                bank[label] = AbsoluteFlow(x=int(x), y=int(y))
            elif match := re.search(midpoint, text):
                label, a, b = match.groups()
                bank[label] = MidpointFlow(a=a, b=b)
            elif match := re.search(relative, text):
                label, dx, dy, ref = match.groups()
                bank[label] = RelativeFlow(dx=int(dx), dy=int(dy), ref=ref)
        return bank
    
    def solve(self, label: str):
        flow = self.bank[label]
        if isinstance(flow, AbsoluteFlow):
            return flow.x, flow.y
        if isinstance(flow, MidpointFlow):
            ax, ay = self.solve(flow.a)
            bx, by = self.solve(flow.b)
            x, y = (ax + bx) // 2, (ay + by) // 2
        elif isinstance(flow, RelativeFlow):
            rx, ry = self.solve(flow.ref)
            x, y = rx + flow.dx, ry + flow.dy
        else:
            raise InterruptedError("not possible")
        self.bank[label] = AbsoluteFlow(x=x, y=y)
        return x, y

class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def part1(self, data) -> tuple[int,int]:
        lf = LavaFlows(data)
        x,y=lf.solve("SHOVEL")
        return f"{str(x),str(y)}"

    def part2(self, data):
        raise NotImplementedError
