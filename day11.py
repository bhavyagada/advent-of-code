import re
from pathlib import Path

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

acc = 2026
for line in instructions:
  expr, *condition = re.split(r'=|if', line)[1:]
  if condition:
    _, op, val = condition[0].split()
    if not (acc < int(val) if op == '<' else acc > int(val)): continue

  left, op, right = expr.split()
  left, right = (acc if x == 'acc' else int(x) for x in (left, right))

  acc = left + right if op == '+' else left - right

print("part 1")
print(acc)

