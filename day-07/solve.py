import math
import random
import re
from collections import Counter, defaultdict
from enum import Enum
from functools import cache, reduce
from itertools import accumulate, combinations, product

INF = 10**18

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


class Instruction(Enum):
    KNOWN = 1
    OFFSET = 2
    BETWEEN = 3


def get_instructions():
    instructions = defaultdict(list)
    for line in data:
        if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
            instructions[m[1]].append((Instruction.KNOWN, int(m[2]), int(m[3])))
        elif m := re.fullmatch(
            r"([A-Z]+) is ((\+|-)\d+),((\+|-)\d+) from ([A-Z]+)", line
        ):
            instructions[m[1]].append((Instruction.OFFSET, int(m[2]), int(m[4]), m[6]))
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            instructions[m[1]].append((Instruction.BETWEEN, m[2], m[3]))
    return instructions


def evaluate(curr, instructions, known):
    if curr in known:
        return known[curr]
    if curr not in instructions:
        return 0, 0
    for inst in instructions[curr]:
        match inst[0]:
            case Instruction.KNOWN:
                res = inst[1], inst[2]
            case Instruction.OFFSET:
                nx, ny = evaluate(inst[3], instructions, known)
                res = nx + inst[1], ny + inst[2]
            case Instruction.BETWEEN:
                nx1, ny1 = evaluate(inst[1], instructions, known)
                nx2, ny2 = evaluate(inst[2], instructions, known)
                res = (nx1 + nx2) // 2, (ny1 + ny2) // 2
    known[curr] = res
    return res


def solve_1():
    ans = evaluate("SHOVEL", get_instructions(), {})

    print(*ans, sep=",")


def find_line(points):
    best = 0
    for _ in range(1000):
        (x1, y1), (x2, y2) = random.sample(points, 2)
        while x1 == x2:
            (x1, y1), (x2, y2) = random.sample(points, 2)

        k = (y2 - y1) / (x2 - x1)
        m = y1 - k * x1

        curr = sum(k * x + m == y for x, y in points)
        if curr > best:
            best = curr
            ans = k, m
    return ans, best


def solve_2():
    instructions = get_instructions()
    known = {}
    for start in instructions:
        evaluate(start, instructions, known)

    points = list(known.values())

    (k1, m1), best = find_line(points)
    print(best)
    points_on_line = {(x, y) for x, y in points if k1 * x + m1 == y}

    points = [p for p in points if p not in points_on_line]
    (k2, m2), best = find_line(points)
    print(best)

    x = (m2 - m1) / (k1 - k2)
    y = k1 * x + m1
    ans = (x, y)

    print(*ans, sep=",")


if __name__ == "__main__":
    solve_1()
    solve_2()
