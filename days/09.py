from sys import stdin

PRINT_TIMES_STR = """
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.
"""

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

LEFT = -1, 0
RIGHT = 1, 0
UP = 0, -1
DOWN = 0, 1

CONNECTIONS = {
    "|": (UP, DOWN),
    "-": (LEFT, RIGHT),
    "F": (RIGHT, DOWN),
    "7": (LEFT, DOWN),
    "L": (RIGHT, UP),
    "J": (LEFT, UP),
}


def reverse_direction(d):
    dx, dy = d
    return -dx, -dy


def add_vectors(a, b):
    ax, ay = a
    bx, by = b
    return ax + bx, ay + by


def deduce_connection(tiles, a, d):
    b = add_vectors(a, d)
    neighbor = tiles.get(b, "#")

    if neighbor == ".":
        return None

    if neighbor == "#":
        return False

    return reverse_direction(d) in CONNECTIONS[neighbor]


def deduce_shape(tiles, position):
    tile = tiles[position]

    if tile != ".":
        return tile

    shapes = []

    for shape, directions in CONNECTIONS.items():
        can_connect = True

        for direction in directions:
            if deduce_connection(tiles, position, direction) == False:
                can_connect = False

        if can_connect:
            shapes.append(shape)

    if len(shapes) == 1:
        return shapes[0]

    shapes = []

    for shape, directions in CONNECTIONS.items():
        count = 0

        for direction in directions:
            if deduce_connection(tiles, position, direction) == True:
                count += 1

        if count == 2:
            shapes.append(shape)

    if len(shapes) == 1:
        return shapes[0]

    return tile


def can_fit_shape(tiles, position, shape):
    shape_directions = CONNECTIONS[shape]

    for direction in [LEFT, RIGHT, UP, DOWN]:
        connection = deduce_connection(tiles, position, direction)

        if connection == True and direction not in shape_directions:
            return False

        if connection == False and direction in shape_directions:
            return False

    return True


def deduce_shape_candidates(tiles, position):
    tile = tiles[position]

    if tile != ".":
        return tile

    return [shape for shape in CONNECTIONS if can_fit_shape(tiles, position, shape)]


def deduce_shapes(tiles):
    changed = True

    while changed:
        changed = False

        for position, tile in tiles.items():
            new_tile = deduce_shape(tiles, position)

            if new_tile != tile:
                tiles[position] = new_tile
                changed = True


def get_print_time(tiles, position):
    x, y = position
    tile = tiles[position]

    if tile not in PRINT_TIMES:
        return 0

    factor = 1 + y + x * 1000
    return PRINT_TIMES[tile] * factor


def get_total_print_time(tiles):
    return sum(get_print_time(tiles, position) for position in tiles)


def print_board(tiles):
    min_x = min(x for x, y in tiles)
    max_x = max(x for x, y in tiles)
    min_y = min(y for x, y in tiles)
    max_y = max(y for x, y in tiles)

    for y in range(min_y, max_y + 1):
        print("".join(tiles[x, y] for x in range(min_x, max_x + 1)))


def walk(tiles, start_position, position, direction, visited):
    if position == start_position:
        print()
        print("LOOP", len(tiles), len(visited))
        print()

    if visited and position == start_position:
        return len(visited) == len(tiles)

    if position in visited:
        return False

    visited.add(position)
    tile = tiles[position]

    # Turn
    [new_direction] = set(CONNECTIONS[tile]) - {reverse_direction(direction)}

    new_position = add_vectors(position, new_direction)
    new_tile = tiles[new_position]

    if new_tile == "#":
        raise ValueError("#")

    if new_tile in CONNECTIONS:
        if walk(tiles, start_position, new_position, new_direction, visited):
            return True
        else:
            visited.remove(position)
            return False

    if new_tile != ".":
        raise ValueError(new_tile)

    print(position, tiles[position], new_position, deduce_shape_candidates(tiles, new_position))

    for new_tile in deduce_shape_candidates(tiles, new_position):
        print(f"Trying {new_tile}")
        tiles[new_position] = new_tile

        if walk(tiles, start_position, new_position, new_direction, visited):
            return True

        tiles[new_position] = "."

    visited.remove(position)
    print(f"Failed at {position}")
    print()
    print_board(tiles)
    print()
    return False


def start_walk(tiles):
    start_positions = [position for position in tiles if tiles[position] in CONNECTIONS]
    start_position = start_positions[0]
    start_tile = tiles[start_position]
    start_direction = reverse_direction(CONNECTIONS[start_tile][0])
    return walk(tiles, start_position, start_position, start_direction, set())


def main() -> None:
    lines = [line.strip() for line in stdin if line.strip()]
    tiles = {(x, y): tile for y, line in enumerate(lines) for x, tile in enumerate(line)}
    deduce_shapes(tiles)
    print(get_total_print_time(tiles))
    print(start_walk(tiles))
    # print_board(tiles)
    print(get_total_print_time(tiles))


if __name__ == "__main__":
    main()
