import math
from pathlib import Path
from collections import deque

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
grid = input_file.read_text().strip().split('\n\n')

#grid = [[
#  "###################",
#  "#@#...#@....#@....#",
#  "#.#.#.#.###.#.#####",
#  "#...#.#.#.#.#.#...#",
#  "#.#####.#.#.#.#.#.#",
#  "#....S#...#S#...#S#",
#  "###################"
#]]

directions = [(0,1), (0,-1), (1,0), (-1,0)]
distances = []
for region in grid:
  subgrid = region.split()
  rows, cols = len(subgrid), len(subgrid[0])

  seen = {(r,c) for r in range(rows) for c in range(cols) if subgrid[r][c] == '@'}
  queue = deque((r,c,0) for r, c in seen) # row, col, steps
  total = 0
  while queue:
    r, c, steps = queue.popleft()
    if subgrid[r][c] == 'S':
      total += steps

    for dr, dc in directions:
      nr, nc = r + dr, c + dc
      if 0 <= nr < rows and 0 <= nc < cols and subgrid[nr][nc] != '#' and (nr,nc) not in seen:
        seen.add((nr,nc))
        queue.append((nr, nc, steps + 1))
  distances.append(total)

print("part 1")
print(math.prod(distances))

