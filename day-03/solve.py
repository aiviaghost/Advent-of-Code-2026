import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


def solve_1():
    n, m = len(data), len(data[0])
    rows = defaultdict(set)
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                rows[i].add(j)

    num_squares = 0
    for row, cols in rows.items():
        for c1 in cols:
            for c2 in cols:
                if c1 < c2:
                    diff = c2 - c1
                    if row + diff in rows and {c1, c2}.issubset(rows[row + diff]):
                        num_squares += 1

    print(num_squares)


def solve_2():
    n, m = len(data), len(data[0])
    coords = set()
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                coords.add((i, j))

    squares = set()
    for p1 in coords:
        for p2 in coords:
            if p1 == p2:
                continue

            r1, c1 = p1
            r2, c2 = p2

            if r1 > r2 or c1 > c2:
                continue

            diff_r = r2 - r1
            diff_c = c2 - c1

            p3 = r1 - diff_c, c1 + diff_r
            p4 = r2 - diff_c, c2 + diff_r

            if {p3, p4}.issubset(coords):
                candidate = tuple(sorted([p1, p2, p3, p4]))
                squares.add(candidate)

    print(len(squares))


solve_1()
solve_2()
