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

def safe_press_button(value, button, max_len):
    new_value = press_button(value, button)

    return new_value if len(str(new_value)) <= max_len else value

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

    MAX_DEPTH = 3

    visited = set()
    queue = [0]

    for _ in range(MAX_DEPTH):
        new_queue = []
        for value in queue:
            visited.add(value)
            for instruction in instructions:
                new_value = press_button(value, instruction)

                if not new_value in visited:
                    visited.add(new_value)
                    new_queue.append(new_value)
        
        queue = new_queue

    return sum(visited)

def part_2(filename):
    input_text = read_input_file(filename)
    instructions = parse_input_text(input_text)

    MAX_LEN = 4

    visited = set()
    queue = [0]

    while len(queue) > 0:
        new_queue = []
        for value in queue:
            visited.add(value)
            for instruction in instructions:
                new_value = safe_press_button(value, instruction, MAX_LEN)

                if not new_value in visited:
                    visited.add(new_value)
                    new_queue.append(new_value)
        
        queue = new_queue

    return sum(visited)

# Test

@pytest.fixture
def sample_input():
    return "[9] [*9] [/2] [1->9] [oct] [bksp]"

def test_parse_input(sample_input):
    expected = ['9', '*9', '/2', '1->9', 'oct', 'bksp']
    assert expected == parse_input_text(sample_input)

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

def test_safe_press():
    max_len = 4
    value = 8192
    button = '*2'
    output = safe_press_button(value, button, max_len)
    expected = value
    assert expected == output

def test_part_1():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert 4268 == part_1(filename)

def test_part_2():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert 35332647 == part_2(filename)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")