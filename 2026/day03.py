#!/usr/bin/env python3
# Advent of Code 2026 - Day 01
import os

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__))
FILE_NAME = f"day03{"_test" if TEST else ""}_input.dat"

GRID = tuple((CURR_PATH.parent / FILE_NAME).read_text().splitlines())
N_COLS = len(GRID[0])
N_ROWS = len(GRID)

s = 0

for r, row in enumerate(GRID[:-1]):
    for c, col in enumerate(row[:-1]):
        if col == ".":
            continue
        d = 1
        while (c + d < N_COLS) and (r + d < N_ROWS):
            if GRID[r][c+d] == ".":
                d += 1
                continue
            if GRID[r+d][c] == ".":
                d += 1
                continue
            if GRID[r+d][c+d] == ".":
                d += 1
                continue

            # Happy case
            s+=1
            d+=1

print(s)
s=0

for r, row in enumerate(GRID[:-1]):
    for c, col in enumerate(row[:-1]):
        if col == ".":
            continue

        dc = 1

        while (c + dc < N_COLS) and (r + dc < N_ROWS):
            # Square case
            if GRID[r][c+dc] == "#" and GRID[r+dc][c] == "#" and GRID[r+dc][c+dc] == "#":
                s += 1

            # Rotate case, need to skip dc = dr
            dr = 1
            while (r + dc + dr < N_ROWS) and (c - dr >= 0):
                if dc == dr:
                    dr += 1
                    continue
                if (
                    GRID[r+dr][c+dc] == "#" and
                    GRID[r+dr+dc][c+dc-dr] == "#" and
                    GRID[r+dc][c-dr] == "#"
                ):
                    s += 1
                dr += 1
            dc += 1
print(s)
