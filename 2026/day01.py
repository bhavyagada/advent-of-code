import math
from pathlib import Path
from collections import Counter

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

ids = map(int, data.splitlines())
ranked = [item[0] for item in Counter(ids).most_common()]

print(f"part 1: {math.prod(ranked[:3])}")
print(f"part 2: {math.prod(ranked[-3:])}")

