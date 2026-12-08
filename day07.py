import re
from pathlib import Path
from collections import defaultdict

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

midpoint = defaultdict(set)
positions, offsets, between = {}, {}, {}
for line in instructions:
  if 'is at' in line:
    point, coords = map(str.strip, line.split('is at'))
    positions[point] = tuple(map(int, coords.split(',')))
  elif 'is' in line and 'from' in line:
    point, offset, anchor = map(str.strip, re.split(r'is|from', line))
    dx, dy = map(int, offset.split(','))
    offsets[point] = ((dx, dy), anchor)
  elif 'is between' in line:
    point, a, b = map(str.strip, re.split(r'is between|and', line))
    between[point] = pair = tuple(sorted((a, b)))
    midpoint[pair].add(point)

def dfs(point):
  if point in positions:
    return positions[point]

  if point in offsets:
    (dx, dy), anchor = offsets[point]
    ax, ay = dfs(anchor)
    positions[point] = (ax + dx, ay + dy)
    return positions[point]

  if point in between:
    a, b = between[point]
    x1, y1 = dfs(between[point][0])
    x2, y2 = dfs(between[point][1])
    positions[point] = ((x1 + x2) // 2, (y1 + y2) // 2)
    return positions[point]

print("part 1")
print(dfs('SHOVEL'))

