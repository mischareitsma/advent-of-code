#!/usr/bin/env python3
import os
import heapq

from pathlib import Path
TEST: bool = False

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day10{"_test" if TEST else ""}_input.dat"


GRIDS = tuple(
    [line for line in grid.split("\n") if line.strip()]
    for grid in (CURR_PATH / FILE_NAME).read_text().split("\n\n")
)

EMPTY = "."
BLOCK = "#"
ROBOT = "@"
SHELTER = "S"

ADJ = ((1, 0), (-1, 0), (0, 1), (0, -1))
INF = float("inf")

# def h(a, b):
#     return max(
#         abs(a[i][0] - b[i][0]) + abs(a[i][1] - b[i][0])
#         for i in range(len(a))
#     )

def a_star(grid, robots, shelters):

    # Reverse BFS bit of a weird one of part 1, but makes it more generic.

    rev_bfs = {}

    for xi, yi in shelters:
        steps = 0
        rev_bfs_set = [(xi, yi, steps)]
        rev_bfs[(xi, yi)] = steps
        while rev_bfs_set:
            x, y, n = rev_bfs_set.pop()

            for dx, dy in ADJ:
                nx = x + dx
                ny = y + dy
                nn = n + 1
                if grid[ny][nx] == BLOCK:
                    continue
                if (nx, ny) in rev_bfs:
                    continue
                rev_bfs[(nx, ny)] = nn
                rev_bfs_set.append((nx, ny, nn))

    def h(positions):
        return max(rev_bfs[pos] for pos in positions)

    def adjacent(positions):
        for dx, dy in ADJ:
            new_positions = []
            for x, y in positions:
                nx = x+dx
                ny = y+dy

                # No need for out of bounds checks, all grids are bounded by
                # walls. For the 1D adjacent will be then the same tile with
                # greater g, so will be ignored.
                if grid[ny][nx] == BLOCK:
                    new_positions.append((x, y))
                else:
                    new_positions.append((nx, ny))
            yield tuple(new_positions)

    # No need for came_from, only need path length, which is g.
    g = { robots: 0 }
    open_set = [(h(robots), g[robots], robots)]

    while open_set:
        _, curr_g, curr_pos = heapq.heappop(open_set)

        if curr_g < g[curr_pos]:
            continue

        if curr_pos == shelters:
            # Just need length, which is g
            return curr_g

        for adj_pos in adjacent(curr_pos):
            adj_g = curr_g + 1

            if adj_g < g.get(adj_pos, INF):
                g[adj_pos] = adj_g
                adj_f = adj_g + h(adj_pos)
                heapq.heappush(open_set, (adj_f, adj_g, adj_pos))

    print("ERROR: Could not find shortest path!")
    return 0

def get_from_row(grid, c, n):
    r = grid[n].find(c)
    l = []
    while r != -1:
        l.append((r, n))
        r = grid[n].find(c, r+1)
    return tuple(l)

def get_robots(grid):
    return get_from_row(grid, ROBOT, 1)

def get_shelters(grid):
    return get_from_row(grid, SHELTER, len(grid)-2)

def get_shortest_paths(grid):
    robots = get_robots(grid)
    shelters = get_shelters(grid)
    return sum(a_star(grid, (r,), (shelters[i],)) for i, r in enumerate(robots))

def get_shortest_paths_br(grid):
    robots = get_robots(grid)
    shelters = get_shelters(grid)
    return a_star(grid, robots, shelters)

l1 = 1
l2 = 1
for i, g in enumerate(GRIDS):
    v1 = get_shortest_paths(g)
    v2 = get_shortest_paths_br(g)
    print(f"Shortest path for grid {i+1}: {v1}, {v2}")
    l1 *= v1
    l2 *= v2

print(f"Part 1: {l1}, part 2: {l2}")
