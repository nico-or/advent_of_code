import pytest
import sys
import collections
import math

def parse_input_text(input_text:str) -> tuple[str, int, int]:
    mazes_text = input_text.split("\n\n")
    return [parse_maze(maze_input) for maze_input in mazes_text]

def parse_maze(maze_input:str):
    return parse_grid(maze_input)

def parse_grid(input_text:str) -> dict[list[int, int], str]:
    output = {}

    for row_index, row in enumerate(input_text.splitlines()):
        for col_index, char in enumerate(row):
            key = (row_index, col_index)
            output[key] = char

    return output

ORTHOGONAL_OFFSETS = [
    (+1, +0),
    (-1, +0),
    (+0, +1),
    (+0, -1),
]
def neighbors(position: tuple[int, int], offsets=ORTHOGONAL_OFFSETS) -> list[tuple[int, int]]:
    output = set()
    x, y = position
    for dx, dy in offsets:
        output.add((x + dx, y + dy))
    return output

def char_positions(maze, char) -> list[tuple[int, int]]:
    output = set()

    for position, value in maze.items():
        if value == char:
            output.add(position)
    
    return output

def robot_positions(maze) -> list[tuple[int, int]]:
    return char_positions(maze, '@')

def shelter_positions(maze) -> list[tuple[int, int]]:
    return char_positions(maze, 'S')

def path_positions(maze) -> list[tuple[int, int]]:
    return char_positions(maze, '.')

def crystal_positions(maze) -> list[tuple[int, int]]:
    return char_positions(maze, '#')

def instruction_count(start, maze):
    deque = collections.deque()
    visited = set()
    deque.append((start, 0))

    while len(deque) > 0:
        current_position, distance = deque.popleft()
        visited.add(current_position)

        if maze[current_position] == 'S':
            return distance

        for next_position in neighbors(current_position):
            if maze[next_position] in set(['.', 'S']) and (next_position not in visited):
                deque.append((next_position, distance + 1))

def maze_cost(maze) -> int:
    return sum([
        instruction_count(start, maze)
        for start in robot_positions(maze)
    ])

def part_1(input_text:str):
    mazes = parse_input_text(input_text)
    return math.prod([maze_cost(maze) for maze in mazes])

def part_2(input_text:str):
    pass

# Test
@pytest.fixture
def small_maze_input():
    return """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################"""


def test_neighbors():
    position = (1,-2)
    expected = set([(2,-2), (0, -2), (1, -1), (1,-3)])
    assert expected == neighbors(position)

def test_robot_positions(small_maze_input):
    small_maze = parse_maze(small_maze_input)
    expected = set([(1,1), (1,7), (1,13)])
    assert expected == robot_positions(small_maze)

def test_shelter_positions(small_maze_input):
    small_maze = parse_maze(small_maze_input)
    expected = set([(5,5), (5,11), (5,17)])
    assert expected == shelter_positions(small_maze)

def test_maze_cost(small_maze_input):
    small_maze = parse_maze(small_maze_input)
    assert 28 == maze_cost(small_maze)

@pytest.mark.skip
def test_part_1(sample_input):
    assert None == part_1(sample_input)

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