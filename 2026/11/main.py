import pytest
import sys

INITIAL_VALUE = 2026

def execute_instruction(accumulator, input_line):
    match input_line.split():
        # acc = acc + X if acc < Y
        case "acc", "=", "acc" , "+", value, "if", "acc", "<", limit:
            return accumulator + int(value) if accumulator < int(limit) else accumulator
        # acc = acc + X if acc > Y
        case "acc", "=", "acc" , "+", value, "if", "acc", ">", limit:
            return accumulator + int(value) if accumulator > int(limit) else accumulator
        # acc = acc + X
        case "acc", "=", "acc" , "+", value:
            return accumulator + int(value)
        # acc = X - acc if acc < Y
        case "acc", "=", value, "-", "acc", "if", "acc", "<", limit:
            return int(value) - accumulator if accumulator < int(limit) else accumulator
        # acc = X - acc if acc > Y
        case "acc", "=", value, "-", "acc", "if", "acc", ">", limit:
            return int(value) - accumulator if accumulator > int(limit) else accumulator
        # acc = X - acc
        case "acc", "=", value , "-", "acc":
            return int(value) - accumulator
        case _:
            raise ValueError(f"Invalid instruction {input_line}")

def part_1(input_text:str):
    acc = INITIAL_VALUE
    for instruction in input_text.splitlines():
        acc = execute_instruction(acc, instruction)
    return acc

def part_2(input_text:str):
    pass

# Test
@pytest.fixture
def sample_input():
    return """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

@pytest.mark.parametrize(
        "acc, instruction, expected",
        [
            (42, 'acc = acc + 10', 52),
            (42, 'acc = acc + -10', 32),
            (42, 'acc = 10 - acc', -32),
            (42, 'acc = acc + 10 if acc < 10', 42),
            (42, 'acc = acc + 10 if acc > 50', 42),
            (42, 'acc = 10 - acc if acc < 10', 42),
            (42, 'acc = 10 - acc if acc > 50', 42),
        ]
)
def test_execute_instruction(acc, instruction, expected):
    assert expected == execute_instruction(acc, instruction)

# @pytest.mark.skip
def test_part_1(sample_input):
    assert 3545 == part_1(sample_input)

@pytest.mark.skip
def test_part_2(sample_input):
    assert None == part_2(sample_input)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    with open(filename) as file:
        input_text = file.read()

    print(f"Part 1: {part_1(input_text)}")
    print(f"Part 2: {part_2(input_text)}")