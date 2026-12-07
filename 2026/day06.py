#!/usr/bin/env python3
import os
import math

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day06{"_test" if TEST else ""}_input.dat"

COORDS = ((11,20), (10,22), (12,20)) if TEST else ((47,30),(56,35), (29,59))


def get_lights():
    lights = {
        int(x.split("-")[0]): set(int(i) for i in x.split("-")[1].split(","))
        for x in (CURR_PATH / FILE_NAME).read_text().splitlines()
    }

    # Enrich
    new_lights = {k: v for k, v in lights.items()}
    for k, v in lights.items():
        for i in v:
            if i not in new_lights:
                new_lights[i] = {k}
            else:
                new_lights[i].add(k)

    return new_lights

LIGHTS = get_lights()
N: int = int(math.sqrt(len(LIGHTS)))

# Ln -> Lights with n connections
L2 = [i for i in LIGHTS.keys() if len(LIGHTS[i]) == 2]
L3 = [i for i in LIGHTS.keys() if len(LIGHTS[i]) == 3]
L4 = [i for i in LIGHTS.keys() if len(LIGHTS[i]) == 4]

print(f"Constructing an {N}x{N} light grid")

grid = [[-1]*N for _ in range(N)]
grid [0][0] = L2[0]

# v = L2[0]
# for y in range(N-2):
#     for nb in LIGHTS[v]:

# algo:
# - Pick one corner (2p), that is 0, 0
# - Pick a 3p connected to the 2p, that is up (0, 1)
# - Pick a 3p connected to the prev 3p, that is up (0, 2)
# - No 3p connected? Then we have the next corner
# - Take 3p connected, that is right (1, n)
# - repeat till (n, n)
# - repeat down till (n, 0)
# - repeat left till (0, 0)
# Fill in the columns:
# - Take 1,1. Look left and down search for a 4p connected
# - Move up, always looking left and down
# - When done, go to next col, start bottom again.

# Al algo: Spiral and always satisfy connection constraints.

NEXT_DIR = {
    (0, 1): (1, 0),
    (1, 0): (0, -1),
    (0, -1): (-1, 0),
    (-1, 0): (0, 1)
}

grid[0][0] = L2[0]
x, y, dx, dy = 0, 1, 0, 1

n_filled = 1

# Edges first:

print(LIGHTS)
def find_match(l, m):
    print(f"Finding match in {l} for {m}")
    # l: List of ints
    # m: Tuple of values to match
    for i in l:
        is_match = True
        for v in m:
            if not v in LIGHTS[i]:
                is_match = False
        if is_match:
            return i
    raise RuntimeError("No match found!")

curr = L2[0]
L2.remove(curr)
for y in range(1, N-1):
    v = find_match(L3, (curr,))
    L3.remove(v)
    grid[x][y] = v
    curr = v
    n_filled+=1

v = find_match(L2, (curr, ))
y = N-1
grid[x][y] = v
n_filled +=1
L2.remove(v)
curr = v

for x in range(1, N-1):
    v = find_match(L3, (curr,))
    L3.remove(v)
    grid[x][y] = v
    curr = v
    n_filled+=1

v = find_match(L2, (curr,))
x = N-1
grid[x][y] = v
n_filled +=1
curr = v
for y in range(N-2, 0, -1):
    v = find_match(L3, (curr,))
    L3.remove(v)
    grid[x][y] = v
    curr = v
    n_filled+=1

# Last corner, only one left in L2
grid[N-1][0] = L2[0]
n_filled +=1
curr = L2[0]
y=0
for x in range(N-2, 0, -1):
    v = find_match(L3, (curr,))
    L3.remove(v)
    grid[x][y] = v
    curr = v
    n_filled+=1

# Now we do spiral
x = 1
y = 0
dx = 0
dy = 1

def get_adjacent(x, y):
    print(f"Get adjacent to {x}, {y}")
    adj = []
    for ddx, ddy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nx = x + ddx
        ny = y + ddy
        if nx < 0 or ny < 0 or nx >= N or ny >= N:
            continue
        print(f"grid[{nx}][{ny}] = {grid[nx][ny]}")
        adj_v = grid[nx][ny]
        if adj_v != -1:
            adj.append(adj_v)
    return tuple(adj)

while n_filled < N*N:
    print(x, y, dx, dy)
    if grid[x+dx][y+dy] != -1:
        print(f"grid[{x+dx}][{y+dy}] = {grid[x+dx][y+dy]}")
        dx, dy = NEXT_DIR[(dx, dy)]
    x += dx
    y += dy
    v = find_match(L4, get_adjacent(x, y))
    L4.remove(v)
    grid[x][y] = v
    n_filled += 1

print(f"Part1: grid[{x}][{y}] = {grid[x][y]}")

# Only a few options, just go through all of them until it works.
# - copy function to keep original grid?
# - Rotate grid function
# - Flip function
# Then just find value of 1, then have dx dy set so that grid[x+dx][y+dy] satisfies COORDS[0]
# Then if COORDS[1] and COORDS[2] also satisfy we are there :-)

orig = [row[:] for row in grid]

def get_coords(g, vals):
    coords = { p: "" for p in vals }

    for y, row in enumerate(g):
        for x, v in enumerate(row):
            if v in vals:
                coords[v] = (x, y)
    points = []
    for v in vals:
        points.append(coords[v])
    return points

for op in "_rrrmrrr":
    if op == "r":
        # Not my own idea, figure out why this works later.
        print("Rotating")
        grid = [list(row) for row in zip(*reversed(grid))]
    if op == "m":
        print("Mirroring")
        grid = [row[::-1] for row in grid]

    p1, p2, p3 = get_coords(grid, (1, 2, 3))
    dx = COORDS[0][0] - p1[0]
    dy = COORDS[0][1] - p1[1]
    p1 = COORDS[0]
    p2 = (p2[0] + dx, p2[1] + dy)
    p3 = (p3[0] + dx, p3[1] + dy)
    if p1 == COORDS[0] and p2 == COORDS[1] and p3 == COORDS[2]:
        print("Found it :-)")
        break

p = 7 if TEST else 2026

c = get_coords(grid, [p])[0]

print(f"x, y: {c[0] + dx}, {c[1] + dy}")
