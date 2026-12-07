"""Advent of Code 2026 - Day 03."""

import enum
from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def part1(self, data, with_rotation=False):
        total = 0
        amount_rows = len(data)
        amount_cols = len(data[0])
        for x, row in enumerate(data):
            for y, char in enumerate(row):
                if char != "#":
                    continue
                # check squares of size 1, size 2, ..., size n
                # until reach border of forest
                i = 0
                while i >= 0:
                    i += 1
                    # if bottom or right is out of bounds
                    if x + i >= amount_rows or y + i >= amount_cols:
                        break

                    # check top right, bottom right, bottom left
                    if data[x][y+i] == data[x+i][y+i] == data[x+i][y] == "#":
                        total += 1
        return total

    def visitor(self, x, y, data):
        rows, cols = len(data), len(data[0])
        for row_i in range(x, rows):
            for col_i in range(y, cols):
                if row_i == x and col_i == y:
                    continue
                rel_x, rel_y = row_i - x, col_i - y
                if rel_y == 0 < rel_x:
                    continue
                yield row_i, col_i, rel_x, rel_y

    def part2(self, data):
        total = 0
        rows, cols = len(data), len(data[0])
        for x, row in enumerate(data):
            for y, char in enumerate(row):
                if char != "#":
                    continue

                for _, _, rel_x, rel_y in self.visitor(x, y, data):
                    r0, c0 = x + rel_x, y + rel_y
                    r1, c1 = x + rel_y, y - rel_x
                    r2, c2 = x + rel_x + rel_y, y + rel_y - rel_x
                    if any(
                        r < 0 or r >= rows or c < 0 or c >= cols
                        for r, c in ((r0, c0), (r1, c1), (r2, c2))
                    ):
                        continue
                    if data[r0][c0] == data[r1][c1] == data[r2][c2] == "#":
                        total += 1
        return total

'''
...#...
..#.#..
...#...
.......
.......
.......
.......

...#...
.......
.#...#.
.......
...#...
.......
.......

...#...
.......
.......
#.....#
.......
.......
...#...



. . . . . # . 
# . . . . . . 
. . . . . . . 
. . . . . . . 
. . . . . . . 
. . . . . . # 
. # . . . . . 

. . . . # . . 
. . . . . . . 
# . . . . . . 
. . . . . . . 
. . . . . . # 
. . . . . . . 
. . # . . . . 

. . . # . . . 
. . . . . . . 
. . . . . . . 
# . . . . . #   
. . . . . . . 
. . . . . . . 
. . . # . . . 

. . # . . . . 
. . . . . . . 
. . . . . . # 
. . . . . . . 
# . . . . . . 
. . . . . . . 
. . . . # . . 


x=0
y=1
rel_x=1
rel_y=5
x+rel_x=abs_x
y+rel_y=abs_y



. # . . . . . x, y, 0, 1
. . . . . . # x+rel_x, y+rel_y, 1, 6
. . . . . . . 
. . . . . . . 
. . . . . . . 
# . . . . . . x+rel_y, y-rel_x, 5, 0
. . . . . # . x+rel_x+rel_y, y+rel_y-rel_x, 0+1+5 (6), 1+5-1 (5)

# . . . . . # (x+i,y)
. . . . . . . (x+i,y+i)
. . . . . . . (x,y+i)
. . . . . . . 
. . . . . . . 
. . . . . . . 
# . . . . . # 

'''