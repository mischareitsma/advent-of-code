#!/usr/bin/env python3
# Advent of Code 2026 - Day 01
import os

from collections import Counter

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__))
FILE_NAME = f"day01{"_test" if TEST else ""}_input.dat"

lines = tuple(int(n) for n in (CURR_PATH.parent / FILE_NAME).read_text().splitlines())

counts = Counter(lines)

n = 1
for i in counts.most_common(3):
    n*=i[0]

n = 1

for i in counts.most_common()[-3:]:
    n*=i[0]

print(n)
