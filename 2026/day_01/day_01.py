# Day 1 of Advent of Code 2026
import timeit
from aoc.helpers import *

def process_input():
    vals = get_input("\n", example=False)
    counts = dict()
    for val in vals:
        if val not in counts:
            counts[val] = 0
        counts[val] += 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    return [int(sorted_counts[i][0]) for i in range(-3, 3)]

def part1(vals):
    star1 = vals[0] * vals[1] * vals[2]
    return star1

def part2(vals):
    star2 = vals[-1] * vals[-2] * vals[-3]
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
