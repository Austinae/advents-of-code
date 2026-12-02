
"""Day 05 solutions for Advent of Code 2025."""

from __future__ import annotations
from sortedcontainers import SortedList
from utils import lines
from pydantic import BaseModel

class RangesAndIngredients(BaseModel):
    ranges: list[tuple]
    ingredients: list[int]

def parse(raw: str):
    """Prepare the puzzle input for solving."""
    ranges: list[tuple] = []
    ingredients: list[int] = []
    for line in lines(raw):
        x = [int(y) for y in line.strip().split("-")]
        if len(x) == 1:
            ingredients.append(x[0])
            continue
        ranges.append(tuple(x))
    return RangesAndIngredients(ranges=ranges, ingredients=ingredients)


class Ranges(BaseModel):
    model_config = {"arbitrary_types_allowed": True}
    
    starts: SortedList = SortedList()
    ends: SortedList = SortedList()

    def insert_range(self, area: tuple):
        start, end = area

        # Find all ranges that overlap with [start, end]
        # A range [starts[i], ends[i]] overlaps if: ends[i] >= start AND starts[i] <= end
        left = self.ends.bisect_left(start)   # First index where ends[i] >= start
        right = self.starts.bisect_right(end)  # First index where starts[i] > end

        # Overlapping ranges are from left to right-1 (inclusive)
        if left >= right:
            # No overlapping ranges, just insert
            self.starts.add(start)
            self.ends.add(end)
        else:
            # Merge all overlapping ranges
            new_start = min(start, self.starts[left])
            new_end = max(end, self.ends[right - 1])

            # Remove all overlapping ranges (in reverse to maintain indices)
            for i in range(right - 1, left - 1, -1):
                self.starts.pop(i)
                self.ends.pop(i)

            # Insert the merged range
            self.starts.add(new_start)
            self.ends.add(new_end)

    def contains(self, x: int) -> bool:
        """Check if x is contained in any range."""
        # Find the rightmost range that could contain x
        idx = self.starts.bisect_right(x) - 1
        
        # Check if x falls within that range
        if idx >= 0 and idx < len(self.ends):
            return x <= self.ends[idx]
        return False


def part1(data: RangesAndIngredients):
    ranges = Ranges()
    fresh_ingredients_count = 0
    for area in data.ranges:
        ranges.insert_range(area)

    for ingredient in data.ingredients:
        if ranges.contains(ingredient):
            fresh_ingredients_count += 1

    return fresh_ingredients_count

def part2(data: RangesAndIngredients):
    ranges = Ranges()
    for area in data.ranges:
        ranges.insert_range(area)
    
    total = 0
    for i in range(len(ranges.starts)):
        total += ranges.ends[i] - ranges.starts[i] + 1
    
    return total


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
