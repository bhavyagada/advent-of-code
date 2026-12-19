import ast, json
from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

strings = data.splitlines()

code = sum(map(len, strings))
memory = sum(len(ast.literal_eval(s)) for s in strings)
print(f"part 1: {code - memory}")

encoded = sum(len(json.dumps(s)) for s in strings)
print(f"part 2: {encoded - code}")

