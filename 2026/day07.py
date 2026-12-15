import re, math
from pathlib import Path
from dataclasses import dataclass
from fractions import Fraction

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

@dataclass
class Eq:
  coeffs: dict[str, int]
  rhs: tuple[int, int]

  def __sub__(self, other):
    coeffs = {}
    for var in self.coeffs.keys() | other.coeffs.keys():
      if (sub := self.coeffs.get(var, 0) - other.coeffs.get(var, 0)) != 0:
        coeffs[var] = sub
    x = self.rhs[0] - other.rhs[0]
    y = self.rhs[1] - other.rhs[1]
    return Eq(coeffs, (x, y))

  def __mul__(self, factor):
    coeffs = {k: v * factor for k,v in self.coeffs.items()}
    x, y = self.rhs
    return Eq(coeffs, (x * factor, y * factor))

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

# parser
equations = []
for line in instructions:
  if 'is at' in line:
    point, coords = map(str.strip, line.split('is at'))
    x, y = map(int, coords.split(','))
    equations.append(Eq({point: 1}, (x, y)))
  elif 'from' in line:
    point, offset, anchor = map(str.strip, re.split(r'is|from', line))
    dx, dy = map(int, offset.split(','))
    equations.append(Eq({point: 1, anchor: -1}, (dx, dy)))
  elif 'between' in line:
    point, a, b = map(str.strip, re.split(r'is between|and', line))
    equations.append(Eq({point: 2, a: -1, b: -1}, (0, 0)))

def solve(target):
  variables = {var for eq in equations for var in eq.coeffs}
  # eliminate all other variables first to isolate target
  order = list(variables - {target}) + [target]
  reduced = forward_eliminate(equations, order)

  for eq in reversed(reduced):
    if eq.coeffs.keys() == {target}:
      x, y = eq.rhs
      c = eq.coeffs[target]
      return Fraction(x, c), Fraction(y, c)

print("part 1")
print(*solve('SHOVEL'), sep=',')

print("part 2")
print(*solve('X'), sep=',')

