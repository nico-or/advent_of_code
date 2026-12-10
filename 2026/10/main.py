import pytest
import sys
import collections
import math
import queue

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

# Gets stuck on local minimum
# First sample, 2nd Maze, robot gets stuck on (5,9)
def manhattan_distance(position_1:tuple[int, int], position_2:tuple[int, int]) -> int:
    x1, y1 = position_1
    x2, y2 = position_2
    return abs(x2 - x1) + abs(y2 - y1)

def calculate_all_distances(maze):
    """Calculate distance from every location to it's shelter"""
    output = dict()
    queue = collections.deque()
    visited = set()

    for exit in shelter_positions(maze):
        queue.append((exit, 0))

    while len(queue) > 0:
        cur_pos, cur_dist = queue.popleft()
        visited.add(cur_pos)
        output[cur_pos] = cur_dist
        for next_pos in neighbors(cur_pos):
            if maze[next_pos ] != '#' and (next_pos not in visited):
                queue.append((next_pos, cur_dist + 1))

    return output

def part_2(input_text:str):
    output = 1

    for maze_index, maze in enumerate(parse_input_text(input_text)):
        print(f"Maze #{maze_index + 1}")
        distance_memo = calculate_all_distances(maze)

        starts = robot_positions(maze)
        exits  = shelter_positions(maze)

        # sort start and end positions to decide which robot goes to which exit
        # this is only possible thanks to the input shape, 
        # otherwise a regular BFS would be needed before hand to build the pairs
        start_positions = tuple(sorted(list(starts)))
        end_positions = tuple(sorted(list(exits)))
        actual_distance = 0
        estimated_distance = 0
        visited = set()

        # Min queue, use (estimated_distance, actual_distance, [positions], [target]) for items
        min_queue = queue.PriorityQueue()

        min_queue.put((
            estimated_distance,
            actual_distance,
            start_positions,
            end_positions,
        ))

        while not min_queue.empty():
            estimated_distance, actual_distance, current_positions, target_positions = min_queue.get()

            if current_positions == target_positions:
                output *= actual_distance
                print(f"[SOLVED] Distance: {actual_distance}")
                break # exit while loop, go to next maze

            # print(f"estimated_distance: {estimated_distance}")
            # print(f"actual_distance:    {actual_distance}")
            # print(f"current_positions: {current_positions}")
            # print(f"target_positions:  {target_positions}")
            # print(f"---")
            
            for offset in ORTHOGONAL_OFFSETS:
                dx, dy = offset
                new_actual_distance = actual_distance + 1
                new_current_positions = []

                for position in current_positions:
                    x, y = position
                    next_position = (x + dx, y + dy)
                    # noop if walk into a wall
                    if maze[next_position] != '#':
                        new_current_positions.append(next_position)
                    else:
                        new_current_positions.append(position)
                new_current_positions = tuple(new_current_positions)

                if new_current_positions in visited:
                    continue

                new_estimated_distance = max([
                    new_actual_distance + distance_memo[pos]
                    for pos in new_current_positions
                ])

                min_queue.put((
                    new_estimated_distance,
                    new_actual_distance,
                    new_current_positions,
                    end_positions,
                ))
                # marking when pushed reduces duplicates build-up
                visited.add(new_current_positions)

    return output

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