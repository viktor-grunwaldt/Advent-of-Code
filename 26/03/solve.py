def part1(data: str) -> int:
    grid = data.splitlines()
    ct = 0
    for i, line in enumerate(grid[:-1]):
        for j, c in enumerate(line[:-1]):
            for k, d in enumerate(line[j + 1 :]):
                k += j + 1
                l = i + k - j
                try:
                    if c == d == grid[l][j] == grid[l][k] == "#":
                        ct += 1
                except IndexError:
                    continue

    return ct


class P:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, oth):
        return P(self.x + oth.x, self.y + oth.y)

    def __sub__(self, oth):
        return P(self.x - oth.x, self.y - oth.y)

    def of(self, g):
        if self.x < 0 or self.y < 0:
            raise IndexError()
        return g[self.x][self.y]

    def rot(self):
        """rotate counterclockwise"""
        return P(-self.y, self.x)

    def __repr__(self):
        return f"P(x={self.x}, y={self.y})"


def part2(data: str) -> int:
    grid = data.splitlines()
    ct = 0
    for i, line in enumerate(grid):
        for j, c in enumerate(line):
            if c != "#":
                continue
            tail = P(i, j)  # tail.of(grid) == c
            for m in range(i + 1):
                for k in range(j):
                    head = P(m, k)
                    if head.of(grid) != "#":
                        continue
                    vec = head - tail
                    headb = head + vec.rot()
                    tailb = tail + vec.rot()
                    try:
                        if headb.of(grid) == tailb.of(grid) == "#":
                            # print("  ", tail, head)
                            ct += 1
                    except IndexError:
                        continue

    return ct


for f in ("example.txt", "input.txt"):
    with open(f, "r") as ff:
        data = ff.read()
        print("p1", f, part1(data))
        # if f != "example.txt":
        #     continue
        print("p2", f, part2(data))
