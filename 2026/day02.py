#!/usr/bin/env python3
# Advent of Code 2026 - Day 01
import os

from collections import Counter

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__))
FILE_NAME = f"day02{"_test" if TEST else ""}_input.dat"

instructions: tuple[str] = tuple(_ for _ in (CURR_PATH.parent / FILE_NAME).read_text().splitlines())

WP: str = "roygbv"
NWP = len(WP)

def get_steps(instruction: str) -> int:
    p = 0
    s = 0
    for i in instruction:
        if WP[p] == i:
            s += NWP
        else:
            n = WP.index(i)
            s += (n - p)
            if n < p:
                s += NWP
            p = n
    return s

def get_longest(instruction):
    counts = Counter(instruction)

    # Can optimize, but this is easiest
    new_inst = ""

    for i in "rvbgyo":
        if i not in counts:
            continue
        new_inst += i * counts[i]

    return get_steps(new_inst)

for inst in instructions:
    s = get_steps(inst)
    s2 = get_longest(inst)

    if TEST:
        print(f"{inst}:")
    print(f"{s}, {s2}")
