# year 2026 day 2
import os
from collections import Counter

CWD = os.path.dirname(os.path.abspath(__file__))


def parse(inp):
    data = inp.split("\n")
    return data[0]


indexes = {x: i for i, x in enumerate("roygbv")}

def part_a(inp):
    data = parse(inp)
    res = 0
    curr = "r"
    for c in data:
        if c == curr:
            res += 6
        else:
            res += (indexes[c] - indexes[curr] + 6) % 6
            curr = c
    return res


def part_b(inp):
    data = parse(inp)
    counts = Counter(data)
    res = 0
    curr = "r"
    for c in "r" + "oygbv"[::-1]:
        if counts[c] == 0:
            continue
        if curr == c:
            res += counts[c] * 6
            continue
        res += (indexes[c] - indexes[curr] + 6) % 6
        res += (counts[c] - 1) * 6
        curr = c
    return res


if __name__ == "__main__":
    # diff inputs
    inp = "vvvvv"
    print("Testing  (a):", inp, part_a(inp))
    print("Expected (a):", 35)
    inp = "roygbvroygbvroygbv"
    print("Testing  (b):", inp, part_b(inp))
    print("Expected (b):", 103)
    with open(f"{CWD}/input.txt", "r") as f:
        inp = f.read().strip()
    print("Actual   (a):", part_a(inp))
    print("Actual   (b):", part_b(inp))
