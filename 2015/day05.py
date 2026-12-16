from pathlib import Path
from itertools import pairwise

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

strings = data.splitlines()

nice = 0
for string in strings:
  if any(pair in string for pair in ('ab', 'cd', 'pq', 'xy')):
    continue
  if not any(a == b for a, b in pairwise(string)):
    continue
  if sum(c in 'aeiou' for c in string) < 3:
    continue
  nice += 1

print(f"part 1: {nice}")

nice = 0
for string in strings:
  if not any(string.count(a + b) >= 2 for a, b in pairwise(string)):
    continue
  if not any(a == c for a, c in zip(string, string[2:])):
    continue
  nice += 1

print(f"part 2: {nice}")

