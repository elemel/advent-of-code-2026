from collections import defaultdict
from itertools import combinations
from sys import stdin


def parse_trees(block: str) -> set[tuple[int, int]]:
    return {
        (x, y)
        for y, line in enumerate(block.splitlines())
        for x, ch in enumerate(line.strip())
        if ch == "#"
    }


def solve_part_1(trees: set[tuple[int, int]]) -> int:
    by_row = defaultdict(list)

    for x, y in trees:
        by_row[y].append(x)

    squares = set()

    for y, xs in by_row.items():
        for x1, x2 in combinations(xs, 2):
            d = abs(x2 - x1)

            for dy in [-d, d]:
                p3, p4 = (x1, y + dy), (x2, y + dy)

                if p3 in trees and p4 in trees:
                    p1, p2 = (x1, y), (x2, y)
                    squares.add(frozenset([p1, p2, p3, p4]))

    return len(squares)


def solve_part_2(trees: set[tuple[int, int]]) -> int:
    squares = set()

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1

        for perp_x, perp_y in [(-dy, dx), (dy, -dx)]:
            p3 = x1 + perp_x, y1 + perp_y
            p4 = x2 + perp_x, y2 + perp_y

            if p3 in trees and p4 in trees:
                p1, p2 = (x1, y1), (x2, y2)
                squares.add(frozenset([p1, p2, p3, p4]))

    return len(squares)


if __name__ == "__main__":
    trees = parse_trees(stdin.read().strip())
    print(solve_part_1(trees))
    print(solve_part_2(trees))
