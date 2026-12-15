import re, math
from pathlib import Path
from dataclasses import dataclass
from fractions import Fraction

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

instructions = data.splitlines()

@dataclass
class Eq:
  coeffs: dict[str, int]
  rhs: tuple[int, int]

  def __sub__(self, other):
    coeffs = {}
    for var in self.coeffs.keys() | other.coeffs.keys():
      if (c := self.coeffs.get(var, 0) - other.coeffs.get(var, 0)) != 0:
        coeffs[var] = c
    rhs = tuple(a - b for a, b in zip(self.rhs, other.rhs))
    return Eq(coeffs, rhs)

  def __mul__(self, factor):
    coeffs = {var: c * factor for var, c in self.coeffs.items()}
    rhs = tuple(v * factor for v in self.rhs)
    return Eq(coeffs, rhs)

  def eliminate(self, pivot, var):
    if var not in self.coeffs: return self
    c1, c2 = self.coeffs[var], pivot.coeffs[var]
    lcm = math.lcm(c1, c2)
    return self * (lcm // c1) - pivot * (lcm // c2)

def forward_eliminate(equations, variables):
  rows = equations.copy()
  pivots = []
  for var in variables:
    pivot = next((eq for eq in rows if var in eq.coeffs), None)
    if pivot is None: continue
    rows.remove(pivot)
    pivots.append(pivot)
    rows = [eq.eliminate(pivot, var) for eq in rows]
  return pivots + rows

equations = []
for line in instructions:
  if 'is at' in line:
    point, coords = line.split(' is at ')
    x, y = map(int, coords.split(','))
    equations.append(Eq({point: 1}, (x, y)))
  elif 'from' in line:
    point, offset, anchor = re.split(r' is | from ', line)
    dx, dy = map(int, offset.split(','))
    equations.append(Eq({point: 1, anchor: -1}, (dx, dy)))
  elif 'between' in line:
    point, a, b = re.split(r' is between | and ', line)
    equations.append(Eq({point: 2, a: -1, b: -1}, (0, 0)))

def solve(target):
  variables = {var for eq in equations for var in eq.coeffs}
  # eliminate all other variables first to isolate target
  order = list(variables - {target}) + [target]
  reduced = forward_eliminate(equations, order)

  for eq in reversed(reduced):
    if eq.coeffs.keys() == {target}:
      return tuple(Fraction(v, eq.coeffs[target]) for v in eq.rhs)

x, y = solve('SHOVEL')
print(f"part 1: {x},{y}")
x, y = solve('X')
print(f"part 2: {x},{y}")

