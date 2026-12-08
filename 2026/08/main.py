import pytest
import sys

def parse_input_text(input_text:str) -> tuple[str, int, int]:
    lines = input_text.splitlines()
    return (
        lines[0].split(': ')[1],
        int(lines[1].split(': ')[1]),
        int(lines[2].split(': ')[1]),
    )

def extend_seed(seed:str, iteration:int) -> str:
    slice_start = -1 * len(seed) + (iteration - 2)
    slice_end = slice_start + iteration
    rev_segment = seed[slice_end:slice_start:-1]

    return seed + rev_segment

def seed_length_at_iteration(seed:str, iteration:int)-> int:
    "length of seed at a particular iteration"
    return len(seed) + iteration * (1 + iteration) // 2

def iteration_for_position(position:int, seed:str) -> int:
    iteration = 0
    while position > seed_length_at_iteration(seed, iteration):
        iteration += 1

    return iteration

def character_for_position(position:int, seed:str) -> str:
    "return character at position (index + 1)"

    if position < len(seed):
        return seed[position - 1]
    else:
        iteration_number = iteration_for_position(position, seed)
        iteration_length = seed_length_at_iteration(seed, iteration_number)
        
        # Revert the position number to find source position
        offset = -1 * position + iteration_length # distance from position == iteration
        last_position = iteration_number + offset

        return character_for_position(last_position, seed)

def solve(input_text, offset:int) -> str:
    seed, pwd_start, pwd_len = parse_input_text(input_text)
    
    pwd_start += offset
    pwd_end = pwd_start + pwd_len

    chars = [character_for_position(pos, seed) for pos in range(pwd_start, pwd_end)]
    
    return ''.join(chars)

def part_1(input_text:str) -> str:
    offset = 0
    return solve(input_text, offset)


def part_2(input_text:str) -> str:
    offset = 100_000_000_000_000
    return solve(input_text, offset)

# Test
@pytest.fixture()
def sample_input():
    input_text = """Seed: abcde
Password start: 60
Password length: 8"""

    return input_text

def test_parse_input_text(sample_input):
    output = parse_input_text(sample_input)
    expected = ("abcde", 60, 8)
    assert expected == output

@pytest.mark.parametrize(
        "seed, iteration, expected",
        [
            ("abcde", 1, "abcdea"),
            ("abcdea", 2, "abcdeacb"),
            ("abcdeacb", 3, "abcdeacbedc"),
        ]
)
def test_extend_seed(seed, iteration, expected):
    assert expected == extend_seed(seed, iteration)

@pytest.mark.parametrize(
        "seed, iteration, expected",
        [
            ("abcde", 1, 6),
            ("abcde", 2, 8),
            ("abcde", 3, 11),
        ]
)
def test_seed_length_at_iteration(seed, iteration, expected):
    assert expected == seed_length_at_iteration(seed, iteration)

@pytest.mark.parametrize(
        "seed, position, expected",
        [
            ("abcde", 1, 0),
            ("abcde", 5, 0),
            ("abcde", 6, 1),
            ("abcde", 12, 4),
        ]
)
def test_iteration_for_position(seed, position, expected):
    assert expected == iteration_for_position(position, seed)

@pytest.mark.parametrize(
        "seed, position, expected",
        [
            ("abcde", 1, 'a'),
            ("abcde", 5, 'e'),
            ("abcde", 6, 'a'),
            ("abcde", 12, 'c'),
        ]
)
def test_character_for_position(seed, position, expected):
    assert expected == character_for_position(position, seed)

@pytest.mark.skip
def test_part_1(sample_input):
    assert "dceacbed" == part_1(sample_input)

@pytest.mark.skip
def test_part_2(sample_input):
    assert "edebcaac" == part_2(sample_input)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    with open(filename) as file:
        input_text = file.read()

    print(f"Part 1: {part_1(input_text)}")
    print(f"Part 2: {part_2(input_text)}")