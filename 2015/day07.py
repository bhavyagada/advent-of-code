from pathlib import Path
from functools import cache

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

signals = data.splitlines()
wires = {wire: expr.split() for expr, wire in (s.split(' -> ') for s in signals)}
mask = (1 << 16) - 1

@cache
def dfs(wire):
  if wire.isdigit(): return int(wire)
  match wires[wire]:
    case [x]: return dfs(x)
    case ['NOT', x]: return ~dfs(x) & mask
    case [x, 'AND', y]: return dfs(x) & dfs(y)
    case [x, 'OR', y]: return dfs(x) | dfs(y)
    case [x, 'RSHIFT', y]: return dfs(x) >> dfs(y)
    case [x, 'LSHIFT', y]: return (dfs(x) << dfs(y)) & mask

wire_a = dfs('a')
print(f"part 1: {wire_a}")

dfs.cache_clear()
wires['b'] = [str(wire_a)]
print(f"part 2: {dfs('a')}")

