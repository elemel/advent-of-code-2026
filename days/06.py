from collections import defaultdict
import math
from sys import stdin


def vec_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def vec_sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def vec_neg(v):
    return -v[0], -v[1]


def parse_graph(lines):
    graph = defaultdict(set)

    for line in lines:
        node_str, neighbors_str = line.split("-")
        u = int(node_str)

        for v_str in neighbors_str.split(","):
            v = int(v_str)
            graph[u].add(v)
            graph[v].add(u)

    return graph


def reconstruct_grid(graph):
    n = math.isqrt(len(graph))
    grid = [[0] * n for _ in range(n)]
    placed = set()

    corners = [node for node, nbrs in graph.items() if len(nbrs) == 2]
    start = corners[0]
    n1, n2 = list(graph[start])

    grid[0][0] = start
    grid[0][1] = n1
    grid[1][0] = n2
    placed.update([start, n1, n2])

    for c in range(2, n):
        candidates = [
            x for x in graph[grid[0][c - 1]] if x not in placed and len(graph[x]) <= 3
        ]
        grid[0][c] = candidates[0]
        placed.add(candidates[0])

    for r in range(2, n):
        candidates = [
            x for x in graph[grid[r - 1][0]] if x not in placed and len(graph[x]) <= 3
        ]
        grid[r][0] = candidates[0]
        placed.add(candidates[0])

    for r in range(1, n):
        for c in range(1, n):
            common = (graph[grid[r - 1][c]] & graph[grid[r][c - 1]]) - placed
            node = next(iter(common))
            grid[r][c] = node
            placed.add(node)

    return grid


def get_orientations(coords):
    transforms = [
        lambda v: v,
        lambda v: vec_neg((v[1], -v[0])),
        vec_neg,
        lambda v: (v[1], -v[0]),
        lambda v: (-v[0], v[1]),
        lambda v: vec_neg((-v[0], v[1])),
        lambda v: (v[1], v[0]),
        lambda v: vec_neg((v[1], v[0])),
    ]

    return [
        {node: fn(pos) for node, pos in coords.items()}
        for fn in transforms
    ]


def find_center_light(grid):
    n = len(grid)
    return grid[n // 2][n // 2]


def find_light_coordinates(grid, anchors, target_id):
    n = len(grid)

    base_coords = {
        grid[r][c]: (c, r)
        for r in range(n)
        for c in range(n)
    }

    anchor_ids = list(anchors.keys())
    ref_id = anchor_ids[0]

    for oriented in get_orientations(base_coords):
        offset = vec_sub(anchors[ref_id], oriented[ref_id])

        if all(
            vec_add(oriented[aid], offset) == anchors[aid]
            for aid in anchor_ids
        ):
            return vec_add(oriented[target_id], offset)

    raise ValueError("No valid orientation found.")


def main():
    lines = [line.strip() for line in stdin if line.strip()]
    graph = parse_graph(lines)
    grid = reconstruct_grid(graph)

    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    center_light = find_center_light(grid)
    target_coords = find_light_coordinates(grid, anchors, target_id=2026)

    print(center_light)
    print(f"{target_coords[0]},{target_coords[1]}")


if __name__ == "__main__":
    main()
