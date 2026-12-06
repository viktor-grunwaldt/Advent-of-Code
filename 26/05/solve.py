from collections.abc import Callable
import re
import itertools as it
from functools import reduce

OPS = {
    r"\[(\d)\]": lambda a: lambda x: x * 10 + int(a),
    r"\[\*(\d+)\]": lambda a: lambda x: x * int(a),
    r"\[/(\d+)\]": lambda a: lambda x: x // int(a),
    r"\[(\d+)->(\d+)\]": lambda a, b: lambda x: int(str(x).replace(a, b)),
    r"\[oct\]": lambda: lambda x: int(f"{x:o}"),
    r"\[bksp\]": lambda: lambda x: x // 10,
}


def parse_op(op: str) -> Callable:
    for pattern, make in OPS.items():
        if m := re.fullmatch(pattern, op):
            return make(*m.groups())
    raise ValueError(f"unknown op: {op}")


def execute(ops: list[Callable]):
    return reduce(lambda x, f: f(x), ops, initial=0)


def apply(x, f):
    y = f(x)
    return y if y < 10000 else x


def part1(data: str) -> int:
    ops = list(map(parse_op, data.split()))
    res = set(map(execute, it.product(ops, repeat=3)))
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
