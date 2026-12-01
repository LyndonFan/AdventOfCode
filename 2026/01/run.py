# year 2026 day 1
import os
import re
from dataclasses import dataclass
from typing import Union, Any
import heapq

import numpy as np
from collections import Counter

CWD = os.path.dirname(os.path.abspath(__file__))


def parse(inp):
    data = inp.split("\n")
    return [int(x) for x in data]


def part_a(inp):
    data = parse(inp)
    counts = Counter(data)
    frequencies = list(counts.items())
    frequencies.sort(key=lambda tup: tup[1], reverse=True)
    res = 1
    for k, _ in frequencies[:3]:
        res *= k
    return res


def part_b(inp):
    data = parse(inp)
    counts = Counter(data)
    frequencies = list(counts.items())
    frequencies.sort(key=lambda tup: tup[1], reverse=False)
    res = 1
    for k, _ in frequencies[:3]:
        res *= k
    return res


if __name__ == "__main__":
    with open(f"{CWD}/test.txt", "r") as f:
        inp = f.read().strip()
    print("Testing  (a):", part_a(inp))
    print("Expected (a):", 186276)
    print("Testing  (b):", part_b(inp))
    print("Expected (b):", 193050)
    with open(f"{CWD}/input.txt", "r") as f:
        inp = f.read().strip()
    print("Actual   (a):", part_a(inp))
    print("Actual   (b):", part_b(inp))
