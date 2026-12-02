# Day 18 of Advent of Code 2015
import timeit
from copy import deepcopy

from aoc.helpers import *

def process_input():
    vals = [[1 if x == '#' else 0 for x in y] for y in get_input("\n", example=False)]
    return vals

def step(vals):
    height = len(vals)
    width = len(vals[0])
    new_state = deepcopy(vals)
    for y in range(height):
        for x in range(width):
            neighbours = 0
            for k in range(-1, 2):
                for s in range(-1, 2):
                    if 0 <= y + k < height and 0 <= x + s < width and (k != 0 or s != 0):
                        neighbours += vals[y + k][x + s]
            if vals[y][x] == 1 and 2 <= neighbours <= 3:
                new_state[y][x] = 1
            elif vals[y][x] == 0 and neighbours == 3:
                new_state[y][x] = 1
            else:
                new_state[y][x] = 0
    return new_state

def part1(vals):
    for i in range(100):
        vals = step(vals)
    star1 = sum(map(sum, vals))
    return star1

def set_corners(vals):
    vals[0][0] = 1
    vals[0][-1] = 1
    vals[-1][0] = 1
    vals[-1][-1] = 1

def part2(vals):
    set_corners(vals)
    for i in range(100):
        step(vals)
        set_corners(vals)
    star2 = sum(map(sum, vals))
    return star2

# 5001 -- too high

if __name__ == "__main__":
    start_total = timeit.default_timer()
    start_input = start_total
    inputs = process_input()
    print(f"Input processed, time taken: {(timeit.default_timer()-start_input)*1000:.2f}ms")
    start_part1 = timeit.default_timer()
    print(f"Part 1: {part1(inputs)}")
    print(f"Time taken: {(timeit.default_timer()-start_part1)*1000:.2f}ms")
    start_part2 = timeit.default_timer()
    print(f"Star 2: {part2(inputs)}")
    print(f"Time taken: {(timeit.default_timer()-start_part2)*1000:.2f}ms")

    print(f"\n Total time taken: {(timeit.default_timer()-start_total)*1000:.2f}ms")
