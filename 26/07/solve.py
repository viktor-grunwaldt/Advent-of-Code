import re
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class P:
    x: int
    y: int

    def __add__(self, oth) -> P:
        return P(self.x + oth.x, self.y + oth.y)

    def __sub__(self, oth) -> P:
        return P(self.x - oth.x, self.y - oth.y)

    def of[A](self, g: list[list[A]]) -> A:
        if self.x < 0 or self.y < 0:
            raise IndexError()
        return g[self.x][self.y]

    def rot(self) -> P:
        """rotate counterclockwise"""
        return P(-self.y, self.x)

    def __repr__(self) -> str:
        return f"P(x={self.x}, y={self.y})"

    @classmethod
    def fromtuple(cls, xy) -> P:
        return cls(xy[0], xy[1])


def p_line(line):
    if m := re.fullmatch(r"(\w+) is at (\d+),(\d+)", line):
        v, x, y = m.groups(0)
        return (v, ("val", P(int(x), int(y))))
    if m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        v, x, y, w = m.groups()
        return v, ("add", (w, P(int(x), int(y))))
    if m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        v, a, b = m.groups()
        return v, ("mid", (a, b))
    raise ValueError(line)


def part1(data: str):
    ops = dict(map(p_line, data.splitlines()))

    def execute(x: str) -> P:
        match ops[x]:
            case "val", val:
                return val
            case "add", (w, vec):
                res = execute(w)
                ops[x] = ("val", res + vec)
                return res + vec
            case "mid", (l, r):
                res = execute(l) + execute(r)
                res = P(res.x // 2, res.y // 2)
                ops[x] = ("val", res)
                return res
        raise ValueError(x, ops[x])

    return execute("SHOVEL")


def part2(data: str):
    return NotImplemented


for n in ("example.txt", "input.txt"):
    with open(n, "r") as f:
        data = f.read().strip()
        print(n, part1.__name__, part1(data))
        if n != "input.txt":
            continue
        print(n, part2.__name__, part2(data))
