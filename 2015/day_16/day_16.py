# Day 16 of Advent of Code 2015
import timeit
from aoc.helpers import *

gift_aunt = {
    'children': 3,
    'cats': 7,
    'samoyeds': 2,
    'pomeranians': 3,
    'akitas': 0,
    'vizslas': 0,
    'goldfish': 5,
    'trees': 3,
    'cars': 2,
    'perfumes': 1,
}

def process_input():
    vals = get_input("\n", example=False)

    def parse_aunt(aunt_str):
        attrs = [attr.split(':') for attr in ':'.join(aunt_str.split(': ')[1:]).split(', ')]
        return {attr[0]:int(attr[1]) for attr in attrs}

    aunts = [parse_aunt(aunt) for aunt in vals]

    return aunts

def part1(aunts):
    res = None
    for i in range(len(aunts)):
        correct = True
        for key, val in aunts[i].items():
            if gift_aunt[key] != val:
                correct = False
                break
        if correct:
            res = i
            break
    star1 = res+1
    return star1

def part2(aunts):
    res = None
    for i in range(len(aunts)):
        correct = True
        for key, val in aunts[i].items():
            if key in ['cats', 'trees']:
                if val <= gift_aunt[key]:
                    correct = False
                    break
            elif key in ['pomeranians', 'goldfish']:
                if val >= gift_aunt[key]:
                    correct = False
                    break
            elif gift_aunt[key] != val:
                correct = False
                break
        if correct:
            res = i
            break
    star2 = res+1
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
