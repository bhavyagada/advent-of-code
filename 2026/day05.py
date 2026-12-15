from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

buttons = [button.strip('[]') for button in data.split()]

def press(button, num):
  if button.isdigit(): return int(str(num) + button)
  if button[0] == '*': return num * int(button[1:])
  if button[0] == '/': return num // int(button[1:])
  if '->' in button: return int(str(num).replace(button[0], button[-1]))
  if button == 'bksp': return num // 10
  if button == 'oct': return int(oct(num)[2:])

seen = set()
stack = [(0,0)]
while stack:
  num, presses = stack.pop()
  seen.add(num)
  if presses == 3: continue
  stack.extend((press(button, num), presses + 1) for button in buttons)

print(f"part 1: {sum(seen)}")

seen = set()
stack = [0]
while stack:
  num = stack.pop()
  if num > 9999 or num in seen: continue
  seen.add(num)
  stack.extend(press(button, num) for button in buttons)

print(f"part 2: {sum(seen)}")

