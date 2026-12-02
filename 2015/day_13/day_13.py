# Day 13 of Advent of Code 2015
import timeit
from aoc.helpers import *
from bisect import insort

def process_input():
    vals = get_input("\n", example=False)
    vals = [x[:-1].split(' ') for x in vals]
    vals = [(x[0], x[2], x[3], x[-1]) for x in vals]
    people = dict()
    for val in vals:
        if val[0] not in people:
            people[val[0]] = {}
        people[val[0]][val[3]] = int(val[2]) * (-1 if val[1] == 'lose' else 1)
    return people

def get_most_happy(people):

    queue = [((len(people.keys())-1)*200, ['Alice'])]

    while len(queue) > 0:
        cur = queue.pop(-1)
        if len(cur[1]) == len(people.keys()):
            return cur
        for person in people.keys():
            if person not in cur[1]:
                new_score = cur[0]-200
                new_score += people[person][cur[1][-1]]
                new_score += people[cur[1][-1]][person]
                if len(cur[1]) == len(people.keys())-1:
                    new_score += people[person][cur[1][0]]
                    new_score += people[cur[1][0]][person]
                insort(queue, (new_score, cur[1]+[person]))

def part1(people):
    star1 = get_most_happy(people)[0]
    return star1

def part2(people):
    names = people.keys()
    people['me'] = dict()
    for name in names:
        people['me'][name] = 0
        people[name]['me'] = 0
    star2 = get_most_happy(people)[0]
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
