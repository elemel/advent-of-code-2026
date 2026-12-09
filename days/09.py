from sys import stdin

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
LEFT, RIGHT, UP, DOWN = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS = (LEFT, RIGHT, UP, DOWN)
SHAPES = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {RIGHT, DOWN},
    "7": {LEFT, DOWN},
    "L": {RIGHT, UP},
    "J": {LEFT, UP},
}


def step(pos, d):
    return pos[0] + d[0], pos[1] + d[1]


def opp(d):
    return -d[0], -d[1]


def shape_for(dirs):
    for shape, shape_dirs in SHAPES.items():
        if dirs == shape_dirs:
            return shape

    raise ValueError(dirs)


def build_board(lines):
    raw = {(x, y): ch for y, line in enumerate(lines) for x, ch in enumerate(line) if ch != "#"}
    board = {pos: (set(DIRS) if ch == "." else set(SHAPES[ch])) for pos, ch in raw.items()}

    # Establish symmetry invariant: keep d only if neighbor exists and allows opp(d)
    for pos, dirs in board.items():
        for d in list(dirs):
            nxt = step(pos, d)

            if nxt not in board or opp(d) not in board[nxt]:
                dirs.remove(d)

        assert len(dirs) >= 2, f"Invalid initial cell at {pos}: {dirs}"

    return board


def disconnect(board, pos, d):
    nxt = step(pos, d)
    assert d in board[pos] and opp(d) in board[nxt], f"Broken edge invariant between {pos} and {nxt}"

    board[pos].remove(d)
    board[nxt].remove(opp(d))

    assert len(board[pos]) >= 2 and len(board[nxt]) >= 2, f"Over-constrained cell near {pos}"


def resolve_forced_tiles(board):
    changed = True

    while changed:
        changed = False

        for pos, dirs in board.items():
            if len(dirs) == 2:
                continue

            confirmed = {d for d in dirs if len(board[step(pos, d)]) == 2}

            if len(confirmed) == 2:
                for d in list(dirs - confirmed):
                    disconnect(board, pos, d)

                changed = True


def trace_strand_end(board, start, first_dir):
    curr = step(start, first_dir)
    prev_d = opp(first_dir)
    length = 2

    while len(board[curr]) == 2:
        [next_d] = board[curr] - {prev_d}
        curr = step(curr, next_d)
        prev_d = opp(next_d)
        length += 1

    return curr, length


def eliminate_premature_loops(board):
    changed = False

    for pos, dirs in board.items():
        if len(dirs) <= 2:
            continue

        for d in list(dirs):
            if d not in dirs:
                continue

            other_end, length = trace_strand_end(board, pos, d)

            if length < 3 or length == len(board):
                continue

            closing_dir = other_end[0] - pos[0], other_end[1] - pos[1]

            if closing_dir not in dirs:
                continue

            disconnect(board, pos, closing_dir)
            changed = True

            if len(dirs) <= 2:
                break

    return changed


def print_time(board):
    return sum(
        PRINT_TIMES[shape_for(dirs)] * (1 + y + x * 1000)
        for (x, y), dirs in board.items()
        if len(dirs) == 2
    )


def main():
    lines = [line.strip() for line in stdin if line.strip()]
    board = build_board(lines)

    resolve_forced_tiles(board)
    print(print_time(board))

    while eliminate_premature_loops(board):
        resolve_forced_tiles(board)

    assert all(len(dirs) == 2 for dirs in board.values()), "Unresolved cells remain"
    print(print_time(board))


if __name__ == "__main__":
    main()
