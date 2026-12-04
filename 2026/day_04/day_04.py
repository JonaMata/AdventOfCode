# Day 4 of Advent of Code 2026
import timeit
from aoc.helpers import *

colors = "roygbv"

def process_input():
    vals = get_input("\n", example=False)
    return vals

def find_instructions(val, l, instr = ""):
    if len(instr) == l:
        check = instr * (len(val) // len(instr)) + instr[:len(val) % len(instr)]
        return all(c1 == c2 or c1 == "?" for c1, c2 in zip(val, check))
    if val[len(instr)] == "?":
        for c in colors:
            new_instr = instr + c
            if find_instructions(val, l, new_instr):
                return True
    else:
        new_instr = instr + val[len(instr)]
        if find_instructions(val, l, new_instr):
            return True
    return False

def find_instruction_length(val):
    instr = []
    while True:
        instr.append(val[len(instr)])

        check_instr = instr.copy()
        for i in range(len(check_instr), len(val)):
            if val[i] != "?":
                if val[i] != check_instr[i%len(check_instr)]:
                    if check_instr[i%len(check_instr)] == "?":
                        check_instr[i%len(check_instr)] = val[i]
                    else:
                        break
        else:
            instr = check_instr
            break
    return len(instr)

def alt_find_instruction_length(val):
    val = [x for x in val]
    for l in range(1, len(val)):
        for i in range(l):
            vals = val[i::l]
            check = "?"
            err = False
            for check_val in vals:
                if check_val != "?":
                    if check == "?":
                        check = check_val
                    elif check != check_val:
                        err = True
                        break
            if err:
                break
        else:
            return l
    return len(val)

def part1(vals):
    tot_instr = 0

    for val in vals:
        # for l in range(1, len(val)):
        #     if find_instructions(val, l):
        #         tot_instr += l
        #         break
        # else:
        #     tot_instr += len(val)
        tot_instr += find_instruction_length(val)

    star1 = tot_instr
    return star1

def part2(vals):
    val = "".join(vals)

    star2 = alt_find_instruction_length(val)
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
