# year 2026 day 4
import os
from textwrap import dedent

CWD = os.path.dirname(os.path.abspath(__file__))


def parse(inp):
    data = inp.split("\n")
    return data

def _part_a(line: str) -> int:
    if set(list(line)) == set("?"):
        return 1
    n = len(line)
    for x in range(1, n):
        okay = True
        buckets = [None if c == "?" else c for c in line[:x]]
        for i, c in enumerate(line[x:]):
            if c == "?":
                continue
            if buckets[i%x] is None:
                buckets[i%x] = c
            if buckets[i%x] != c:
                okay = False
                break
        if okay:
            return x
    return n

def part_a(inp):
    data = parse(inp)
    res = 0
    for line in data:
        x = _part_a(line)
        if len(data) <= 10:
            print(line, x)
        res += x
    return res


def part_b(inp):
    data = parse(inp)
    line = "".join(data)
    return _part_a(line)


if __name__ == "__main__":
    with open(f"{CWD}/test.txt", "r") as f:
        inp = f.read().strip()
    print("Testing  (a):", part_a(inp))
    print("Expected (a):", 16)
    inp = dedent("""
    rro??
    ?g
    ?g???
    ??r?????
    ??g?
    ??
    yy?v?o
    ???v
    b?g??
    ?y??v?or
    ????r?o
    ??
    ?????
    ?r??v?r
    """)
    print("Testing  (b):", part_b(inp))
    print("Expected (b):", 16)
    with open(f"{CWD}/input.txt", "r") as f:
        inp = f.read().strip()
    print("Actual   (a):", part_a(inp))
    print("Actual   (b):", part_b(inp))
