import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


def solve(xs, reverse):
    return math.prod(
        dict(
            sorted(Counter(map(int, xs)).items(), key=lambda x: x[1], reverse=reverse)[
                :3
            ]
        ).keys()
    )


def solve_1():
    print(solve(data, reverse=True))


def solve_2():
    print(solve(data, reverse=False))


solve_1()
solve_2()
