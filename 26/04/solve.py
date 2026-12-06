import itertools as it
from pprint import pprint


def barcode(line: str) -> int:
    for sequence_length in range(1, len(line)):
        justwidth = sequence_length - (len(line) % sequence_length)
        jline = line.rjust(justwidth + len(line), "?")
        chunks = it.batched(jline, sequence_length, strict=True)
        columns = zip(*chunks)
        hist = list(map(lambda x: set(c for c in x if c != "?"), columns))
        if all(len(chars) <= 1 for chars in hist):
            return sequence_length
    return len(line)


def part1(data: str) -> int:
    return sum(map(barcode, data.splitlines()))


def part2(data: str) -> int:
    return barcode(data.replace("\n", ""))


for n in ("example.txt", "input.txt"):
    with open(n, "r") as f:
        data = f.read().strip()
        print(n, part1.__name__, part1(data))
        print(n, part2.__name__, part2(data))
