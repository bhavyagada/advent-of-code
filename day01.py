import math
from pathlib import Path
from collections import Counter

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
ids = list(map(int, input_file.read_text().splitlines()))

ordered_counts = Counter(ids).most_common()

# most common ids
most_prod = math.prod(item[0] for item in ordered_counts[:3])
print(f"product of three most common ids: {most_prod}")

# least common ids
least_prod = math.prod(item[0] for item in ordered_counts[-3:])
print(f"product of three least common ids: {least_prod}")

