# year 2026 day 3
import os
import re
from textwrap import dedent

CWD = os.path.dirname(os.path.abspath(__file__))


def parse(inp):
    data = inp.split("\n")
    m, n = len(data), len(data[0])
    positions = set()
    for i, row in enumerate(data):
        for j, c in enumerate(row):
            if c == "#":
                positions.add((i,j))
    return m, n, positions


def part_a(inp):
    m, n, positions = parse(inp)
    res = 0
    for d in range(1, min(m,n)):
        for x, y in positions:
            if (x+d, y) in positions and (x, y+d) in positions and (x+d, y+d) in positions:
                res += 1
    return res


def highlight_input(inp: list[str], points: list[tuple[int, int]]):
    xs = [list(x) for x in inp.split("\n")]
    for idx, (i, j) in enumerate(points):
        xs[i][j] = str(idx)
    print("\n".join("".join(x) for x in xs))

def part_b(inp):
    """
    To avoid double counting, for each square, we find it by
    its point on the topmost row, and leftmost column on ties.
    So given this point (r,c), find its other point
    on the same row / below it and to its right,
    but on the closest vertical row
    e.g.
    .s...
    ....t
    .....
    #....
    ...#.
    for the square, s is the starting point, t is the next one

    Then we know t has coordinates (r+a,c+b)
    where a>=0, b>0. Then the rest are (r-b,c+a) and (r+a-b,c+a+b)
    Note b is not affected by a, e.g.
    ...s.
    #....
    .....
    ....t
    .#...
    """
    m, n, positions = parse(inp)
    res = 0
    for a in range(min(m,n)):
        for b in range(1, min(m,n)):
            for r, c in positions:
                points = [(r,c),(r+a,c+b),(r+a-b,c+a+b),(r-b,c+a)]
                if all(pt in positions for pt in points[1:]):
                    res += 1
                    if max(m,n) <= 10:
                        print((r,c), (r+a,c+b))
                        highlight_input(inp, points)
    return res


if __name__ == "__main__":
    inp = dedent("""
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """).strip()
    print(inp)
    print("Testing  (a):", part_a(inp))
    print("Expected (a):", 2)
    inp = dedent("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """).strip()
    print(inp)
    print("Testing  (b):", part_b(inp))
    print("Expected (b):", 5)
    with open(f"{CWD}/input.txt", "r") as f:
        inp = f.read().strip()
    print("Actual   (a):", part_a(inp))
    print("Actual   (b):", part_b(inp))
