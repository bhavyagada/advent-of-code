import re
from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

instructions = data.splitlines()
operations = []
for line in instructions:
  expr, *condition = re.split(r' = | if ', line)[1:]
  left, op, right = expr.split()
  x = int(right if op == '+' else left)

  cmp = y = None
  if condition:
    _, cmp, y = condition[0].split()
    y = int(y)

  operations.append((op, x, cmp, y))

acc = 2026
for op, x, cmp, y in operations:
  if cmp == '<' and acc >= y: continue
  if cmp == '>' and acc <= y: continue
  acc = acc + x if op == '+' else x - acc

print(f"part 1: {acc}")

def merge_intervals(intervals):
  merged = []
  for start, end in sorted(intervals):
    if merged and start <= merged[-1][1] + 1:
      merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    else:
      merged.append((start, end))
  return merged

intervals = [(2026, 2026)]
for op, x, cmp, y in reversed(operations):
  new_intervals = []
  for start, end in intervals:
    prev_start, prev_end = (start - x, end - x) if op == '+' else (x - end, x - start)
    if cmp == '<':
      prev_end = min(prev_end, y - 1)
      start = max(start, y)
    elif cmp == '>':
      prev_start = max(prev_start, y + 1)
      end = min(end, y)

    if prev_start <= prev_end: new_intervals.append((prev_start, prev_end))
    if cmp and start <= end: new_intervals.append((start, end))

  intervals = merge_intervals(new_intervals)

count = sum(end - start + 1 for start, end in intervals)
print(f"part 2: {count}")

