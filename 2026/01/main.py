import sys
from functools import reduce

def read_input_file(filename):
    with open(filename, "r") as input_file:
        return [i.strip() for i in input_file.readlines()]

def tally_array(array, dir= 'asc'):
    memory = {}

    for value in array:
        if value not in memory:
            memory[value] = 1
        else:
            memory[value] += 1
    
    return memory

def sort_memory(dict, dir):
    if dir not in ['asc', 'desc']:
        raise ValueError("sort order must be either 'asc' or 'desc'")

    if dir == 'asc':
        return sorted(dict.items(), key= lambda x: x[1])
    else:
        return sorted(dict.items(), key= lambda x: -1*x[1])

if __name__ == '__main__':

    N = 3 # number of positions

    filename = sys.argv[1]
    print(f"filename: {filename}")
    
    input_str = read_input_file(filename)
    input_int = [int(i) for i in input_str]
    input_tally = tally_array(input_int)

    sorted_tuples = sort_memory(input_tally, dir='asc')

    most_common_values  = [x[0] for x in sorted_tuples[-N:]]
    least_common_values = [x[0] for x in sorted_tuples[:N]]
    
    print(f"part 1: {reduce(lambda x, y : x * y, most_common_values)}")
    print(f"part 2: {reduce(lambda x, y : x * y, least_common_values)}")
    