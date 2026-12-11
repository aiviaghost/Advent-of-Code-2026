import math
import random
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

INF = 10**18

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


def solve_1():
    acc = 2026
    for line in data:
        if m := re.fullmatch(r"acc = acc \+ (-?\d+)", line):
            acc += int(m[1])
        if m := re.fullmatch(r"acc = acc \+ (-?\d+) if acc < (-?\d+)", line):
            if acc < int(m[2]):
                acc += int(m[1])
        if m := re.fullmatch(r"acc = acc \+ (-?\d+) if acc > (-?\d+)", line):
            if acc > int(m[2]):
                acc += int(m[1])
        if m := re.fullmatch(r"acc = (-?\d+) - acc", line):
            acc = int(m[1]) - acc
        if m := re.fullmatch(r"acc = (-?\d+) - acc if acc < (-?\d+)", line):
            if acc < int(m[2]):
                acc = int(m[1]) - acc
        if m := re.fullmatch(r"acc = (-?\d+) - acc if acc > (-?\d+)", line):
            if acc > int(m[2]):
                acc = int(m[1]) - acc
    print(acc)


def solve_2():
    pass


if __name__ == "__main__":
    solve_1()
    solve_2()
