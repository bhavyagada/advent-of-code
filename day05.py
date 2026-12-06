from pathlib import Path

import sys
sys.setrecursionlimit(20000) # hacks

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
buttons = input_file.read_text().split()
buttons = [b.strip('[]') for b in buttons]

def dfs(num, seen, presses):
  if num not in seen:
    seen.add(num)

  if presses == 3: return

  for b in buttons:
    if b.isdigit():
      dfs(int(str(num) + b), seen, presses + 1)
    elif b[0] == '*':
      dfs(num * int(b[1:]), seen, presses + 1)
    elif b[0] == '/':
      dfs(num // int(b[1:]), seen, presses + 1)
    elif '->' in b:
      dfs(int(str(num).replace(b[0], b[-1])), seen, presses + 1)
    elif b == 'bksp':
      dfs(num // 10, seen, presses + 1)
    elif b == 'oct':
      dfs(int(oct(num)[2:]), seen, presses + 1)

seen = set()
dfs(0, seen, 0)

print("part 1")
print(sum(seen))

def dfs(num, seen):
  if num > 9999 or num in seen: return
  seen.add(num)

  for b in buttons:
    if b.isdigit():
      dfs(int(str(num) + b), seen)
    elif b[0] == '*':
      dfs(num * int(b[1:]), seen)
    elif b[0] == '/':
      dfs(num // int(b[1:]), seen)
    elif '->' in b:
      dfs(int(str(num).replace(b[0], b[-1])), seen)
    elif b == 'bksp':
      dfs(num // 10, seen)
    elif b == 'oct':
      dfs(int(oct(num)[2:]), seen)

seen = set()
dfs(0, seen)

print("part 2")
print(sum(seen))

