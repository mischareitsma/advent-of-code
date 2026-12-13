#!/usr/bin/env python3
import os

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day07{"_test" if TEST else ""}_input.dat"

INSTRUCTIONS = (CURR_PATH / FILE_NAME).read_text().splitlines()

locations = {}
is_between = {}
delta = {}

for inst in INSTRUCTIONS:
    if "is at" in inst:
        l, _, _, coords = inst.split()
        locations[l] = tuple(int(i) for i in coords.split(","))
    elif "is between" in inst:
        l, _, _, p1, _, p2 = inst.split()
        is_between[l] = (p1, p2)
    elif "from" in inst:
        l, _, coords, _, l2 = inst.split()
        dx, dy = tuple(int(i) for i in coords.split(","))
        delta[l] = (l2, dx, dy)
    else:
        print("Weird line: " + inst)

# Some come in twice, like is_between[A] = (B, C), is_between[D] = (B, C). It means A = D and we only need to solve for one.
equality = {}
is_between_reverse = {}
for k, (p1, p2) in is_between.items():
    if (p1, p2) in is_between_reverse:
        equality[k] = is_between_reverse[(p1, p2)]
    if (p2, p1) in is_between_reverse:
        equality[k] = is_between_reverse[(p2, p1)]
    else:
        is_between_reverse[(p1, p2)] = k

# prune
for k in equality.keys():
    del is_between[k]

def between(p1, p2):
    x1, y1 = locations[p1]
    x2, y2 = locations[p2]
    xmin = min(x1, x2)
    xmax = max(x1, x2)
    ymin = min(y1, y2)
    ymax = max(y1, y2)

    return (int(xmin + (xmax - xmin) / 2), int(ymin + (ymax - ymin) / 2))

done = False
while not done:
    new_between = {}
    new_delta = {}

    # First go for normal, later we can do special stuff.
    for p1, (p2, p3) in is_between.items():
        if p2 in locations and p3 in locations:
            locations[p1] = between(p2, p3)
        else:
            new_between[p1] = (p2, p3)
    for p1, (p2, dx, dy) in delta.items():
        if p2 in locations:
            x, y = locations[p2]
            locations[p1] = (x + dx, y + dy)
        elif p1 in locations:
            x, y = locations[p1]
            locations[p2] = (x - dx, y - dy)
        else:
            new_delta[p1] = (p2, dx, dy)
    for k, v in equality.items():
        if v in locations:
            locations[k] = locations[v]

    for k in locations.keys():
        if k in equality:
            del equality[k]

    done = (len(is_between) == len(new_between)) and (len(delta) == len(new_delta))
    is_between = new_between
    delta = new_delta

print(",".join(str(c) for c in locations["SHOVEL"]))
print(len(locations))
print(locations.get("X"))

# Interesting one:
#
#  A    B    C
# D    E    F
# delta A, D = -1, -1. Delta F, C = 1, 1 (other way around)
# If B is known, E is B + (-1, -1). If E is known B is E + (1, 1)
# Also: A   B   C   D
# If A and D are known, then B and C are known as well. But only if they are
# on one line.

print("Locations:")
for k, v in locations.items():
    print(f"{k}: {v}")

print("Betweens:")
for k, v in is_between.items():
    print(f"{k}: {v}")

print("Froms:")
for k, v in delta.items():
    print(f"{k}: {v}")

import collections
between_outers = collections.Counter([p for c in is_between.values() for p in c])
print(between_outers.most_common())
