from pathlib import Path
from collections import defaultdict, deque

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().split()

graph = defaultdict(set)
for line in instructions:
  # tuple unpacking implicitly asserts len(line.split('-')) == 2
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

  # BFS visits nodes in increasing order of distance,
  # so the last node always has the maximum distance
  return dist[u]

eccentricity = {u: bfs(u) for u in graph}
radius = min(eccentricity.values())
center = {u for u, e in eccentricity.items() if e == radius}
assert len(center) == 1

print("part 1")
print(center)

