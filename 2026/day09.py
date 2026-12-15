from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

grid = data.splitlines()
rows, cols = len(grid), len(grid[0])

traces = {'|': 'NS', '-': 'WE', 'F': 'SE', '7': 'SW', 'L': 'NE', 'J': 'NW'}
times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
offsets = {'N': (-1, 0), 'S': (1, 0), 'W': (0, -1), 'E': (0, 1)}
opposite = dict(zip('NSWE', 'SNEW'))
connects = {d: {t for t in traces if d in traces[t]} for d in offsets}

board, neighbors = {}, {}
for r, row in enumerate(grid):
  for c, trace in enumerate(row):
    if trace == '#': continue
    choices = set(traces) if trace == '.' else {trace}
    adjacent = {}
    for d, (dr, dc) in offsets.items():
      nr, nc = r + dr, c + dc
      if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
        adjacent[d] = (nr, nc)
      else:
        choices -= connects[d]

    board[r, c] = choices
    neighbors[r, c] = adjacent

def propagate(board, queue):
  queue = set(queue)
  while queue:
    cell = queue.pop()
    choices = board[cell]

    for d, neighbor in neighbors[cell].items():
      options = board[neighbor]
      matching = connects[opposite[d]]

      if not options & matching:          # no common elements
        choices = choices - connects[d]
      elif options <= matching:           # is subset
        choices = choices & connects[d]

    if not choices: return False

    if choices != board[cell]:
      board[cell] = choices
      queue.update(neighbors[cell].values())

  return True

def has_subcycle(board):
  unseen = {cell for cell, choices in board.items() if len(choices) == 1}
  while unseen:
    start = cell = next(iter(unseen))
    prev = None
    size = 0
    while cell in unseen:
      unseen.remove(cell)
      size += 1

      d1, d2 = traces[next(iter(board[cell]))]
      nxt = neighbors[cell][d1]
      prev, cell = cell, neighbors[cell][d2] if nxt == prev else nxt

    if cell == start and size < len(board):
      return True
  return False

def dfs(board):
  if has_subcycle(board): return

  candidates = [cell for cell in board if len(board[cell]) > 1]
  cell = min(candidates, key=lambda cell: len(board[cell]), default=None)
  if cell is None: return board

  for trace in board[cell]:
    next_board = board.copy()
    next_board[cell] = {trace}
    if propagate(next_board, neighbors[cell].values()):
      if (result := dfs(next_board)) is not None:
        return result

def total_time(board):
  return sum(times[next(iter(opts))]*(1+r+1000*c) for (r,c),opts in board.items() if len(opts) == 1)

propagate(board, board)
print(f"part 1: {total_time(board)}")
print(f"part 2: {total_time(dfs(board))}")

