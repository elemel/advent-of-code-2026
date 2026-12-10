import sys


def is_valid_length(barcode, length):
    pattern = ["?"] * length

    for i, char in enumerate(barcode):
        if char == "?":
            continue

        slot = i % length

        if pattern[slot] == "?":
            pattern[slot] = char
        elif pattern[slot] != char:
            return False

    return True


def min_instructions(barcode):
    for length in range(1, len(barcode)):
        if is_valid_length(barcode, length):
            return length

    return len(barcode)


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]

    if not lines:
        return

    print(sum(min_instructions(line) for line in lines))
    print(min_instructions("".join(lines)))


if __name__ == "__main__":
    main()
