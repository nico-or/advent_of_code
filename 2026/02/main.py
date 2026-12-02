import sys

VALUES = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
VALUE_COUNT = len(VALUES)
INITIAL_POS = 'r'

filename = sys.argv[1]

print(f"filename: {filename}")

with open(filename) as file:
    input_str = file.read().strip()

instructions = [char for char in input_str]

def calculate_distance(start_position, end_position):
    start_value = VALUES[start_position]
    end_value = VALUES[end_position]

    if end_value > start_value:
        return end_value - start_value
    else:
        return VALUE_COUNT - (start_value - end_value)

def program_distance(instructions):
    total_distance = 0
    current_position = INITIAL_POS

    for next_position in instructions:
        total_distance += calculate_distance(current_position, next_position)
        current_position = next_position

    return total_distance

print(f""" Part 1
--------
instructions: {input_str}
distance: {program_distance(instructions)}""")
