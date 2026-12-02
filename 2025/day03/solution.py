
"""Day 03 solutions for Advent of Code 2025."""

from __future__ import annotations
from utils import lines
from pydantic import BaseModel

class BatteryBank(BaseModel):
    batteries: int

def parse(raw: str):
    banks: list[BatteryBank] = []
    for token in lines(raw):
        batteries = int(token)
        banks.append(BatteryBank(batteries=batteries))
    return list(banks)

def monotonic_stack(banks: list[BatteryBank], window_size: int = 2):
    """
    Finds lexicographically largest subsequence of specified length using a monotonic stack.
    
    O(n) per bank, n the number of digits in the bank.
    """
    sum_banks = 0
    for bank in banks:
        digits = str(bank.batteries)
        n = len(digits)
        to_remove = n - window_size
        stack = []
        for digit in digits:
            while stack and to_remove > 0 and digit > stack[-1]:
                stack.pop()
                to_remove -= 1
            stack.append(digit)
        result = ''.join(stack[:window_size])
        sum_banks += int(result)
    
    return sum_banks

# first attempt, works but is not optimal
def order_banks(banks: list[BatteryBank], window_size: int = 2):
    """
    Find the lexicographically largest subsequence by iteratively searching for ascending pairs.
    
    O(n x k) per bank, n the number of digits in the bank, k the window_size.
    """
    sum_banks = 0
    for bank in banks:
        bank_str = str(bank.batteries)
        rest = bank_str[window_size:]
        bank_str = [x for x in bank_str[:window_size]]
        for x in rest:
            switcheroo = False
            for y in range(1, len(bank_str)):
                if bank_str[y] > bank_str[y-1]:
                    bank_str = bank_str[:y-1] + bank_str[y:] + [x]
                    switcheroo = True
                    break
            if switcheroo == False:
                bank_str[-1] = max(x, bank_str[-1])
        sum_banks += int("".join(bank_str))
    return sum_banks

def part1(banks: list[BatteryBank]):
    return monotonic_stack(banks, 2)

def part2(banks: list[BatteryBank]):
    return monotonic_stack(banks, 12)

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
