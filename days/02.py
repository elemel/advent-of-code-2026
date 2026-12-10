from collections import Counter
import sys

COLORS = "roygbv"


def get_distance(current_color: str, target_color: str) -> int:
    diff = (COLORS.index(target_color) - COLORS.index(current_color)) % 6
    return 6 if diff == 0 else diff


def solve_part_1(program: str) -> int:
    current_color = "r"
    total_distance = 0

    for target_color in program:
        total_distance += get_distance(current_color, target_color)
        current_color = target_color

    return total_distance


def solve_part_2(program: str) -> int:
    counts = Counter(program)
    current_color = "r"
    total_distance = 0

    def step_distance(target_color: str) -> int:
        return get_distance(current_color, target_color)

    for _ in range(len(program)):
        available_colors = (
            color for color, count in counts.items() if count > 0
        )
        best_target = max(available_colors, key=step_distance)

        total_distance += get_distance(current_color, best_target)
        current_color = best_target
        counts[best_target] -= 1

    return total_distance


def main() -> None:
    program = sys.stdin.read().strip()
    print(solve_part_1(program))
    print(solve_part_2(program))


if __name__ == "__main__":
    main()
