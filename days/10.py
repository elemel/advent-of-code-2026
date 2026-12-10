from collections import deque
from functools import cache
from heapq import heappop, heappush
from math import prod
from sys import maxsize, stdin

LEFT = -1, 0
RIGHT = 1, 0
UP = 0, -1
DOWN = 0, 1

DIRECTIONS = [LEFT, RIGHT, UP, DOWN]


def add_vec(a, b):
    return a[0] + b[0], a[1] + b[1]


def parse_region(region_str):
    region = {
        (x, y): c
        for y, l in enumerate(region_str.strip().splitlines())
        for x, c in enumerate(l)
    }
    return region


def solve_robot(region, start):
    queue = deque()
    queue.append((0, start))
    visited = set()

    while queue:
        distance, position = queue.popleft()

        if position in visited:
            continue

        visited.add(position)

        if region[position] == "S":
            return distance, position

        for d in DIRECTIONS:
            new_position = add_vec(position, d)

            if region[new_position] == "#":
                continue

            queue.append((distance + 1, new_position))

    raise ValueError(start)


def solve_region(region):
    return sum(solve_robot(region, p)[0] for p in region if region[p] == "@")


def solve_region_bc(region):
    @cache
    def get_shelter_distance(position):
        return solve_robot(region, position)[0]

    def move(position, direction):
        new_position = add_vec(position, direction)
        return new_position if region[new_position] != "#" else position

    robots = tuple(p for p in region if region[p] == "@")
    shelters = tuple(solve_robot(region, start)[1] for start in robots)

    queue = []
    heappush(queue, (0, 0, robots))
    min_distances = {}

    while queue:
        _, distance, positions = heappop(queue)

        if positions == shelters:
            return distance

        if distance >= min_distances.get(positions, maxsize):
            continue

        min_distances[positions] = distance

        for direction in DIRECTIONS:
            new_positions = tuple(move(p, direction) for p in positions)

            if new_positions == positions:
                continue

            new_distance = distance + 1

            if new_distance >= min_distances.get(new_positions, maxsize):
                continue

            heuristic = max(get_shelter_distance(p) for p in new_positions)
            heappush(queue, (new_distance + heuristic, new_distance, new_positions))

    raise ValueError("not found")


def main():
    region_strs = stdin.read().split("\n\n")
    regions = [parse_region(region_str) for region_str in region_strs]
    print(prod(solve_region(region) for region in regions))
    print(prod(solve_region_bc(region) for region in regions))


if __name__ == "__main__":
    main()
