from pathlib import Path

fp = Path(__file__)
data = (fp.parent/'inputs'/f'{fp.stem}.txt').read_text()

barcodes = data.splitlines()

def get_instruction_length(barcode):
  for length in range(1, len(barcode) + 1):
    slots = {}
    for i, char in enumerate(barcode):
      if char != '?' and slots.setdefault(i % length, char) != char:
        break
    else:
      return length

print(f"part 1: {sum(map(get_instruction_length, barcodes))}")
print(f"part 2: {get_instruction_length(''.join(barcodes))}")

