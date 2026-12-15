from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

dimensions = [sorted(map(int, size.split("x"))) for size in data.splitlines()]

total_paper = sum(2 * (l*w + w*h + h*l) + l*w for l, w, h in dimensions)
total_ribbon = sum(2*l + 2*w + l*w*h for l, w, h in dimensions)

print(f"part 1: {total_paper}")
print(f"part 2: {total_ribbon}")

