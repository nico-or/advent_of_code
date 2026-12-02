import sys

VALUES = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
VALUE_COUNT = len(VALUES)
INITIAL_POS = 0

filename = sys.argv[1]

print(f"filename: {filename}")

with open(filename) as file:
    input_str = file.read().strip()

instructions = [char for char in input_str]

distance = 0
pos = INITIAL_POS

for char in instructions:
    value = VALUES[char]

    if value > pos:
        distance += value - pos
        pos = value
    else:
        distance += VALUE_COUNT - (pos - value)
        pos = value

print(f""" Part 1
--------
instructions: {input_str}
distance: {distance}""")