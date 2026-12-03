import sys

def read_input_file(filename):
    with open(filename) as file:
        return file.read()

def parse_grid_to_array(input):
    lines = input.split("\n")
    return [[ char for char in line ] for line in lines]

def parse_grid_to_dict(input):
    dictionary = {}
    for row_index, row in enumerate(input.split("\n")):
        for col_index, char in enumerate(row):
            if char == '#':
                point = complex(row_index, col_index)
                dictionary[point] = True
    return dictionary

def parse_grid_to_set(input):
    positions = set()
    for row_index, row in enumerate(input.split("\n")):
        for col_index, char in enumerate(row):
            if char == '#':
                point = complex(row_index, col_index)
                positions.add(point)
    return positions

def aligned_square_corners(corner_1, corner_2):
    size = abs(corner_2 - corner_1)
    
    return [
        corner_1,
        corner_1 + complex(0,size),
        corner_1 + complex(size,0),
        corner_1 + complex(size, size)
    ]

def rotated_square_corners(corner_1, corner_2):
    vector = corner_2 - corner_1
    corner_3 = corner_2 + vector * complex(0, -1)
    corner_4 = corner_1 + vector * complex(0, -1)

    return [corner_1, corner_2, corner_3, corner_4,]

def posible_squares_1(grid):
    "Only grid-aligned squares are valid"
    output = []
    for curr_pos in grid:
        # point in the same row (real == real) and in a bigger column (imag > imag)
        next_corners = [ pos for pos in  grid if pos.real == curr_pos.real and pos.imag > curr_pos.imag ]

        for corner in next_corners:
            output.append(aligned_square_corners(curr_pos, corner))
    return output

def posible_squares_2(grid):
    "Rotated Squares are valid"
    output = []
    for curr_pos in grid:
        # point in the same or lower row (real >= real) and in a bigger column (imag > imag)
        next_corners = [ pos for pos in  grid if pos.real >= curr_pos.real and pos.imag > curr_pos.imag ]

        for corner in next_corners:
            output.append(rotated_square_corners(curr_pos, corner))
    
    return output

def square_in_grid(square, grid):
    return 4 == sum([pos in grid for pos in square])

def part_1(filename):
    _file_input = read_input_file(filename)
    _grid = parse_grid_to_set(_file_input)
    _posible_squares = posible_squares_1(_grid)
    _valid_squares_mask = [square_in_grid(square, _grid) for square in _posible_squares]
    _valid_squares_sum = sum(_valid_squares_mask)

    return _valid_squares_sum

def part_2(filename):
    _file_input = read_input_file(filename)
    _grid = parse_grid_to_set(_file_input)
    _posible_squares = posible_squares_2(_grid)
    _valid_squares_mask = [square_in_grid(square, _grid) for square in _posible_squares]
    _valid_squares_sum = sum(_valid_squares_mask)

    return _valid_squares_sum

if __name__ == "__main__":
    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")