
"""Day 02 solutions for Advent of Code 2025."""

from __future__ import annotations
from pydantic import BaseModel
from utils import lines, numbers
import math


class Range(BaseModel):
    start: int
    end: int


def parse(raw: str) -> list[Range]:
    line = lines(raw)[0]                  # first (only) line
    ranges: list[Range] = []
    for token in line.split(","):
        a, b = token.split("-")             # extracts the two ints
        ranges.append(Range(start=a, end=b))
    return ranges


def has_odd_length(x: int):
    """
    Self-documenting
    99999 --> True
    40000 --> True
    4000 --> False
    400 --> True
    40 --> False
    4 --> True
    """
    length_of_num = (math.floor(math.log10(x))+1)
    return length_of_num & 1


def get_half_number(x: int):
    """
    Self-documenting
    987654 --> 987
    12600 --> 126
    2 --> 2
    """
    return x//(10**((math.floor(math.log10(x))+1)//2))


def get_first_num_from_next_decimal_power(x: int):
    """
    1000 --> 10000
    78 --> 100
    2 --> 10
    """
    return 10**(math.floor(math.log10(x))+1)


def get_first_num_from_next_decimal_power(x: int):
    """
    1000 --> 10000
    78 --> 100
    2 --> 10
    """
    return 10**(math.floor(math.log10(x))+1)


def get_last_num_from_lower_decimal_power(x: int):
    """
    1500 --> 999
    78 --> 9
    2 --> 0
    """
    if x < 10:
        return 0
    y = math.floor(math.log10(x))-1
    x = 0
    while y:
        local = 9 * (10**y)
        x += local
        y -= 1
    return x + 9


def part1(data: list[Range]):
    ans = 0
    for r in data:
        start, end = r.start, r.end
        for x in range(start,end+1):
            if has_odd_length(x):
                continue
            mid = len(str(x))//2
            if str(x)[0:mid] == str(x)[mid:]:
                ans+=x
    return ans

# def part1(data: list[Range]):
    ans = 0
    for range in data:
        start, end = range.start, range.end
        if start > end or end < 10:
            continue
        if has_odd_length(start):
            start = get_first_num_from_next_decimal_power(start)
        if has_odd_length(end):
            end = get_last_num_from_lower_decimal_power(end)
        start = get_half_number(start)
        end = get_half_number(end)
    
        while start <= end:
            ans += int(str(start)*2)
            start += 1
    print(f"\nFinal answer: {ans}")

    return ans


def has_repetitions(x: int):
    """
    555 --> True
    5858 --> True
    101010 --> True
    10101 --> False
    """
    x = str(x)
    chunk_size = 1
    length_num = len(x)
    max_chunk_size = length_num // 2
    while chunk_size <= max_chunk_size:
        copiable = x[0:chunk_size]
        is_repeat = True
        step = 0
        # walk through number in steps of chunks and compare copiable until it's not equal
        while step + chunk_size <= length_num:
            if copiable != x[step: step+chunk_size]:
                is_repeat = False
                break
            step += chunk_size
        if is_repeat and step >= length_num:
            return True
        chunk_size += 1
    return False


def part2(data):
    ans = 0
    for r in data:
        start, end = r.start, r.end
        for x in range(start,end+1):
            if has_repetitions(x):
                ans += x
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
