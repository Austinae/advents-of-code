"""Advent of Code 2026 - Day 02."""

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401
from itertools import pairwise

WAYPOINTS = "roygbv"

class Solution:
	def parse(self, raw: str):
		return raw.splitlines()[0]

	def distance(self, a, b):
		if a < b:
			return b - a
		elif a == b:
			return 6
		else:
			return 6 - a + b

	def part1(self, data):
		d = {v:i+1 for i,v in enumerate(WAYPOINTS)}
		data = "r" + data
		pairs = list(pairwise(data))
		distances = []
		for first, second in pairs:
			distances.append(self.distance(d[first], d[second]))
		return sum(distances)
			

	def part2(self, data):
			raise NotImplementedError
