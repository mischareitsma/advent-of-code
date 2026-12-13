# A* algorithm
import heapq

from functools import cache

@cache
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def solve(grid, start, goal, h):
    if not h:
        h = manhattan

    height = len(grid)
    width = len(grid[0])

    MAX = float("inf")

    def adjacent(pos):
        x, y = pos

        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx = x + dx
            ny = y + dy

            if (
                (0 <= nx < width) and (0 <= ny < height)
                and grid[ny][nx] != "#"
            ):
                yield (nx ,ny)

    open_set = []
    came_from = {}

    g = {start: 0}

    open_set = [( h(start, goal), g[start], start)]

    while open_set:
        _, curr_g, curr_pos = heapq.heappop(open_set)

        # Skip outdated entries from the priority queue.
        if curr_g < g[curr_pos]:
            continue

        if curr_pos == goal:
            path = [curr_pos]
            while curr_pos in came_from:
                curr_pos = came_from[curr_pos]
                path.append(curr_pos)

            return path[::-1]

        # Explore neighbors:
        for adj_pos in adjacent(curr_pos):
            adj_g = curr_g + 1

            if adj_g < g.get(adj_pos, MAX):
                g[adj_pos] = adj_g
                came_from[adj_pos] = curr_pos
                adj_f = adj_g + h(adj_pos, goal)
                heapq.heappush(open_set, (adj_f, adj_g, adj_pos))

    return []
