import math
from pathlib import Path
from collections import Counter

input_file = Path(__file__).with_name('input.txt')
ids = list(map(int, input_file.read_text().split()))

ordered_counts = Counter(ids).most_common()

# most common ids
most_prod = math.prod(item[0] for item in ordered_counts[:3])
print(f"product of three most common ids: {most_prod}")

# least common ids
least_prod = math.prod(item[0] for item in ordered_counts[-3:])
print(f"product of three least common ids: {most_prod}")

