
"""Day 06 solutions for Advent of Code 2025."""

from __future__ import annotations
import re
from utils import lines

def parse(raw: str):
    cols: list[str] = []
    arithmetic_symbol: list[str] = []
    lines_raw = lines(raw)
    symbol_index = -1
    for column in range(len(lines_raw[0])):
        for row in range(len(lines_raw)-1): # -1 because we don't count the line that holds the symbols
            if lines_raw[-1][y] == " ":


        if i == len(lines_raw) - 1:
            arithmetic_symbol = re.findall(r'[+*]', line)
            print(f"arithmetic_symbol is now: {arithmetic_symbol}")
            break

        nums = []
        buffer_num = ""
        intaking_digits = True
        for character in line:
            print(f"character is now: '{character}'")
            if intaking_digits: # intaking digits or potentially newlines
                if not character.isdigit():
                    intaking_digits = False
            else: # intaking spaces or potentially newlines
                if character.isdigit():
                    intaking_digits = True
                    print(f"buffer is now '{buffer_num}' and we are adding '{buffer_num[:-1]}' to nums")
                    nums.append(buffer_num[:-1])
                    buffer_num = ""
            print(f"adding {character} to buffer_num")
            buffer_num += character
        nums.append(buffer_num)
        print(f"nums is now: {nums}")
        # print(f"nums is now: {nums}")
        # if cols == []:
        #     cols = nums
        #     print(f"cols is now: {cols}")
        # else:
        #     print(f"adding {nums} to cols")
        #     for i, nums in enumerate(nums):
        #         cols[i].extend(nums)
        #     print(f"cols is now: {cols}")

    
    return cols, arithmetic_symbol

def part1(data):
    cols, arithmetic_symbol = data
    for i, col in enumerate(cols):
        for j in range(1, len(col)):
            if arithmetic_symbol[i] == '+':
                col[j] = col[j] + col[j-1]
            else:
                col[j] = col[j] * col[j-1]
    # sum the last element of each column
    return sum(col[-1] for col in cols)


def part2(data):
    cols, arithmetic_symbol = data
    total = []
    for i, col in enumerate(cols):
        sym = arithmetic_symbol[i]
        j = 0
        sum_col = 0 if sym == '+' else 1
        while True:
            sum_char = ""
            print(f"at start we have sum_col:{sum_col}, sym:{sym}, i:{i}, col:{col}, j:{j}")
            for record in col:
                record = str(record)
                if j >= len(record):
                    continue
                if sym == '*':
                    sum_char += record[len(record)-j-1]
                else:
                    sum_char += record[j]
            if sum_char == "":
                break
            if sym == '+':
                print(f"we are adding {int(sum_char)} to {sum_col}")
                sum_col += int(sum_char)
            else:
                print(f"we are multiplying {int(sum_char)} to {sum_col}")
                sum_col *= int(sum_char)
            print(f"record:{record}, sum_col:{sum_col}, sum_char:{sum_char}, sym:{sym}, i:{i}, col:{col}, j:{j}, record:{record} and total:{total}")
            input()
            j += 1
        print(f"the total is {total} and we are adding to it {sum_col}")
        total.append(sum_col)
    return sum(total)


def run(part: int, raw: str):
    # data = parse(raw)
    parse(raw)
    # if part == 1:
    #     return part1(data)
    # if part == 2:
    #     return part2(data)
    # raise ValueError(f"Unsupported part: {part}")
