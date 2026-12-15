from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

grid = data.splitlines()
n = len(grid)

squares = 0
for r in range(n):
  for c in range(n):
    if grid[r][c] == '#':
      for length in range(1, n - max(r, c)):
        nr, nc = r + length, c + length
        if grid[nr][c] == grid[r][nc] == grid[nr][nc] == '#':
          squares += 1

print(f"part 1: {squares}")

rotated = 0
for r in range(n):
  for c in range(n):
    if grid[r][c] == '#':
      for length in range(2, n - r):
        for dr in range(1, length):
          dc = length - dr
          rr, rc = r + dr, c + dc             # right point
          lr, lc = r + dc, c - dr             # left point
          br, bc = r + dr + dc, c + dc - dr   # bottom point

          if all(0 <= v < n for v in (rr, rc, lr, lc, br, bc)):
            if grid[rr][rc] == grid[lr][lc] == grid[br][bc] == '#':
              rotated += 1

print(f"part 2: {squares + rotated}")

