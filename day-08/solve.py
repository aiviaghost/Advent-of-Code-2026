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
    seed = data[0].split(" ")[-1]
    start = int(data[1].split(" ")[-1]) - 1
    length = int(data[2].split(" ")[-1])

    password = seed
    step = 1
    while len(password) < start + length:
        password = password + password[step - 1 : step - 1 + step][::-1]
        step += 1

    ans = password[start : start + length]

    print(ans)


def solve_2():
    seed = data[0].split(" ")[-1]
    start = int(data[1].split(" ")[-1]) - 1
    length = int(data[2].split(" ")[-1])

    start += 100000000000000
    BOUND_FROM_QUADRATIC_GROWTH = int(100000000000000**0.5)
    CLEARLY_THE_OPTIMAL_CONSTANT_CORRECTION = 3
    bound = CLEARLY_THE_OPTIMAL_CONSTANT_CORRECTION * BOUND_FROM_QUADRATIC_GROWTH

    password = list(seed)
    end = len(password)
    step = 1
    while 1:
        if end + step > start:
            step_change = password[step - 1 : step - 1 + step][::-1]
            ans = "".join(step_change[start - end : start - end + length])
            break
        if len(password) < bound:
            step_change = password[step - 1 : step - 1 + step][::-1]
            password.extend(step_change)
        end += step
        step += 1

    print(ans)


if __name__ == "__main__":
    solve_1()
    solve_2()
