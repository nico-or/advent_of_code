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

def tally_array(array):
    memory = {}

    for value in array:
        if value not in memory:
            memory[value] = 1
        else:
            memory[value] += 1
    
    return memory

def sort_instructions(instructions):
    tally = tally_array(instructions)

    current_position = INITIAL_POS
    sorted_instructions = []

    while True:
        repeats = tally.pop(current_position, 0)
        for _ in range(0, repeats):
            sorted_instructions.append(current_position)

        remaining_positions = tally.keys()
        sorted_positions = sorted(remaining_positions, key= lambda next_pos : calculate_distance(current_position, next_pos))

        if sorted_positions == []:
            break
        current_position = sorted_positions[-1]

    return sorted_instructions

sorted_instructions = sort_instructions(instructions)

print(f""" Part 2
--------
default instructions: {input_str}
 sorted instructions: {''.join(sorted_instructions)}
distance: {program_distance(instructions)}""")
