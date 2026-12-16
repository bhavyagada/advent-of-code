import hashlib
from itertools import count
from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

prefix = data.strip()

for p1 in count(1):
  if hashlib.md5(f'{prefix}{p1}'.encode()).hexdigest().startswith('00000'):
    break
print(f"part 1: {p1}")

for p2 in count(p1):
  if hashlib.md5(f'{prefix}{p2}'.encode()).hexdigest().startswith('000000'):
    break
print(f"part 2: {p2}")

