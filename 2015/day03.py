from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

moves = data.strip()
directions = {'^': (-1,0), 'v': (1,0), '>': (0,1), '<': (0,-1)}

def deliver(n):
  positions = [(0, 0)] * n
  houses = {(0, 0)}
  for i, move in enumerate(moves):
    r, c = positions[i % n]
    dr, dc = directions[move]
    positions[i % n] = (r + dr, c + dc)
    houses.add(positions[i % n])
  return len(houses)

print(f"part 1: {deliver(1)}")
print(f"part 2: {deliver(2)}")

