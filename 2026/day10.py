import math, heapq
from pathlib import Path
from collections import deque

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

regions = [region.splitlines() for region in data.split('\n\n')]
directions = ((0,1), (0,-1), (1,0), (-1,0))

def move(region, cell, delta):
  rows, cols = len(region), len(region[0])
  r, c = (x + y for x, y in zip(cell, delta))
  return (r, c) if 0 <= r < rows and 0 <= c < cols and region[r][c] != '#' else cell

def get_distances(region, shelters):
  dists = dict.fromkeys(shelters, 0)
  queue = deque(shelters)

  while queue:
    cell = queue.popleft()
    for delta in directions:
      if (neighbor := move(region, cell, delta)) not in dists:
        dists[neighbor] = dists[cell] + 1
        queue.append(neighbor)
  return dists

def astar(region, robots, shelters, dists):
  def heuristic(pos): return max(dists[cell] for cell in pos)

  best = {robots: 0}
  heap = [(heuristic(robots), 0, robots)]
  while heap:
    _, steps, pos = heapq.heappop(heap)
    if steps > best[pos]: continue
    if pos == shelters: return steps

    steps += 1
    for delta in directions:
      next_pos = frozenset(move(region, cell, delta) for cell in pos)
      if len(next_pos) == len(pos) and steps < best.get(next_pos, math.inf):
        best[next_pos] = steps
        heapq.heappush(heap, (steps + heuristic(next_pos), steps, next_pos))

part1 = part2 = 1
for region in regions:
  robots = frozenset((r,c) for r, row in enumerate(region) for c, ch in enumerate(row) if ch == '@')
  shelters = {(r,c) for r, row in enumerate(region) for c, ch in enumerate(row) if ch == 'S'}
  dists = get_distances(region, shelters)

  part1 *= sum(dists[cell] for cell in robots)
  part2 *= astar(region, robots, shelters, dists)

print(f"part 1: {part1}")
print(f"part 2: {part2}")

