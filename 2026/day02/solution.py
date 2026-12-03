"""Advent of Code 2026 - Day 02."""

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401
from itertools import pairwise
from collections import Counter

WAYPOINTS = "roygbv"

class Solution:
	def parse(self, raw: str):
		return raw.splitlines()[0]

	def part1(self, data):
		positions = [WAYPOINTS.index(letter) for letter in "r" + data]
		total = 0
		for start, end in pairwise(positions):
			total += ((end - start) % 6) or 6
		return total

	def part2(self, data):
		ordered = "".join(sorted(data, key=WAYPOINTS.index, reverse=True))
		reds = ordered.count("r")
		program = "r" * reds + ordered.replace("r", "")
		return self.part1(program)
