from sympy import Eq, Symbol, solve
from sys import stdin

lines = [l.strip() for l in stdin]

system_x = []
system_y = []

for line in lines:
    if " is at " in line:
        a, b = line.split(" is at ")
        bx, by = map(int, b.split(","))
        system_x.append(Eq(Symbol(a), bx))
        system_y.append(Eq(Symbol(a), by))
    elif " from " in line:
        a, b = line.split(" is ")
        c, d = b.split(" from ")
        cx, cy = map(int, c.split(","))
        system_x.append(Eq(Symbol(a), Symbol(d) + cx))
        system_y.append(Eq(Symbol(a), Symbol(d) + cy))
    elif " is between " in line:
        a, b = line.split(" is between ")
        c, d = b.split(" and ")
        system_x.append(Eq(Symbol(a) - Symbol(c), Symbol(d) - Symbol(a)))
        system_y.append(Eq(Symbol(a) - Symbol(c), Symbol(d) - Symbol(a)))
    else:
        raise ValueError(line)

solution_x = solve(system_x)
solution_y = solve(system_y)

for location in ["SHOVEL", "X"]:
    symbol = Symbol(location)
    x, y = solution_x[symbol], solution_y[symbol]
    print(f"{x},{y}")
