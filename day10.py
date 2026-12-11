import math, heapq
from pathlib import Path
from collections import deque

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
grid = input_file.read_text().split('\n\n')

DIRECTIONS = ((0,1), (0,-1), (1,0), (-1,0))

def move(region, cell, delta):
  rows, cols = len(region), len(region[0])
  r, c = (x + y for x, y in zip(cell, delta))
  return (r, c) if 0 <= r < rows and 0 <= c < cols and region[r][c] != '#' else cell

def get_distances(region, shelters):
  dists = dict.fromkeys(shelters, 0)
  queue = deque(shelters)

  while queue:
    cell = queue.popleft()
    for delta in DIRECTIONS:
      if (neighbor := move(region, cell, delta)) not in dists:
        dists[neighbor] = dists[cell] + 1
        queue.append(neighbor)
  return dists

def astar(region, robots, shelters, distances):
  def heuristic(pos): return max(distances[cell] for cell in pos)

  heap = [(heuristic(robots), 0, robots)]
  best = {robots: 0}

  while heap:
    _, steps, pos = heapq.heappop(heap)
    if steps > best[pos]: continue
    if pos == shelters: return steps

    steps += 1
    for delta in DIRECTIONS:
      next_pos = frozenset(move(region, cell, delta) for cell in pos)
      if len(next_pos) == len(pos) and steps < best.get(next_pos, math.inf):
        best[next_pos] = steps
        heapq.heappush(heap, (steps + heuristic(next_pos), steps, next_pos))

part1_prod = part2_prod = 1
regions = [subgrid.splitlines() for subgrid in grid]
for region in regions:
  robots = frozenset((r,c) for r, row in enumerate(region) for c, ch in enumerate(row) if ch == '@')
  shelters = {(r,c) for r, row in enumerate(region) for c, ch in enumerate(row) if ch == 'S'}
  distances = get_distances(region, shelters)

  part1_prod *= sum(distances[cell] for cell in robots)
  part2_prod *= astar(region, robots, shelters, distances)

print("part 1")
print(part1_prod)

print("part 2")
print(part2_prod)

