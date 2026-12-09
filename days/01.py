from sys import stdin


def main():
    ids = [int(line) for line in stdin]
    a, b, c, *_, x, y, z = sorted(set(ids), key=ids.count)
    print(x * y * z)
    print(a * b * c)


if __name__ == "__main__":
    main()
