# Day 5 of Advent of Code 2026
import timeit

from aoc.helpers import *

def parse_buton(button):
    button = button[1:-1]
    if button == "oct":
        return lambda val: int(oct(val)[2:])
    elif button == "bksp":
        return lambda val: int(str(val)[:-1]) if val > 9 else 0
    elif button.startswith("*"):
        return lambda val: val*int(button[1:])
    elif button.startswith("/"):
        return lambda val: val//int(button[1:])
    elif "->" in button:
        parts = button.split("->")
        return lambda val: int(str(val).replace(parts[0], parts[1]))
    else:
        return lambda val: int(str(val)+button)

def process_input():
    vals = get_input(" ", example=False)
    vals = [parse_buton(x) for x in vals]
    return vals

def part1(vals):
    nums = set()
    for b1 in vals:
        val1 = b1(0)
        nums.add(val1)
        for b2 in vals:
            val2 = b2(val1)
            nums.add(val2)
            for b3 in vals:
                nums.add(b3(val2))
    star1 = sum(nums)
    return star1

def part2(vals):
    nums = set()
    nums.add(0)

    queue = [(0, 0)]
    while len(queue) > 0:
        (depth, val) = queue.pop(0)
        for b in vals:
            new_val = b(val)
            if 0 < new_val < 10000 and new_val not in nums:
                    nums.add(new_val)
                    queue.append((depth+1, new_val))
    star2 = sum(nums)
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
