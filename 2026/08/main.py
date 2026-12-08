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

def part_1(input_text:str) -> str:
    seed, pwd_start, pwd_len = parse_input_text(input_text)

    # minimum seed length required to fetch the full password
    min_seed_len = pwd_len + pwd_start

    iteration = 0
    while len(seed) < min_seed_len:
        iteration += 1
        seed = extend_seed(seed, iteration)

    return seed[pwd_start-1:][:pwd_len]


def part_2(input_text:str) -> str:
    pass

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

def test_part_1(sample_input):
    assert "dceacbed" == part_1(sample_input)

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