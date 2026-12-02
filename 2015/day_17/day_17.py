# Day 17 of Advent of Code 2015
import math
import timeit
from aoc.helpers import *

def process_input():
    vals = [int(x) for x in get_input("\n", example=False)]
    options, min_options = find_options(vals)
    return options, min_options

def find_options(containers):
    goal = 150
    # goal = 25
    options = set()
    visited = set()

    queue = [(tuple([]), 0)]

    while len(queue) > 0:
        # print(len(queue))
        cur, size = queue.pop(0)
        if cur in visited:
            continue
        visited.add(cur)
        remaining = goal-size
        if remaining == 0:
            options.add(tuple(sorted(cur)))
        for i in range(len(containers)):
            if i in cur:
                continue
            if containers[i] > remaining:
                continue
            new_item = (tuple(sorted(list(cur)+[i])), size+containers[i])
            if new_item in queue:
                continue
            queue.append(new_item)

    print(options)
    min_options = 0
    min_option = math.inf
    for option in options:
        size = len(option)
        if size < min_option:
            min_option = size
            min_options = 1
        elif size == min_option:
            min_options += 1
    return len(options), min_options

def part1(vals):
    star1 = vals[0]
    return star1

def part2(vals):
    star2 = vals[1]
    return star2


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
