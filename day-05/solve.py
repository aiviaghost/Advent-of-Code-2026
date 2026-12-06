import math
import re
from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import accumulate, combinations, product

INF = 10**18

with open("input", "r") as f:
    data = list(map(str.strip, f.readlines()))


class Display:
    def __init__(self, initial_value=0, buttons: list = None, num_digits=INF):
        self.value = initial_value
        self.buttons = buttons if buttons else []
        self.num_digits = num_digits

    def read_config(self, conf):
        for s in conf.split(" "):
            if m := re.fullmatch(r"\[(\d)\]", s):
                self.buttons.append(lambda x, a=m[1]: int(str(x) + a))
            elif m := re.fullmatch(r"\[\*(\d)\]", s):
                self.buttons.append(lambda x, a=int(m[1]): x * a)
            elif m := re.fullmatch(r"\[\/(\d)\]", s):
                self.buttons.append(lambda x, a=int(m[1]): x // a)
            elif m := re.fullmatch(r"\[(\d)->(\d)\]", s):
                self.buttons.append(lambda x, a=m[1], b=m[2]: int(str(x).replace(a, b)))
            elif s == "[oct]":
                self.buttons.append(lambda x: int(oct(x)[2:]))
            elif s == "[bksp]":
                self.buttons.append(lambda x: x // 10)
        return self

    def apply_buttons(self):
        return [
            Display(
                (v if len(str(v := b(self.value))) <= self.num_digits else self.value),
                self.buttons,
                self.num_digits,
            )
            for b in self.buttons
        ]

    def get_value(self):
        return self.value

    def __hash__(self):
        return self.value

    def __eq__(self, other: Display):
        return self.value == other.get_value()


def bfs(start: Display, max_iter: int):
    seen = {start}
    layer = [start]
    iters = 0
    while layer and iters < max_iter:
        next_layer = []
        for curr in layer:
            for next in curr.apply_buttons():
                if next not in seen:
                    next_layer.append(next)
                    seen.add(next)
        layer = next_layer
        iters += 1
    return seen


def solve_1():
    display = Display().read_config(data[0])
    ans = sum(map(Display.get_value, bfs(display, 3)))
    print(ans)


def solve_2():
    display = Display(num_digits=4).read_config(data[0])
    ans = sum(map(Display.get_value, bfs(display, INF)))
    print(ans)


if __name__ == "__main__":
    solve_1()
    solve_2()
