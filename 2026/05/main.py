import pathlib
import pytest
import re
import sys

def read_input_file(filename):
    with open(filename) as file:
        return file.read()

def parse_input_text(input_text) -> list[str]:
    "returns a list of the text inside every button."
    BUTTON_REGEX = r"\[(.+?)\]"
    return re.findall(BUTTON_REGEX, input_text)

def generate_permutations(instructions: list[str]) -> list[list[str]]:
    output = []

    for i1 in instructions:
        for i2 in instructions:
            for i3 in instructions:
                output.append([i1, i2, i3])
    
    return output

def press_button(value: int, button: str) -> int:
    if re.match(r"^\d$", button):
        return value * 10 + int(button)
    elif re.match(r"\*\d", button):
        return value * int(button[1])
    elif re.match(r"/\d", button):
        return value // int(button[1])
    elif re.match(r"\d->\d", button):
        return int(str(value).replace(button[0],button[3]))
    elif re.match(r"oct", button):
        return int(f"{value:o}")
    elif re.match(r"bksp", button):
        return value // 10
    else:
        raise ValueError

def execute_sequence(sequence: list[str]) -> list[int]:
    current_value = 0
    output = [current_value]

    for instruction in sequence:
        current_value = press_button(current_value, instruction)
        output.append(current_value)

    return output

def part_1(filename):
    input_text = read_input_file(filename)
    instructions = parse_input_text(input_text)
    sequences = generate_permutations(instructions)
    seq_numbers = [execute_sequence(seq) for seq in sequences]
    all_numbers = [e for seq in seq_numbers for e in seq ]
    unique_numbers = set(all_numbers)

    print(unique_numbers)

    return sum(unique_numbers)

def part_2(filename):
    pass

# Test

@pytest.fixture
def sample_input():
    return "[9] [*9] [/2] [1->9] [oct] [bksp]"

def test_parse_input(sample_input):
    expected = ['9', '*9', '/2', '1->9', 'oct', 'bksp']
    assert expected == parse_input_text(sample_input)

def test_generate_permutations():
    input = ['9', '*9']
    expected = [
        [ '9',  '9',  '9'],
        [ '9',  '9', '*9'],
        [ '9', '*9',  '9'],
        ['*9',  '9',  '9'],
        [ '9', '*9', '*9'],
        ['*9',  '9', '*9'],
        ['*9', '*9',  '9'],
        ['*9', '*9', '*9'],
    ]

    assert expected.sort() == generate_permutations(input).sort()

@pytest.mark.parametrize(
        "value, button, expected",
        [
            (0, '3', 3), (3, '3', 33),
            (0, '*9', 0), (11, '*9', 99),
            (0, '/7', 0), (118, '/7', 16),
            (0, '1->8', 0), (21, '1->8', 28),
            (123, 'oct', 173), (173, 'oct', 255),
            (0, 'bksp', 0), (26, 'bksp', 2),
        ]
    )
def test_press_button(value, button, expected):
    assert expected == press_button(value, button)

@pytest.mark.parametrize(
        'sequence,expected',
        [
            (['9', '*9', 'oct'], [0, 9, 81, 121])
        ]
    )
def test_execute_sequence(sequence, expected):
    assert expected == execute_sequence(sequence)

def test_part_1():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert 4268 == part_1(filename)

@pytest.mark.skip()
def test_part_2():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert None == part_2(filename)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")