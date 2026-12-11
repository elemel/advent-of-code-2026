from sys import stdin


def parse_instruction(line):
    match line.split():
        case ["acc", "=", "acc", "+", offset, *cond]:
            transform = 1, int(offset)
        case ["acc", "=", offset, "-", "acc", *cond]:
            transform = -1, int(offset)
        case _:
            raise ValueError(f"Invalid instruction: {line}")

    match cond:
        case []:
            domain = None, None
        case ["if", "acc", "<", bound]:
            domain = None, int(bound)
        case ["if", "acc", ">", bound]:
            domain = int(bound) + 1, None
        case _:
            raise ValueError(f"Invalid condition: {line}")

    return transform, domain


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
    # Half-open integer intervals [low, high).
    # None means empty, and (None, None) means (-inf, +inf).
    if interval_a is None or interval_b is None:
        return None

    low_a, high_a = interval_a
    low_b, high_b = interval_b

    low = intersect_low(low_a, low_b)
    high = intersect_high(high_a, high_b)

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


def transform_interval(interval, transform):
    low, high = interval
    scale, offset = transform

    if scale == 1:
        return low + offset, high + offset
    else:
        return offset - high + 1, offset - low + 1


def inverse_transform_interval(interval, transform):
    low, high = interval
    scale, offset = transform

    if scale == 1:
        return low - offset, high - offset
    else:
        return offset - high + 1, offset - low + 1


def solve_part_1(instructions, initial_acc):
    acc_interval = initial_acc, initial_acc + 1

    for transform, domain in instructions:
        if intersect(acc_interval, domain) is not None:
            acc_interval = transform_interval(acc_interval, transform)

    return acc_interval[0]


def step_back(interval, instruction):
    transform, domain = instruction
    pre_image = inverse_transform_interval(interval, transform)

    return [
        intersect(pre_image, domain),
        intersect(interval, complement(domain)),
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
