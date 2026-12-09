import math
from pathlib import Path

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

seed, start, length = [line.split(':')[1].strip() for line in instructions]
start, length = int(start), int(length)

def password(start):
  n = len(seed)
  def char_at(index):
    while index >= n:
      # invert block start index = n + i*(i+1)/2 (triangular number)
      # index-n = i*(i+1)/2
      # 2*(index-n) = i^2 + i (multiply by 2)
      # 8*(index-n)+1 = (2*i+1)^2 (multiply by 4, add 1, factor)
      i = (math.isqrt(8 * (index - n) + 1) - 1) // 2
      block = n + i * (i + 1) // 2
      offset = index - block
      index = 2 * i - offset
    return seed[index]
  return ''.join(char_at(i) for i in range(start - 1, start + length - 1))

print("part 1")
print("password:", password(start))

print("part 2")
print("password:", password(start + 10**14))

