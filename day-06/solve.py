import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

INF = 10**18

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


def construct_grid():
    adj = defaultdict(set)
    for line in data:
        u, vs = line.split("-")
        for v in vs.split(","):
            u = int(u)
            v = int(v)
            adj[u].add(v)
            adj[v].add(u)
    deg = {u: len(vs) for u, vs in adj.items()}

    N = int(len(adj) ** 0.5)
    grid = [[None] * N for _ in range(N)]

    corner = next(u for u, d in deg.items() if d == 2)
    grid[0][0] = corner

    taken = {corner}
    for r in range(1, N):
        for col in range(r + 1):
            row = r - col
            if col == 0:
                cell = next(
                    u
                    for u in adj[grid[row - 1][0]]
                    if deg[u] in {2, 3} and u not in taken
                )
            elif row == 0:
                cell = next(
                    u
                    for u in adj[grid[0][col - 1]]
                    if deg[u] in {2, 3} and u not in taken
                )
            else:
                cell = next(
                    u
                    for u in (adj[grid[row - 1][col]] & adj[grid[row][col - 1]])
                    if u not in taken
                )

            grid[row][col] = cell
            taken.add(cell)

    assert deg[grid[0][0]] == deg[grid[N - 1][0]] == deg[grid[0][N - 1]] == 2

    for r in range(1, N):
        row = r
        for col in range(N - 1, r - 1, -1):
            cell = next(
                u
                for u in (adj[grid[row - 1][col]] & adj[grid[row][col - 1]])
                if u not in taken
            )

            grid[row][col] = cell
            taken.add(cell)
            row += 1

    return grid


def solve_1():
    grid = construct_grid()

    N = len(grid)
    ans = grid[N // 2][N // 2]

    print(ans)


def rotate(grid):
    N = len(grid)
    new_grid = [[None] * N for _ in range(N)]
    for row in range(N):
        for col in range(N):
            new_grid[row][col] = grid[col][row]
    return new_grid


def flip(grid, dim):
    N = len(grid)
    new_grid = [[None] * N for _ in range(N)]
    if dim == 0:
        for row in range(N):
            for col in range(N // 2 + 1):
                new_grid[row][col] = grid[row][-col - 1]
                new_grid[row][-col - 1] = grid[row][col]
    else:
        for col in range(N):
            for row in range(N // 2 + 1):
                new_grid[row][col] = grid[-row - 1][col]
                new_grid[-row - 1][col] = grid[row][col]
    return new_grid


def hash_grid(grid):
    return tuple(tuple(row) for row in grid)


def rec(grid, target_coords, target_num, seen):
    N = len(grid)
    h = hash_grid(grid)
    if h in seen:
        return None
    seen.add(h)

    [((c1, r1), v1), ((c2, r2), v2), ((c3, r3), v3)] = target_coords.items()
    for row in range(N):
        for col in range(N):
            if grid[row][col] == v1:
                r_offset, c_offset = r1 - row, c1 - col

    if (
        0 <= r2 - r_offset < N
        and 0 <= c2 - c_offset < N
        and grid[r2 - r_offset][c2 - c_offset] == v2
        and 0 <= r3 - r_offset < N
        and 0 <= c3 - c_offset < N
        and grid[r3 - r_offset][c3 - c_offset] == v3
    ):
        for row in range(N):
            for col in range(N):
                if grid[row][col] == target_num:
                    return col + c_offset, row + r_offset

    new_grid = rotate(grid)
    if ans := rec(new_grid, target_coords, target_num, seen):
        return ans

    new_grid = flip(grid, 0)
    if ans := rec(new_grid, target_coords, target_num, seen):
        return ans

    new_grid = flip(grid, 1)
    if ans := rec(new_grid, target_coords, target_num, seen):
        return ans


def solve_2():
    grid = construct_grid()

    target_coords = {(47, 30): 1, (29, 59): 2, (56, 35): 3}
    target_number = 2026

    ans = rec(grid, target_coords, target_number, set())

    print(*ans, sep=",")


if __name__ == "__main__":
    solve_1()
    solve_2()
