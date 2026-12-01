from collections import Counter
import math


def part1(data: str):
    mc = Counter(data.splitlines()).most_common(3)
    return math.prod(int(val.strip()) for val, ct in mc)


def part2(data: str):
    mc = Counter(data.splitlines()).most_common()
    return math.prod(int(val.strip()) for val, ct in mc[-3:])


for file in ("input.txt", "example.txt"):
    with open(file, "r") as f:
        data = f.read().strip()
        print(part1(data))
        print(part2(data))
