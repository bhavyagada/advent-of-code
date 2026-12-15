from pathlib import Path

fp = Path(__file__)
input_file = fp.parent/'inputs'/f'{fp.stem}.txt'
barcodes = input_file.read_text().splitlines()

def get_instruction_length(barcode):
  for length in range(1, len(barcode) + 1):
    slots = {}
    for i, char in enumerate(barcode):
      if char == '?': continue

      slot = i % length
      if slots.setdefault(slot, char) != char:
        break
    else:
      return length

print("part 1")
print(f"instructions: {sum(map(get_instruction_length, barcodes))}")

print("part 2")
print(f"instructions combined: {get_instruction_length(''.join(barcodes))}")

