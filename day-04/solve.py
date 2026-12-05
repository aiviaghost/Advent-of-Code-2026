import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))

INF = sum(map(len, data)) + 1


def valid_match(pattern, so_far):
    return all(a == b or a == "?" for a, b in zip(pattern, so_far))


def make_full_pattern(pattern, window):
    return "".join([window] * (len(pattern) // len(window) + 1))[: len(pattern)]


def solve(pattern):
    ans = INF
    for period_length in range(1, len(pattern) + 1):
        window = list(pattern[:period_length])
        for i in range(period_length, len(pattern)):
            if pattern[i] != "?":
                window[i % period_length] = pattern[i]

        full_pattern = make_full_pattern(pattern, "".join(window))
        if valid_match(pattern, full_pattern):
            ans = min(ans, period_length)
    return ans


def solve_1():
    ans = sum(map(solve, data))
    print(ans)


def solve_2():
    ans = solve("".join(data))
    print(ans)


solve_1()
solve_2()
