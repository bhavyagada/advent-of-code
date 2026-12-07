from pathlib import Path
from collections import defaultdict

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
grid = input_file.read_text().splitlines()

n = len(grid)

trees = 0
for row in range(n):
  for col in range(n):
    if grid[row][col] != '#': continue

    for length in range(1, n - max(row, col)):
      nr, nc = row + length, col + length
      if grid[nr][col] == grid[row][nc] == grid[nr][nc] == '#':
        trees += 1

print("part 1")
print(f"total trees: {trees}")

rotated = 0
for row in range(n):
  for col in range(n):
    if grid[row][col] != '#': continue

    for length in range(2, n - row):
      coords = range(1, length)
      rotated_coords = zip(coords, coords[::-1])

      for nr, nc in rotated_coords:
        rr, rc = (row + nr, col + nc) # right point
        lr, lc = (row + nc, col - nr) # left point
        dr, dc = (row + nr + nc, col - nr + nc) # diagonal point
        if not all(0 <= c < n for c in (rr, rc, lr, lc, dr, dc)): continue

        if grid[rr][rc] == grid[lr][lc] == grid[dr][dc] == '#':
          rotated += 1

print("part 2")
print(f"total trees (including rotated): {trees + rotated}")

