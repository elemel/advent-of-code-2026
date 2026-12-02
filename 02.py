from sys import stdin
from collections import Counter

waypoints = "roygbv"
waypoints_2 = waypoints * 2

program = stdin.read().strip()


def distance(a, b):
    i = waypoints_2.find(a)
    j = waypoints_2.find(b, i + 1)
    return j - i
    

d = 0
a = "r"

for b in program:
    d += distance(a, b)
    a = b

print(d)

d = 0
a = "r"
ns = dict(Counter(program))

while ns:
    best_b = ""

    for b in waypoints:
        if b in ns and (not best_b or distance(a, b) > distance(a, best_b)):
            best_b = b

    d += distance(a, best_b)
    ns[best_b] -= 1

    if ns[best_b] == 0:
        del ns[best_b]

    a = best_b

print(d)
