from pathlib import Path

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
instructions = input_file.read_text().splitlines()

seed, start, length = [line.split(':')[1].strip() for line in instructions]
start, length = int(start), int(length)

s = list(seed)
i = 0
while len(s) < start + length - 1:
  s.extend(s[i:2*i+1][::-1])
  i += 1
password = ''.join(s[start-1:start+length-1])

print("part 1")
print("password:", password)

