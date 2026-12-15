import heapq
from math import inf
from pathlib import Path
from itertools import batched, combinations
from collections import deque

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

schematic = data.split('\n\n')
recursive, mundane = {}, {}
for name, r, m in batched(schematic, 3):
  name = name.split('"')[1]
  recursive[name] = r.split()
  mundane[name] = m.split()

transitions = {'l': (0,-1,'r'), 'r': (0,1,'l'), 't': (-1,0,'b'), 'b': (1,0,'t')}

def dijkstra(grid, start, depth):
  H, W = len(grid), len(grid[0])
  distances = {start: 0}
  pq = [(0, start)]
  while pq:
    dist, state = heapq.heappop(pq)
    if dist > distances[state]: continue
    r, c, d = state

    # neighbors in current room
    neighbors = [((r,c,n),depth[grid[r][c]][tuple(sorted((n,d)))]) for n in transitions if n != d]

    # neighbors in adjacent room
    dr, dc, opp = transitions[d]
    nr, nc = r + dr, c + dc
    if 0 <= nr < H and 0 <= nc < W: neighbors.append(((nr, nc, opp), 1))

    for neighbor, cost in neighbors:
      if distances.get(neighbor, inf) > dist + cost:
        distances[neighbor] = dist + cost
        heapq.heappush(pq, (distances[neighbor], neighbor))
  return distances

def bfs(grid, start):
  H, W = len(grid), len(grid[0])
  distances = {start: 0}
  queue = deque([start])
  while queue:
    r, c = queue.popleft()
    for dr, dc, _ in transitions.values():
      nr, nc = r + dr, c + dc
      if 0 <= nr < H and 0 <= nc < W and (nr, nc) not in distances and grid[nr][nc] != '#':
        distances[nr, nc] = distances[r, c] + 1
        queue.append((nr, nc))
  return distances

costs = {}
for i in range(10):
  next_costs = {}
  for name, grid in (recursive if i else mundane).items():
    H, W = len(grid), len(grid[0])
    doors = {'b': (H-1, W//2), 'l': (H//2, 0), 'r': (H//2, W-1), 't': (0, W//2)}
    if i: doors = {d: (*coord,d) for d, coord in doors.items()}

    dist = {d: dijkstra(grid,pos,costs) if i else bfs(grid,pos) for d,pos in doors.items()}
    next_costs[name] = {(s,e): dist[s].get(doors[e], inf) for s,e in combinations(doors, 2)}
  costs = next_costs

print(f"part 1: {costs['T']['l', 'r']}")

