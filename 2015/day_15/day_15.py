# Day 15 of Advent of Code 2015
import timeit
from math import prod

from aoc.helpers import *

def process_input():
    vals = get_input("\n", example=False)
    ingredients = dict()
    for val in vals:
        splits = val.split(":")
        ingredients[splits[0]] = list(map(int, re.findall(r"-?\d+", splits[1])))
    return ingredients

def get_score(scores, use_calories):
    if use_calories and scores[4] != 500:
        return 0
    return prod([score if score > 0 else 0 for score in scores[:4]])

def find_best_option(ingredients, spoons, use_calories=False):

    def find_options(ingredients, scores, spoons):
        if len(ingredients) == 1:
            scores = tuple([scores[i] + spoons*ingredients[0][i] for i in range(len(scores))])
            return get_score(scores, use_calories)
        options = []
        ingredient = ingredients[0]
        for i in range(spoons+1):
            new_scores = tuple([scores[j] + i*ingredient[j] for j in range(len(scores))])
            options.append(find_options(ingredients[1:], new_scores, spoons-i))
        return max(options)

    return find_options(list(ingredients.values()), (0,0,0,0,0), spoons)


def part1(ingredients):
    star1 = find_best_option(ingredients, 100)
    return star1

def part2(ingredients):
    star2 = find_best_option(ingredients, 100, True)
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
