"""Advent of Code 2026 - Day 05."""

import re

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401
from functools import partial
from itertools import product
from collections.abc import Callable

class FancyMicrowave:
    def __init__(self, init_value: int = 0):
        self.x: int = init_value
        self.selected_buttons: list[Callable[["FancyMicrowave"], None]] = []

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

    def press(self, i: int):
        self.selected_buttons[i](self)

    def multiply(self, y: int):
        self.x *= y

    def add(self, y: int):
        self.x = y if self.x == 0 else int(f"{self.x}{y}")

    def floor_div(self, a: int):
        self.x //= a

    def replace(self, a: int, b: int):
        self.x = int(str(self.x).replace(str(a), str(b)))

    def oct(self):
        self.x = int(f"{self.x:o}")

    def bksp(self):
        self.x = 0 if self.x < 10 else self.x // 10

    def variants(self, presses: int = 3) -> set[int]:
        start = self.x
        results: set[int] = {start}
        for n in range(1, presses + 1):
            for combo in product(self.selected_buttons, repeat=n):
                self.x = start
                for button in combo:
                    button(self)
                results.add(self.x)
        self.x = start
        return results


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def part1(self, data):
        microwave = FancyMicrowave(0)
        microwave.parse("".join(data))
        return sum(microwave.variants())

    def part2(self, data):
        raise NotImplementedError