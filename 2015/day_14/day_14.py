# Day 14 of Advent of Code 2015
import timeit
from aoc.helpers import *

def process_input():
    vals = get_input("\n", example=False)
    vals = [re.findall(r'^\w+|\d+', x) for x in vals]
    return vals

def get_dist(reindeer, seconds):
    speed, go_time, rest_time = map(int, reindeer[1:])
    full_cycles = seconds // (go_time + rest_time)
    rest = seconds % (go_time + rest_time)
    extra = min(rest, go_time)
    dist = (full_cycles * go_time + extra) * speed
    return dist

def part1(vals):
    best = 0
    for reindeer in vals:
        best = max(best, get_dist(reindeer, 2503))
    star1 = best
    return star1

def part2(vals):
    points = dict()
    for reindeer in vals:
        points[reindeer[0]] = 0
    for i in range(2503):
        best = 0
        best_names = []
        for reindeer in vals:
            new_dist = get_dist(reindeer, i+1)
            if new_dist > best:
                best = new_dist
                best_names = [reindeer[0]]
            elif new_dist == best:
                best_names.append(reindeer[0])
        for reindeer_name in best_names:
            points[reindeer_name] += 1
    star2 = max(points.values())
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
