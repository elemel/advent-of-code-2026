from math import isqrt
from sys import stdin


def get_triangular_number(n: int) -> int:
    return n * (n + 1) // 2


def get_triangular_root(x: int) -> int:
    return (isqrt(8 * x + 1) - 1) // 2


def generate_letter(seed: str, index: int) -> str:
    while index >= len(seed):
        tri_offset = index - len(seed)
        prev_row_count = get_triangular_root(tri_offset)
        row_start = get_triangular_number(prev_row_count)
        row_offset = tri_offset - row_start
        row_length = prev_row_count + 1
        rev_row_offset = row_length - 1 - row_offset
        index = prev_row_count + rev_row_offset

    return seed[index]


def generate_password(seed: str, start: int, length: int) -> str:
    return "".join(generate_letter(seed, i) for i in range(start, start + length))


def main() -> None:
    _, seed, _, _, start_str, _, _, length_str = stdin.read().split()
    start = int(start_str) - 1
    length = int(length_str)

    for i in [start, start + 100_000_000_000_000]:
        print(generate_password(seed, i, length))


if __name__ == "__main__":
    main()
