from pathlib import Path
from collections import Counter

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

instructions = data.strip()
colors = 'roygbv'
indices = {color: i for i, color in enumerate(colors)}

def get_distance(instructions):
  total = pos = 0
  for color in instructions:
    next_pos = indices[color]
    total += (next_pos - pos) % len(colors) or len(colors)
    pos = next_pos
  return total

print(f"part 1: {get_distance(instructions)}")

counts = Counter(instructions)
order = colors[0] + colors[1:][::-1]
rearranged = ''.join(color * counts[color] for color in order)

print(f"part 2: {get_distance(rearranged)}")

