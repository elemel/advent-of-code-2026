from collections import deque
from functools import cache
from heapq import heappop, heappush
from sys import stdin

UP = "U"
DOWN = "D"
LEFT = "L"
RIGHT = "R"

SIDES = UP, DOWN, LEFT, RIGHT

DIRECTIONS = {
    UP: (0, -1),
    DOWN: (0, 1),
    LEFT: (-1, 0),
    RIGHT: (1, 0),
}

OPPOSITE_SIDE = {
    UP: DOWN,
    DOWN: UP,
    LEFT: RIGHT,
    RIGHT: LEFT,
}


def parse_grid(section):
    lines = [line.strip() for line in section.splitlines()]

    return {
        (x, y): cell
        for y, line in enumerate(lines)
        for x, cell in enumerate(line)
    }


def parse_room(block):
    header, rec_part, mun_part = block.strip().split("\n\n")
    prefix, name, suffix = header.strip().split('"')

    if prefix != "Room " or suffix != ":":
        raise ValueError(f"Unexpected header format: {header}")

    rec_grid = parse_grid(rec_part)
    mun_grid = parse_grid(mun_part)
    return name, (rec_grid, mun_grid)


def parse_rooms(text):
    blocks = text.strip().split("\n\n\n")
    return dict(parse_room(block) for block in blocks if block.strip())


def get_side_coords(grid):
    n = max(x for x, _ in grid) + 1
    mid = n // 2

    return {
        UP: (mid, 0),
        DOWN: (mid, n - 1),
        LEFT: (0, mid),
        RIGHT: (n - 1, mid),
    }


def main():
    rooms = parse_rooms(stdin.read())
    sample_grid, _ = next(iter(rooms.values()))
    exits = get_side_coords(sample_grid)

    @cache
    def get_mundane_from_side(room_type, start_side):
        _, grid = rooms[room_type]
        start_pos = exits[start_side]

        if grid.get(start_pos) != ".":
            return {}

        queue = deque([(0, start_pos)])
        visited = {start_pos: 0}

        while queue:
            d, pos = queue.popleft()
            x, y = pos

            for dx, dy in DIRECTIONS.values():
                next_pos = x + dx, y + dy

                if grid.get(next_pos) == "." and next_pos not in visited:
                    visited[next_pos] = d + 1
                    queue.append((d + 1, next_pos))

        return {
            end_side: visited[end_pos]
            for end_side, end_pos in exits.items()
            if end_side != start_side and end_pos in visited
        }

    @cache
    def get_recursive_from_side(room_type, depth, start_side):
        rec_grid, _ = rooms[room_type]
        start_node = exits[start_side], start_side

        pq = [(0, start_node)]
        best = {start_node: 0}

        while pq:
            d, u = heappop(pq)

            if d > best[u]:
                continue

            pos, side = u
            x, y = pos
            sub_room = rec_grid[pos]
            neighbors = []

            for next_side in SIDES:
                if next_side != side:
                    w = get_shortest_path(sub_room, depth - 1, side, next_side)

                    if w is not None:
                        neighbors.append(((pos, next_side), w))

            dx, dy = DIRECTIONS[side]
            next_pos = x + dx, y + dy

            if next_pos in rec_grid:
                neighbors.append(((next_pos, OPPOSITE_SIDE[side]), 1))

            for v, w in neighbors:
                nd = d + w

                if nd < best.get(v, float("inf")):
                    best[v] = nd
                    heappush(pq, (nd, v))

        return {
            end_side: best[end_pos, end_side]
            for end_side, end_pos in exits.items()
            if end_side != start_side and (end_pos, end_side) in best
        }

    def get_shortest_path(room_type, depth, start_side, end_side):
        if depth == 0:
            dists = get_mundane_from_side(room_type, start_side)
        else:
            dists = get_recursive_from_side(room_type, depth, start_side)

        return dists.get(end_side)

    print(get_shortest_path("T", 9, LEFT, RIGHT))


if __name__ == "__main__":
    main()
