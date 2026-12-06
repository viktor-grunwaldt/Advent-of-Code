from collections.abc import Callable
import re
import itertools as it
from functools import reduce

digit = lambda a: lambda x: x * 10 + a
mul = lambda a: lambda x: x * a
div = lambda a: lambda x: x // a
sub = lambda a, b: lambda x: int(str(x).replace(a, b))
oct = lambda x: int(f"{x:o}")
bksp = div(10)


def parse_op(op: str):
    if m := re.fullmatch(r"\[(\d+)\]", op):
        return digit(int(m.group(1)))
    if m := re.fullmatch(r"\[\*(\d+)\]", op):
        return mul(int(m.group(1)))
    if m := re.fullmatch(r"\[/(\d+)\]", op):
        return div(int(m.group(1)))
    if m := re.fullmatch(r"\[(\d+)->(\d+)\]", op):
        return sub(m.group(1), m.group(2))
    if op == "[oct]":
        return oct
    if op == "[bksp]":
        return bksp

    raise ValueError("unknown op:", op)


def execute(ops: list[Callable]):
    return reduce(lambda x, f: f(x), ops, initial=0)


def apply(x, f):
    y = f(x)
    return y if y < 10000 else x


def part1(data: str) -> int:
    DEPTH = 3
    ops = list(map(parse_op, data.split()))
    res = set(map(execute, it.product(ops, repeat=DEPTH)))
    return sum(res)


def part2(data: str) -> int:
    ops = list(map(parse_op, data.split()))
    visited = {0: None}
    to_visit = [0]
    while to_visit:
        head = to_visit.pop()
        for op in ops:
            next = apply(head, op)
            if next not in visited:
                visited[next] = op
                to_visit.append(next)

    return sum(visited.keys())


for n in ("example.txt", "input.txt"):
    with open(n, "r") as f:
        data = f.read().strip()
        print(n, part1.__name__, part1(data))
        print(n, part2.__name__, part2(data))
