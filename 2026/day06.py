from pathlib import Path
from collections import defaultdict, deque

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

graph = defaultdict(set)
for line in instructions:
  u, nodes = line.split('-')
  u = int(u)
  for v in map(int, nodes.split(',')):
    graph[u].add(v)
    graph[v].add(u)

def bfs(start):
  dist = {start: 0}
  queue = deque([start])

  while queue:
    u = queue.popleft()
    for v in graph[u]:
      if v not in dist:
        dist[v] = dist[u] + 1
        queue.append(v)

  return dist

eccentricity = {u: max(bfs(u).values()) for u in graph}
radius = min(eccentricity.values())
center = {u for u, e in eccentricity.items() if e == radius}
assert len(center) == 1

print("part 1")
print(center)

anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
corners = [u for u in graph if len(graph[u]) == 2]
dists = {u: bfs(u) for u in corners}
side = min(dists[corners[0]][u] for u in corners[1:])

def find_coords(target, ax, ay):
  for left in corners:
    neighbors = [u for u in corners if dists[left][u] == side]
    for right in neighbors:
      positions = {}
      for u in [*anchors, target]:
        # both distances together cover (side + 2*y)
        # relative distances cancel out side (2*dy)
        dl = dists[left][u] - dists[left][1]
        dy = (dl + dists[right][u] - dists[right][1]) // 2
        dx = dl - dy
        positions[u] = (ax + dx, ay + dy)

      if all(positions[u] == anchors[u] for u in anchors):
        return positions[target]

print("part 2")
print(find_coords(2026, *anchors[1]))

