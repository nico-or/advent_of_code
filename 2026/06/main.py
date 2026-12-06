import pathlib
import pytest
import sys
import collections

def read_input_file(filename):
    with open(filename) as file:
        return file.read()

def parse_input_line(input_line) -> list[tuple[int,int]]:
    start, ends = input_line.split('-')
    return [(int(start),int(e)) for e in ends.split(',')]

def add_edge(edge, graph):
    "mutates the graph in-place"
    node_1, node_2 = edge
    graph[node_1].append(node_2)
    graph[node_2].append(node_1)
    
    return graph

def build_graph(input_text:str):
    graph = collections.defaultdict(list)
    input_lines = input_text.splitlines()
    
    for line in input_lines:
        edges = parse_input_line(line)
        for edge in edges:
            add_edge(edge, graph)
    
    return graph

def part_1(filename):
    graph = build_graph(read_input_file(filename))

    frontier = ({node for node, edges in graph.items() if len(edges) < 4})
    visited = set()

    while len(frontier) != 1:
        next_frontier = set()
        for node_1 in frontier:
            visited.add(node_1)
            for node_2 in graph[node_1]:
                if node_2 not in frontier and node_2 not in visited:
                    next_frontier.add(node_2)
        frontier = next_frontier

    return frontier.pop()


def part_2(filename):
    pass

# Test

@pytest.mark.parametrize(
        "input_line,expected",
        [
            ["7-8", [(7,8)]],
            ["6-9,8", [(6,9), (6,8)]]
        ]
)
def test_parse_input_line(input_line, expected):
    assert expected == parse_input_line(input_line)

def test_add_edge():
    expected = collections.defaultdict(list)
    expected[1].append(2)
    expected[2].append(1)
    expected[1].append(3)
    expected[3].append(1)

    output = collections.defaultdict(list)
    add_edge((1,2), output)
    add_edge((1,3), output)

    assert expected == output

def test_part_1():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert 6 == part_1(filename)

@pytest.mark.skip
def test_part_2():
    filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
    assert None == part_2(filename)

# Execution
if __name__ == "__main__":

    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")