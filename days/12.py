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


def get_side_coords(grid_size):
    mid = grid_size // 2

    return {
        UP: (mid, 0),
        DOWN: (mid, grid_size - 1),
        LEFT: (0, mid),
        RIGHT: (grid_size - 1, mid),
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
    blocks = [block for block in text.strip().split("\n\n\n") if block.strip()]
    return dict(parse_room(block) for block in blocks)


def validate_rooms(rooms):
    if "T" not in rooms:
        raise ValueError('Missing starting room "T"')

    sample_rec, _ = rooms["T"]
    width = max(x for x, _ in sample_rec) + 1
    height = max(y for _, y in sample_rec) + 1

    if width != height:
        raise ValueError(f"Expected square grid, got {width}x{height}")

    grid_size = width

    if grid_size % 2 == 0:
        raise ValueError(f"Expected odd grid size, got {grid_size}")

    expected_coords = {(x, y) for y in range(grid_size) for x in range(grid_size)}
    doorways = set(get_side_coords(grid_size).values())

    for name, (rec_grid, mun_grid) in rooms.items():
        if rec_grid.keys() != expected_coords or mun_grid.keys() != expected_coords:
            raise ValueError(f"Room {name} is not a {grid_size}x{grid_size} square grid")

        if any(cell not in rooms for cell in rec_grid.values()):
            raise ValueError(f"Room {name} references an unknown room type")

        for (x, y), cell in mun_grid.items():
            is_border = x in (0, grid_size - 1) or y in (0, grid_size - 1)

            if is_border:
                expected = "." if (x, y) in doorways else "#"

                if cell != expected:
                    raise ValueError(f"Invalid doorway layout in room {name}")

    return grid_size


def main():
    rooms = parse_rooms(stdin.read())
    grid_size = validate_rooms(rooms)
    exits = get_side_coords(grid_size)

    @cache
    def get_mundane_from_side(room_type, start_side):
        _, grid = rooms[room_type]
        start_pos = exits[start_side]
        queue = deque([(0, start_pos)])
        visited = {start_pos: 0}

        while queue:
            dist, pos = queue.popleft()
            x, y = pos

            for dx, dy in DIRECTIONS.values():
                next_pos = x + dx, y + dy

                if grid.get(next_pos) == "." and next_pos not in visited:
                    visited[next_pos] = dist + 1
                    queue.append((dist + 1, next_pos))

        return {
            end_side: visited[end_pos]
            for end_side, end_pos in exits.items()
            if end_side != start_side and end_pos in visited
        }

    @cache
    def get_recursive_from_side(room_type, depth, start_side):
        rec_grid, _ = rooms[room_type]
        start_node = exits[start_side], start_side

        heap = [(0, start_node)]
        best = {start_node: 0}

        while heap:
            dist, node = heappop(heap)

            if dist > best[node]:
                continue

            pos, side = node
            x, y = pos
            sub_room = rec_grid[pos]

            neighbors = [
                ((pos, next_side), weight)
                for next_side in SIDES
                if next_side != side
                for weight in [get_shortest_path(sub_room, depth - 1, side, next_side)]
                if weight is not None
            ]

            dx, dy = DIRECTIONS[side]
            next_pos = x + dx, y + dy

            if next_pos in rec_grid:
                neighbors.append(((next_pos, OPPOSITE_SIDE[side]), 1))

            for neighbor, weight in neighbors:
                new_dist = dist + weight

                if new_dist < best.get(neighbor, float("inf")):
                    best[neighbor] = new_dist
                    heappush(heap, (new_dist, neighbor))

        return {
            end_side: best[end_pos, end_side]
            for end_side, end_pos in exits.items()
            if end_side != start_side and (end_pos, end_side) in best
        }

    def get_shortest_path(room_type, depth, start_side, end_side):
        if depth == 0:
            return get_mundane_from_side(room_type, start_side).get(end_side)

        return get_recursive_from_side(room_type, depth, start_side).get(end_side)

    print(get_shortest_path("T", 9, LEFT, RIGHT))


if __name__ == "__main__":
    main()
