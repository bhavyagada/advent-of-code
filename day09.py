from pathlib import Path

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
grid = input_file.read_text().splitlines()
grid = {(r, c): t for r, row in enumerate(grid) for c, t in enumerate(row)}

traces = {'|': 'NS', '-': 'WE', 'F': 'SE', '7': 'SW', 'L': 'NE', 'J': 'NW'}
times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
directions = {'N': (-1, 0), 'S': (1, 0), 'W': (0, -1), 'E': (0, 1)}
reverse = {'N': 'S', 'S': 'N', 'W': 'E', 'E': 'W'}

queue = {cell for cell, trace in grid.items() if trace == '.'}
while queue:
  r, c = queue.pop()
  possible = set(traces)
  neighbors = set()

  for d, (dr, dc) in directions.items():
    cell = (r + dr, c + dc)
    if (neighbor := grid.get(cell, '#')) == '.':
      neighbors.add(cell)
    else:
      connects = reverse[d] in traces.get(neighbor, '')
      possible = {t for t in possible if (d in traces[t]) == connects}

  if len(possible) == 1:
    grid[(r, c)] = possible.pop()
    queue.update(neighbors)

total_time = sum(times.get(t, 0) * (1 + r + 1000 * c) for (r, c), t in grid.items())

print("part 1")
print(total_time)

