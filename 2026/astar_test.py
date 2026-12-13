import astar
from pathlib import Path

grid = Path("./astar_test.dat").read_text().splitlines()

start = None
goal = None

for y, row in enumerate(grid):
    for x, c in enumerate(row):
        if c == "S":
            start = (x, y)
        if c == "G":
            goal = (x, y)

x, y = start
row = list(grid[y])
row[x] = "."
grid[y] = "".join(row)
x, y = goal
row = list(grid[y])
row[x] = "."
grid[y] = "".join(row)

path = astar.solve(grid, start, goal, astar.manhattan)

print(path)

for x, y in path:
    row = list(grid[y])
    row[x] = "*"
    grid[y] = "".join(row)

print("\n".join(grid))
