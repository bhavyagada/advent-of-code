from pathlib import Path
from collections import defaultdict

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
grid = input_file.read_text().split()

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

# TODO: part 2

test = [
  '.#...',
  '....#',
  '.....',
  '#....',
  '...#.'
]

all_trees = 0

print("part 2")
print(f"total trees (including rotated): {all_trees}")

