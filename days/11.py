from sys import stdin


def parse_instruction(line):
    match line.split():
        case ["acc", "=", "acc", "+", offset, *cond]:
            scale, offset = 1, int(offset)
        case ["acc", "=", offset, "-", "acc", *cond]:
            scale, offset = -1, int(offset)
        case _:
            raise ValueError(f"Invalid instruction: {line}")

    match cond:
        case []:
            low, high = None, None
        case ["if", "acc", "<", bound]:
            low, high = None, int(bound)
        case ["if", "acc", ">", bound]:
            low, high = int(bound) + 1, None
        case _:
            raise ValueError(f"Invalid condition: {line}")

    return scale, offset, low, high


def intersect_low(low_a, low_b):
    if low_a is None:
        return low_b

    if low_b is None:
        return low_a

    return max(low_a, low_b)


def intersect_high(high_a, high_b):
    if high_a is None:
        return high_b

    if high_b is None:
        return high_a

    return min(high_a, high_b)


def intersect(interval_a, interval_b):
    # Half-open integer intervals [low, high); None means empty, (None, None) means (-inf, +inf).
    if interval_a is None or interval_b is None:
        return None

    low = intersect_low(interval_a[0], interval_b[0])
    high = intersect_high(interval_a[1], interval_b[1])

    if low is not None and high is not None and low >= high:
        return None

    return low, high


def complement(domain):
    match domain:
        case None:
            return None, None
        case (None, None):
            return None
        case (None, high):
            return high, None
        case (low, None):
            return None, low
        case _:
            raise ValueError(f"Cannot complement a bounded interval: {domain}")


def solve_part_1(instructions, initial_acc):
    acc = initial_acc

    for scale, offset, low, high in instructions:
        if intersect((acc, acc + 1), (low, high)) is not None:
            acc = scale * acc + offset

    return acc


def invert_op(interval, scale, offset):
    low, high = interval

    if scale == 1:
        return low - offset, high - offset
    else:
        return offset - high + 1, offset - low + 1


def step_back(interval, instruction):
    scale, offset, low, high = instruction
    true_domain = (low, high)
    pre_image = invert_op(interval, scale, offset)

    return [
        intersect(pre_image, true_domain),
        intersect(interval, complement(true_domain)),
    ]


def merge_intervals(intervals):
    intervals = [interval for interval in intervals if interval is not None]

    if not intervals:
        return []

    intervals.sort()
    merged = [intervals[0]]

    for low, high in intervals[1:]:
        prev_low, prev_high = merged[-1]

        if low <= prev_high:
            merged[-1] = prev_low, max(prev_high, high)
        else:
            merged.append((low, high))

    return merged


def solve_part_2(instructions, target_acc):
    valid_intervals = [(target_acc, target_acc + 1)]

    for instruction in reversed(instructions):
        next_intervals = [
            res
            for interval in valid_intervals
            for res in step_back(interval, instruction)
        ]

        valid_intervals = merge_intervals(next_intervals)

    return sum(high - low for low, high in valid_intervals)


def main():
    instructions = [
        parse_instruction(line)
        for line in stdin
        if line.strip()
    ]

    print(solve_part_1(instructions, 2026))
    print(solve_part_2(instructions, 2026))


if __name__ == "__main__":
    main()
