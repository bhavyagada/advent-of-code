from pathlib import Path
from collections import Counter

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().split()[0] # split to remove newline

colors = 'roygbv'
color_index = {color: i for i, color in enumerate(colors)}
wheel_size = len(colors)

def get_total(instructions):
  total = 0
  pos = color_index['r']
  for color in instructions:
    next_pos = color_index[color]
    steps = next_pos - pos
    if steps <= 0: total += wheel_size
    total += steps
    pos = next_pos
  return total

print("part 1")
print(f"total distance: {get_total(instructions)}")

counts = Counter(instructions)
reds = 'r' * counts['r']
rest = ''.join(color * counts[color] for color in reversed(colors[1:]))
rearranged_instructions = reds + rest

print("part 2")
print(f"total distance: {get_total(rearranged_instructions)}")

