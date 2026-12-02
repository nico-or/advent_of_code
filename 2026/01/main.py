import sys
from functools import reduce

def read_input_file(filename):
    with open(filename, "r") as input_file:
        return [i.strip() for i in input_file.readlines()]

def find_most_common(array, n):
    memory = {}

    for value in array:
        if value not in memory:
            memory[value] = 1
        else:
            memory[value] += 1

    memory_tuples = memory.items() # list[(key, value)...]
    sorted_tuples = sorted(memory_tuples,key= lambda x: x[1]) # sort by value ascending
    
    return sorted_tuples[-n:] # return last n values

if __name__ == '__main__':
    filename = sys.argv[1]
    print(f"filename: {filename}")
    
    input_str = read_input_file(filename)
    input_int = [int(i) for i in input_str]
    most_common_tuples = find_most_common(input_int, 3)
    most_common_values = [x[0] for x in most_common_tuples]
    
    print(reduce(lambda x, y : x * y, most_common_values))