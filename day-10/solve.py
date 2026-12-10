import math
import random
import re
import subprocess
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

INF = 10**18

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


def parse_mazes(data):
    mazes = []
    idx = 0
    while idx < len(data):
        curr = []
        while idx < len(data) and data[idx] != "":
            curr.append(data[idx])
            idx += 1
        if len(curr) > 0:
            mazes.append(curr)
        else:
            idx += 1
    return mazes


def solve_1():
    mazes = parse_mazes(data)

    ans = 1
    for maze in mazes:
        n, m = len(maze), len(maze[0])
        dist = [[INF] * m for _ in range(n)]
        q = []
        for i in range(n):
            for j in range(m):
                if maze[i][j] == "@":
                    dist[i][j] = 0
                    q.append((i, j))

        while q:
            new_q = []
            for cr, cc in q:
                for nr, nc in [(cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)]:
                    if (
                        0 <= nr < n
                        and 0 <= nc < m
                        and maze[nr][nc] != "#"
                        and dist[nr][nc] == INF
                    ):
                        dist[nr][nc] = dist[cr][cc] + 1
                        new_q.append((nr, nc))
            q = new_q

        ans *= sum(dist[i][j] for i in range(n) for j in range(m) if maze[i][j] == "S")

    print(ans)


def solve_2():
    subprocess.run("g++ -O2 part2.cpp && ./a.out < input", shell=True, check=True)


if __name__ == "__main__":
    solve_1()
    solve_2()
