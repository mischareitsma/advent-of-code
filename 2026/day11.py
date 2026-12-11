#!/usr/bin/env python3
import os

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day11{"_test" if TEST else ""}_input.dat"


def get_inst(line):
    pieces = line.split()[2:]

    oper = pieces[1]

    if len(pieces) > 3:
        comp = pieces[-2]
        comp_val = int(pieces[-1])
    else:
        comp = None
        comp_val = None

    print(pieces)
    return (oper, int(pieces[0 if oper == "-" else 2]), comp, comp_val)

INSTRUCTIONS = tuple(get_inst(line) for line in (CURR_PATH / FILE_NAME).read_text().splitlines())

def apply_inst(v, oper, val, comp, comp_val):
    if comp:
        if comp == "<" and v >= comp_val:
            return v
        if comp == ">" and v <= comp_val:
            return v

    if oper == "+":
        return v + val
    else:
        return val - v


def transform(v):
    for oper, val, comp, comp_val in INSTRUCTIONS:
        v = apply_inst(v, oper, val, comp, comp_val)

    return v

print(transform(2026))


# For test: goes down with one, till first time it hits 2026
# then it flips back
for i in range(600):
    v = transform(i)
    if v != 2026:
        continue
    print(f"{i}, {2026 - i}")
