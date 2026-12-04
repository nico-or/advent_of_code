import sys
import pathlib
from collections import defaultdict

def read_input_file(filename):
    with open(filename) as file:
        return [line.strip() for line in file.readlines()]

def tally_barcode(barcode):
    output = defaultdict(list)

    for index, char in enumerate(barcode):
        if char == '?':
            continue
        output[char].append(index)

    return output

def validate_barcode(barcode):
    unique_chars = set(barcode)

    if '?' in unique_chars:
        unique_chars.remove('?')

    current_size = len(unique_chars)

    if current_size == 0:
        return 1

    while True:
        tally = tally_barcode(barcode)
        foo = [[i % current_size for i in ins] for ins in tally.values()]
        total_foo = sum([len(set(ins)) for ins in foo])
        total_glob = len(set([i for ii in foo for i in ii]))

        if total_glob == total_foo:
            return current_size
        
        current_size += 1


def part_1(filename):
    return sum([ validate_barcode(barcode) for barcode in read_input_file(filename)])

def part_2(filename):
    barcode_array = read_input_file(filename)
    return validate_barcode(''.join(barcode_array))

class Test():
    def test_tally_barcode(self):
        test_cases = [
            {
                'barcode': "rgbrgbrgbr",
                'output': {'r':[0,3,6,9], 'g':[1,4,7], 'b':[2,5,8]},
            },
            {
                'barcode': "o??v???y",
                'output': {'o': [0], 'v': [3], 'y': [7]},
            }
        ]

        for test_case in test_cases:
            assert test_case['output'] == tally_barcode(test_case['barcode'])

    def test_validate_barcode(self):
        test_cases = [
            ("rgbrgbrgbr", 3),
            ("?rv", 2),
            ("o??v???y", 5),
            ("??bg?v??", 4),
            ("??b?????", 1),
            ("???", 1),
        ]

        for barcode, output in test_cases:
            assert output == validate_barcode(barcode)

    def test_sample(self):
        filename = pathlib.Path(__file__).parent.joinpath('sample.txt')
        assert 16 == part_1(filename)

    def test_sample(self):
            filename = pathlib.Path(__file__).parent.joinpath('sample_2.txt')
            assert 16 == part_2(filename)

if __name__ == "__main__":
    filename = sys.argv[1]

    print(f"Part 1: {part_1(filename)}")
    print(f"Part 2: {part_2(filename)}")