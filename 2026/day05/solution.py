"""Advent of Code 2026 - Day 05."""

import re

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401
from collections import deque
from functools import partial
from collections.abc import Callable


class FancyMicrowave:
    def __init__(self, init_value: int = 0, has_limit: bool = False):
        self.x: int = init_value
        self.has_limit = has_limit
        self.selected_buttons: list[Callable[["FancyMicrowave"], None]] = []

    def apply_change(self, value: int) -> None:
        if self.has_limit and value > 9999:
            return
        self.x = value

    def parse(self, line: str) -> None:
        buttons: list[Callable[["FancyMicrowave"], None]] = []
        for token in re.findall(r"\[([^\]]+)\]", line):
            if token == "oct":
                buttons.append(FancyMicrowave.oct)
            elif token == "bksp":
                buttons.append(FancyMicrowave.bksp)
            elif token.startswith("*"):
                buttons.append(partial(FancyMicrowave.multiply, y=int(token[1:])))
            elif token.startswith("/"):
                buttons.append(partial(FancyMicrowave.floor_div, a=int(token[1:])))
            elif "->" in token:
                a, b = token.split("->", 1)
                buttons.append(partial(FancyMicrowave.replace, a=int(a), b=int(b)))
            else:
                buttons.append(partial(FancyMicrowave.add, y=int(token)))
        self.selected_buttons = buttons

    def multiply(self, y: int) -> None:
        self.apply_change(self.x * y)

    def add(self, y: int) -> None:
        self.apply_change(y if self.x == 0 else int(f"{self.x}{y}"))

    def floor_div(self, a: int) -> None:
        self.apply_change(self.x // a)

    def replace(self, a: int, b: int) -> None:
        self.apply_change(int(str(self.x).replace(str(a), str(b))))

    def oct(self) -> None:
        self.apply_change(int(f"{self.x:o}"))

    def bksp(self) -> None:
        self.apply_change(0 if self.x < 10 else self.x // 10)

    def variants(self, max_presses: int | None = 3) -> set[int]:
        start = self.x
        seen = {start}
        queue: deque[tuple[int, int]] = deque([(start, 0)])
        while queue:
            x, depth = queue.popleft()
            if max_presses is not None and depth >= max_presses:
                continue
            for button in self.selected_buttons:
                self.x = x
                button(self)
                nxt = self.x
                if nxt in seen:
                    continue
                seen.add(nxt)
                next_depth = depth + 1
                if max_presses is None or next_depth <= max_presses:
                    queue.append((nxt, next_depth))
        self.x = start
        return seen


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def part1(self, data):
        microwave = FancyMicrowave(0)
        microwave.parse("".join(data))
        return sum(microwave.variants())

    def part2(self, data):
        microwave = FancyMicrowave(0, True)
        microwave.parse("".join(data))
        return sum(microwave.variants(None))