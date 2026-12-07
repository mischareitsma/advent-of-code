#!/usr/bin/env python3
import os

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day07{"_test" if TEST else ""}_input.dat"

INSTRUCTIONS = (CURR_PATH / FILE_NAME).read_text().splitlines()

locations = {}
processed = set()
derived = {}

for inst in INSTRUCTIONS:
    if "is at" in inst:
        l, _, _, coords = inst.split()
        processed.add(l)
        locations[l] = tuple(int(i) for i in coords.split(","))
    elif "is between" in inst:
        l, _, _, p1, _, p2 = inst.split()
        derived[l] = ("b", p1, p2)
    elif "from" in inst:
        l, _, coords, _, l2 = inst.split()
        derived[l] = ("f", l2, tuple(int(i) for i in coords.split(",")))
    else:
        print("Weird line: " + inst)

def between(p1, p2):
    xmin = min(p1[0], p2[0])
    xmax = max(p1[0], p2[0])
    ymin = min(p1[1], p2[1])
    ymax = max(p1[1], p2[1])

    return (int(xmin + (xmax - xmin) / 2), int(ymin + (ymax - ymin) / 2))

while "SHOVEL" not in locations:
    new_derived = {}
    for l, (o, d1, d2) in derived.items():
        if o == "f" and d1 in processed:
            locations[l] = (locations[d1][0] + d2[0], locations[d1][1] + d2[1])
            processed.add(l)
        elif o == "b" and d1 in processed and d2 in processed:
            locations[l] = between(locations[d1], locations[d2])
            processed.add(l)
        else:
            new_derived[l] = (o, d1, d2)
    derived = new_derived

print(",".join(str(c) for c in locations["SHOVEL"]))

print(locations)

xmin = min(p[0] for p in locations.values())
ymin = min(p[1] for p in locations.values())

nl = {}
for k, v in locations.items():
    nl[k] = (v[0] - xmin, v[1] - ymin)
print(nl)

