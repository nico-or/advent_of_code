import pathlib

import pytest
import sys
import re
import numpy as np

def read_input_file(filename):
    with open(filename) as file:
        return file.read()

def parse_input_nodes(input_text:str) -> set[str]:
    output = set()

    re_node = re.compile(r"([A-Z]+)")

    for line in input_text.splitlines():
        for node in re_node.findall(line):
            output.add(node)

    return output

def parse_input_line(line_idx:int, input_line:str, mx, my, bx ,by, registry:list[str]) -> None:
    re_1 = re.compile(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)")
    re_2 = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
    re_3 = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

    if re_1.match(input_line):
        """
        A is at x,y
        => A_x = y
        => A_y = y
        """
        node_1, x_pos, y_pos = re_1.match(input_line).groups()
        node_idx = registry.index(node_1)

        mx[line_idx, node_idx] = 1
        bx[line_idx] = x_pos

        my[line_idx, node_idx] = 1
        by[line_idx] = y_pos

    elif re_2.match(input_line):
        """
        A is at dx,dy from B
        => A_x = Bx + dx => A_x - B_x = dx
        => A_y = By + dy => A_y - B_y = dy
        """
        node_1, x_pos, y_pos, node_2 = re_2.match(input_line).groups()
        node_1_idx = registry.index(node_1)
        node_2_idx = registry.index(node_2)

        mx[line_idx, node_1_idx] = +1
        mx[line_idx, node_2_idx] = -1
        bx[line_idx] = x_pos

        my[line_idx, node_1_idx] = +1
        my[line_idx, node_2_idx] = -1
        by[line_idx] = y_pos

    elif re_3.match(input_line):
        """
        A is between B and C
        => A_x = (B_x + C_x) / 2 =>  2 * A_x - B_x - C_x = 0
        => A_y = (B_y + C_y) / 2 =>  2 * A_y - B_y - C_y = 0
        """
        node_1, node_2, node_3 = re_3.match(input_line).groups()
        node_1_idx = registry.index(node_1)
        node_2_idx = registry.index(node_2)
        node_3_idx = registry.index(node_3)

        mx[line_idx, node_1_idx] = +2
        mx[line_idx, node_2_idx] = -1
        mx[line_idx, node_3_idx] = -1
        bx[line_idx] = 0

        my[line_idx, node_1_idx] = +2
        my[line_idx, node_2_idx] = -1
        my[line_idx, node_3_idx] = -1
        by[line_idx] = 0
    else:
        raise ValueError(f"Line did not match any pattern ({input_line})")
    
    pass

def solve(target, filename):
    input_text = read_input_file(filename)
    
    node_registry = sorted(list(parse_input_nodes(input_text)))
    n_nodes = len(node_registry)

    mx = np.zeros((n_nodes,n_nodes))
    my = np.zeros((n_nodes,n_nodes))
    bx = np.zeros((n_nodes))
    by = np.zeros((n_nodes))

    # register variables
    for line_idx, input_line in enumerate(input_text.splitlines()):
        parse_input_line(line_idx, input_line,mx,my,bx,by,node_registry)

    # matrix is non-singular, so aprox solution must be used
    # np.linalg.lstsq = Return the least-squares solution to a linear matrix equation
    node_xs = np.linalg.lstsq(mx,bx)[0]
    node_ys = np.linalg.lstsq(my,by)[0]
    points = list(zip(node_xs, node_ys))

    target_idx = node_registry.index(target)

    return ','.join([ str(int(round(e))) for e in points[target_idx]])

def part_1(filename):
    return solve('SHOVEL', filename)

def part_2(filename):
    return solve('X', filename)

# Test
@pytest.fixture()
def sample_input():
    input_text = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

    return input_text

def test_parse_input_nodes(sample_input):
    output = parse_input_nodes(sample_input)
    expected = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'SHOVEL'])
    assert expected == output

# @pytest.mark.skip
def test_part_1():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert "10185,13797" == part_1(filename)

@pytest.mark.skip
def test_part_2():
    assert None == part_2(filename)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")