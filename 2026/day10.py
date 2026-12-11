#!/usr/bin/env python3
import os
import heapq

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day10{"_test" if TEST else ""}_input.dat"


GRIDS = tuple(
    [[c for c in line] for line in grid.split("\n")]
    for grid in (CURR_PATH / FILE_NAME).read_text().split("\n\n")
)

EMPTY = "."
BLOCK = "#"
ROBOT = "@"
SHELTER = "S"

ADJ = ((1, 0), (-1, 0), (0, 1), (0, -1))

def get_shortest_path_robot(coords, grid):

    # Simple bfs
    paths = [[coords]]

    while paths:
        new_paths = []
        for p in paths:
            i, j = p[-1]

            for di, dj in ADJ:
                ni = i + di
                nj = j + dj
                v = grid[ni][nj]

                if v == SHELTER:
                    return len(p)

                if v == BLOCK:
                    continue

                if (ni, nj) in p:
                    continue

                np = p[:]
                np.append((ni, nj))
                new_paths.append(np)
        paths = new_paths

    print("Error, could not find shortest path")
    raise SystemExit()


def get_shortest_paths(grid):
    robots = []
    for i, row in enumerate(grid):
        for j, val in enumerate(row):
            if val == ROBOT:
                robots.append((i, j))

    return sum(get_shortest_path_robot(r, grid) for r in robots)



l = 1
for i, g in enumerate(GRIDS):
    v = get_shortest_paths(g)
    print(f"Shortest path for grid {i+1}: {v}")
    l *= v

print(f"Part 1: {l}\n")


def get_shortest_path_br(grid):
    robots = tuple(
        (i, j) for i in range(len(grid)) for j in range(len(grid[i]))
        if grid[i][j] == ROBOT
    )

    shelters = tuple(
        (i, j) for i in range(len(grid)) for j in range(len(grid[i]))
        if grid[i][j] == SHELTER
    )

    print(f"Starting pos: {robots}")
    print(f"Shelters: {shelters}")

    current_pos = [robots]
    visited = set()
    visited.add(robots)

    steps = 0

    while current_pos:
        new_pos = []
        steps+=1
        print(f"Steps: {steps}, number of combos: {len(current_pos)}")
        for robots in current_pos:
            for di, dj in ADJ:
                new_robots = []

                for r in robots:

                    i, j = r
                    ni = i + di
                    nj = j + dj

                    if grid[ni][nj] == BLOCK:
                        ni, nj = i, j

                    new_robots.append((ni, nj))

                new_robots = tuple(new_robots)

                if new_robots == shelters:
                    print(new_robots)
                    return steps

                if new_robots in visited:
                    continue

                visited.add(new_robots)
                new_pos.append(new_robots)

        current_pos = new_pos

    print("Error: No path found where all robots are on a shelter")
    raise SystemExit()

l = 1
for i, g in enumerate(GRIDS):
    v = get_shortest_path_br(g)
    print(f"Shortest path for grid {i+1}: {v}")
    l *= v

print(f"Part 2: {l}")
