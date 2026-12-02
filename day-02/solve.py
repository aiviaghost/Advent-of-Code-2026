import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

with open("input", "r") as f:
    data = next(map(str.strip, f.readlines()))

PATTERN = "roygbv"


def simulate(program):
    ans = 0
    idx = 0
    for c in program:
        for steps in range(1, len(PATTERN) + 1):
            idx = (idx + 1) % len(PATTERN)
            if PATTERN[idx] == c:
                ans += steps
                break
    return ans


def solve_1():
    print(simulate(data))


def solve_2():
    available = Counter(data)
    curr = PATTERN[0]
    optimal_program = []

    for _ in range(len(data)):
        while available[curr] == 0:
            idx_of_new = (PATTERN.find(curr) - 1) % len(PATTERN)
            curr = PATTERN[idx_of_new]

        available[curr] -= 1
        optimal_program.append(curr)

    print(simulate(optimal_program))


solve_1()
solve_2()
