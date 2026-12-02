import itertools as it

pattern = "oygbvr"

distances = {
    (a, b): (
        ((pattern.index(b) - pattern.index(a) + len(pattern)) % len(pattern))
        or len(pattern)
    )
    for a, b in it.product(pattern, repeat=2)
}


def part1(data: str) -> int:
    return sum(map(distances.get, zip("r" + data, data)))


def part2(data: str) -> int:
    data = "".join(c * data.count(c) for c in pattern[::-1]).strip()
    return sum(map(distances.get, zip("r" + data, data)))


for filename in ("example.txt", "input.txt"):
    with open(filename, "r") as f:
        print(filename, part1(data := f.read().strip()))
        print(filename, part2(data))
