from dataclasses import dataclass
from collections import defaultdict
import re
import math
import itertools as it
import more_itertools as mit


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


def reconstruct_grid(g: defaultdict[int, list[int]]) -> list[list[int]]:
    side = math.isqrt(len(g))
    assert side**2 == len(g)
    grid: list[list[int | None]] = [[None] * side for _ in range(side)]
    by_degree = mit.map_reduce(g.items(), lambda kv: len(kv[1]))
    assert by_degree[2].__len__() == 4
    assert by_degree[3].__len__() == 4 * (side - 2)
    # arbitrarily decide first corner found is at 0,0
    corner_id, corner_adj = by_degree[2][0]
    grid[0][0] = corner_id
    # arbitrarily decide first edge found is at 0,1
    grid[0][1] = corner_adj[0]
    grid[1][0] = corner_adj[1]

    # fill edges, going counterclockwise
    dir = P(1, 0)
    pos = P(1, 0)
    x = dir.of(grid)
    y = corner_id
    assert x is not None

    while True:
        candidates = g[x]
        if len(candidates) == 2:
            dir = dir.rot()
        pos += dir
        if pos.of(grid) is not None:
            break
        # next grid edge
        newxs = list(v for v in candidates if len(g[v]) < 4 and v != y)
        newx = newxs[0]
        grid[pos.x][pos.y] = newx
        x, y = newx, x

    for i, line in enumerate(grid[1:-1], start=1):
        for j, _ in enumerate(line[1:-1], start=1):
            a = grid[i][j - 1]
            b = grid[i - 1][j]
            c = grid[i - 1][j - 1]
            assert a is not None
            assert b is not None
            assert c is not None
            line[j] = next(x for x in g[a] if x != c and x in g[b])

    return grid  # ty: ignore[invalid-explicit-return]


def load_graph(data: str):
    g: defaultdict[int, list[int]] = defaultdict(list)
    for line in data.splitlines():
        v, *neigh = map(int, re.findall(r"\d+", line))
        g[v].extend(neigh)
        for n in neigh:
            g[n].append(v)
    return g


def part1(data: str):
    grid = reconstruct_grid(load_graph(data))
    n = len(grid)
    return grid[n // 2][n // 2]


GROUP = {
    "identity": lambda i, j, n: (i, j),
    "rot90_cw": lambda i, j, n: (n - 1 - j, i),
    "rot180": lambda i, j, n: (n - 1 - i, n - 1 - j),
    "rot270_cw": lambda i, j, n: (j, n - 1 - i),
    "flip_h": lambda i, j, n: (i, n - 1 - j),
    "flip_v": lambda i, j, n: (n - 1 - i, j),
    "transpose": lambda i, j, n: (j, i),
    "anti_transpose": lambda i, j, n: (n - 1 - j, n - 1 - i),
}


def part2(data: str) -> str:
    g = load_graph(data)
    grid = reconstruct_grid(g)
    n = len(grid)
    id1 = P(47, 30)  # The light with ID 1 goes at coordinates 47,30.
    id2 = P(29, 59)  # The light with ID 2 goes at coordinates 29,59.
    id3 = P(56, 35)  # The light with ID 3 goes at coordinates 56,35.
    # besides transformations, also an offset exists
    # absolute coordinates of id
    aid = {x.of(grid): x for x in map(P.fromtuple, it.product(range(n), repeat=2))}
    fnp = lambda f: lambda p: p.fromtuple(f(p.x, p.y, n))
    # offset should be easy to compute but I'm giga cooked
    # for offset in map(P.fromtuple, it.product(range(-100, 100), repeat=2)):
    #     for fn in map(fnp, GROUP.values()):
    #         if set(
    #             (
    #                 fn(aid[1]) + offset,
    #                 fn(aid[2]) + offset,
    #                 fn(aid[3]) + offset,
    #             )
    #         ) == set((id1, id2, id3)):
    #             return fn(aid[2026]) + offset
    # clanker's improvement:
    for fn in map(fnp, GROUP.values()):
        offset = id1 - fn(aid[1])
        if fn(aid[2]) + offset == id2 and fn(aid[3]) + offset == id3:
            return fn(aid[2026]) + offset

    raise ValueError("Unable to guess coordinate system, is data invalid?")


for n in ("example.txt", "input.txt"):
    with open(n, "r") as f:
        data = f.read().strip()
        print(n, part1.__name__, part1(data))
        if n != "input.txt":
            continue
        print(n, part2.__name__, part2(data))
