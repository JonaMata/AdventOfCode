# Day 2 of Advent of Code 2026
import timeit
from aoc.helpers import *

waypoints = [x for x in "roygbv"]

def process_input():
    vals = get_input("\n", example=False)
    vals = [x for x in vals[0]]
    return vals

def part1(vals):
    vals.insert(0, "r")
    dist = 0
    for i in range(len(vals)-1):
        i1 = waypoints.index(vals[i])
        i2 = waypoints.index(vals[i+1])
        dist += i2-i1
        if i2 <= i1:
            dist += len(waypoints)

    star1 = dist
    return star1

def part2(vals):
    counts = dict()
    for val in vals:
        if val not in counts:
            counts[val] = 0
        counts[val] += 1
    steps = sum(counts.values())
    dist = 0
    cur_spot = 'r'
    for i in range(steps-1):
        cur_i = waypoints.index(cur_spot)
        for j in range(len(waypoints)):
            check_i = (cur_i - j + len(waypoints)) % len(waypoints)
            check_spot = waypoints[check_i]
            if check_spot in counts and counts[check_spot] > 0:
                dist += 6-j
                cur_spot = check_spot
                counts[check_spot] -= 1
                break
    star2 = dist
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
