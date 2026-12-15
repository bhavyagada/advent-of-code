from pathlib import Path
from itertools import accumulate

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

instructions = data.strip()
steps = [1 if paren == '(' else -1 for paren in instructions]
position = next(i for i, floor in enumerate(accumulate(steps), start=1) if floor == -1)

print(f"part 1: {sum(steps)}")
print(f"part 2: {position}")

