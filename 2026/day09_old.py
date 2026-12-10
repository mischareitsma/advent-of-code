#!/usr/bin/env python3
import os
import math

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day09{"_test" if TEST else ""}_input.dat"

GRID  = list(reversed([[c for c in line] for line in (CURR_PATH / FILE_NAME).read_text().splitlines()]))
N = len(GRID)

print("\n".join("".join(row) for row in GRID))

HOR = "-"
VER = "|"
TL = "F"
TR = "7"
BL = "L"
BR = "J"
EMPTY = "."
BLOCK = "#"

ALL = (HOR, VER, TL, TR, BL, BR, EMPTY, BLOCK)

UP = (EMPTY, VER, TL, TR)
DOWN = (EMPTY, VER, BL, BR)
LEFT = (EMPTY, HOR, TL, BL)
RIGHT = (EMPTY, HOR, TR, BR)

UP_BLOCKED = tuple(i for i in ALL if i not in UP)
DOWN_BLOCKED = tuple(i for i in ALL if i not in DOWN)
LEFT_BLOCKED = tuple(i for i in ALL if i not in LEFT)
RIGHT_BLOCKED = tuple(i for i in ALL if i not in RIGHT)

BLOCKED = (UP_BLOCKED, DOWN_BLOCKED, LEFT_BLOCKED, RIGHT_BLOCKED)

# (U,D,L,R): V. Key is tuple of bools, True if reachable, False if blocked.
PIECE = {
    (True, True, False, False): VER,
    (True, False, True, False): BR,
    (True, False, False, True): BL,
    (False, True, True, False): TR,
    (False, True, False, True): TL,
    (False, False, True, True): HOR
}

new = "".join(c for row in GRID for c in row)
curr = ""

while curr != new:
    curr = new
    for i in range(N):
        for j in range(N):
            v = GRID[i][j]
            if v != EMPTY:
                continue
            up = GRID[i][j+1] if j+1 < N else BLOCK
            down = GRID[i][j-1] if j-1 >= 0 else BLOCK
            left = GRID[i-1][j] if i-1 >= 0 else BLOCK
            right = GRID[i+1][j] if i+1 < N else BLOCK

            n_free = 4
            for p, bl in zip((up, down, left, right), BLOCKED):
                if p in bl:
                    n_free -= 1

            if n_free != 2:
                continue
                
            p = PIECE.get(((up in UP), (down in DOWN), (left in LEFT), (right in RIGHT)))
            print(f"Piece to put in: {p}")

            if not p:
                print(f"ERROR: No piece found for udlr: {up}, {down}, {left}, {right}")

            if p:
                GRID[i][j] = p
    new = "".join(c for row in GRID for c in row)

for row in reversed(GRID):
    print("".join(row))
