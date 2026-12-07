from sympy import Symbol, linsolve
from sys import stdin

lines = [l.strip() for l in stdin if l.strip()]
system_x = []
system_y = []

for line in lines:
    if " is at " in line:
        a, b = line.split(" is at ")
        bx, by = map(int, b.split(","))
        system_x.append(Symbol(a) - bx)
        system_y.append(Symbol(a) - by)
    elif " from " in line:
        a, b = line.split(" is ")
        c, d = b.split(" from ")
        cx, cy = map(int, c.split(","))
        system_x.append(Symbol(a) - (Symbol(d) + cx))
        system_y.append(Symbol(a) - (Symbol(d) + cy))
    elif " is between " in line:
        a, b = line.split(" is between ")
        c, d = b.split(" and ")
        expr = (Symbol(a) - Symbol(c)) - (Symbol(d) - Symbol(a))
        system_x.append(expr)
        system_y.append(expr)
    else:
        raise ValueError(line)


def solve(system):
    symbols = list({symbol for expr in system for symbol in expr.free_symbols})
    [values] = linsolve(system, symbols)
    return dict(zip(symbols, values))


solution_x = solve(system_x)
solution_y = solve(system_y)

for location in ["SHOVEL", "X"]:
    symbol = Symbol(location)
    print(f"{solution_x[symbol]},{solution_y[symbol]}")
