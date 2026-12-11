#!/usr/bin/env python3
import os

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day09{"_test" if TEST else ""}_input.dat"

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

LINES = (CURR_PATH / FILE_NAME).read_text().splitlines()

class Grid:

    def __init__(self, lines):
        self.xmin = 0
        self.xmax = len(lines[0])
        self.ymin = 0
        self.ymax = len(lines)

        self.grid = [
            [None for _ in range(self.xmin, self.xmax)]
            for _ in range(self.ymin, self.ymax)
        ]

        for ir, row in enumerate(lines):
            for ic, col in enumerate(row):
                self.grid[ic][self.ymax - 1 - ir] = col

    def __str__(self):
        return "\n".join(
            "".join(self.grid[x][y-1] for x in range(self.xmin, self.xmax))
            for y in range(self.ymax, self.ymin, -1)
        )

    def get(self, x, y):
        if x < self.xmin or x >= self.xmax:
            return BLOCK

        if y < self.ymin or y >= self.ymax:
            return BLOCK

        return self.grid[x][y]

    def set(self, x, y, value):
        self.grid[x][y] = value

    def get_adj(self, x, y):
        return (
            self.get(x, y + 1),
            self.get(x, y - 1),
            self.get(x - 1, y),
            self.get(x + 1, y)
        )

GRID = Grid(LINES)

curr = ""
new = str(GRID)

PIECE = {
    (True, True, False, False): VER,
    (True, False, True, False): BR,
    (True, False, False, True): BL,
    (False, True, True, False): TR,
    (False, True, False, True): TL,
    (False, False, True, True): HOR
}

while curr != new:
    curr = new

    for x in range(GRID.xmin, GRID.xmax):
        for y in range(GRID.ymin, GRID.ymax):
            up, down, left, right = GRID.get_adj(x, y)

            n_free = 4
            blocks = []
            for p, bl in zip((up, down, left, right), BLOCKED):
                if p not in bl:
                    blocks.append(p)

            # if only 2 free's, or two that line up.
            # Line up is two that are not .
            if len(blocks) < 2:
                continue

            # Now prune the frees
            non_empty = [b for b in blocks if b != EMPTY]

            # if now zero or two, we are good.
            if (len(blocks) != 2) and (len(non_empty) != 2):
                continue

            p = PIECE.get(((up in UP), (down in DOWN), (left in LEFT), (right in RIGHT)))

            if not p:
                print(f"ERROR: No piece found for udlr: {up}, {down}, {left}, {right}")

            if p:
                GRID.set(x, y, p)

    new = str(GRID)


print(str(GRID))
