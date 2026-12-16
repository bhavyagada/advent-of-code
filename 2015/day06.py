import re
from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

instructions = []
for line in data.splitlines():
  cmd = re.match(r'[a-z ]+', line)[0].strip()
  coords = map(int, re.findall(r'\d+', line))
  instructions.append((cmd, *coords))

lights = [[0] * 1000 for _ in range(1000)]
for cmd, x1, y1, x2, y2 in instructions:
  s = slice(y1, y2 + 1)
  for row in lights[x1:x2 + 1]:
    if cmd == 'turn on': row[s] = [1] * (y2 - y1 + 1)
    elif cmd == 'turn off': row[s] = [0] * (y2 - y1 + 1)
    elif cmd == 'toggle': row[s] = [1 - x for x in row[s]]

print(f"part 1: {sum(map(sum, lights))}")

lights = [[0] * 1000 for _ in range(1000)]
for cmd, x1, y1, x2, y2 in instructions:
  s = slice(y1, y2 + 1)
  for row in lights[x1:x2 + 1]:
    if cmd == 'turn on': row[s] = [x + 1 for x in row[s]]
    elif cmd == 'turn off': row[s] = [x - 1 if x else 0 for x in row[s]]
    elif cmd == 'toggle': row[s] = [x + 2 for x in row[s]]

print(f"part 2: {sum(map(sum, lights))}")

