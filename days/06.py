from collections import defaultdict
from math import isqrt
from sys import stdin


def vec_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def vec_sub(a, b):
    return a[0] - b[0], a[1] - b[1]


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
    n = isqrt(len(graph))
    corners = [node for node, nbrs in graph.items() if len(nbrs) == 2]
    start = corners[0]
    n1, n2 = list(graph[start])

    grid = {
        (0, 0): start,
        (1, 0): n1,
        (0, 1): n2,
    }

    placed = {start, n1, n2}

    for step in [(1, 0), (0, 1)]:
        pos = step

        for _ in range(2, n):
            candidates = [
                node for node in graph[grid[pos]]
                if node not in placed and len(graph[node]) <= 3
            ]

            pos = vec_add(pos, step)
            grid[pos] = candidates[0]
            placed.add(candidates[0])

    for y in range(1, n):
        for x in range(1, n):
            pos = x, y
            top = grid[vec_sub(pos, (0, 1))]
            left = grid[vec_sub(pos, (1, 0))]
            common = (graph[top] & graph[left]) - placed
            node = next(iter(common))
            grid[pos] = node
            placed.add(node)

    return grid


def get_orientations(coords):
    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, -x),
    ]

    return [
        {node: fn(x, y) for node, (x, y) in coords.items()}
        for fn in transforms
    ]


def find_center_light(grid):
    n = isqrt(len(grid))
    return grid[n // 2, n // 2]


def find_light_coordinates(grid, anchors, target_id):
    base_coords = {node: pos for pos, node in grid.items()}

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
