from sys import stdin
from collections import Counter
from math import prod

ids = [int(line) for line in stdin]
counter = Counter(ids)
items = [(n, i) for i, n in counter.items()]
items.sort()
counts = [n for i, n in items]
print(prod(counts[-3:]))
print(prod(counts[:3]))
