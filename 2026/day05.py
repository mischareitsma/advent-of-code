#!/usr/bin/env python3
# Advent of Code 2026 - Day 01
import os
import math
import functools

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__))
FILE_NAME = f"day05{"_test" if TEST else ""}_input.dat"

OPERATIONS = tuple(
    op[1:-1]
    for op in (CURR_PATH.parent / FILE_NAME).read_text().strip().split(" ")
)

print(OPERATIONS)

def div(n, d):
    return math.floor(n / d)

@functools.cache
def apply_operation(op, n):
    if len(op) == 1:
        return n*10 + int(op)
    if op == "bksp":
        if n < 10:
            return 0
        return int(str(n)[:-1])
    if op[0] == "/":
        if n == 0:
            return 0
        return div(n, int(op[1]))
    if op[0] == "*":
        if n == 0:
            return 0
        return n * int(op[1])
    if op == "oct":
        if n == 0:
            return 0
        return int(oct(n)[2:])
    # Last one needs to be the arrow operation
    return int(str(n).replace(op[0], op[-1]))

all_numbers = {0}
current_set = {0}

for _ in range(3):
    new_set: set = set()
    for op in OPERATIONS:
        for n in current_set:
            nn = apply_operation(op, n)
            new_set.add(nn)
            all_numbers.add(nn)

    current_set = new_set

print(sum(all_numbers))

all_numbers = {0}
current_set = {0}

while True:
    new_set: set = set()
    for op in OPERATIONS:
        for n in current_set:
            nn = apply_operation(op, n)
            if nn > 9999:
                nn = n
            new_set.add(nn)
            all_numbers.add(nn)

    if current_set == new_set:
        break

    current_set = new_set

print(sum(all_numbers))
