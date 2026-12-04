# Day 3 of Advent of Code 2026
import timeit
from aoc.helpers import *

def process_input():
    vals = get_input("\n", example=False)
    vals = [[x == '#' for x in row] for row in vals]
    return vals

def part1(vals):
    squares = set()
    for y in range(len(vals)):
        for x in range(len(vals[y])):
            if not vals[y][x]:
                continue
            for d in range(1, min(len(vals)-y, len(vals[y])-x)):
                corners = [
                    (y,x),
                    (y+d,x),
                    (y+d,x+d),
                    (y,x+d)
                ]
                if all(vals[cy][cx] for cy,cx in corners):
                    squares.add((y,x,d))
    star1 = len(squares)
    return star1

def part2_orig(vals):
    squares = set()

    for y in range(len(vals)-1):
        for x in range(len(vals[y])-1):
            if not vals[y][x]:
                continue

            for dy in range(0, min(len(vals)-y, x+1)):
                for dx in range(1 if dy == 0 else 0, min(len(vals[y])-x, len(vals)-y-dy)):
                    corners = [
                        (y, x),
                        (y+dy, x+dx),
                        (y+dy+dx, x+dx-dy),
                        (y+dx, x-dy)
                    ]
                    if all(vals[cy][cx] for cy,cx in corners):
                        squares.add(tuple(sorted(corners)))
    star2 = len(squares)
    return star2

def part2(vals):
    square_count = 0

    height = len(vals)
    width = len(vals[0])

    points = []
    for y in range(height):
        for x in range(width):
            if vals[y][x]:
                points.append((y,x))

    for i in range(len(points)-1):
        for j in range(i+1, len(points)):
            if points[j][0] == points[i][0] or points[j][1] < points[i][1]:
                continue
            dy = points[j][0] - points[i][0]
            dx = points[j][1] - points[i][1]
            if points[j][0]+dx >= height or points[i][1]-dy < 0:
                continue
            if vals[points[i][0]+dx][points[i][1]-dy] and vals[points[j][0]+dx][points[j][1]-dy]:
                square_count += 1
    return square_count

# 2360 too high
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
