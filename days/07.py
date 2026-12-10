from sympy import Symbol, linsolve
from sys import stdin


def parse_systems(lines):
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

    return system_x, system_y


def solve_system(system):
    symbols = list({symbol for expr in system for symbol in expr.free_symbols})
    [values] = linsolve(system, symbols)
    return dict(zip(symbols, values))


def main():
    lines = [line.strip() for line in stdin if line.strip()]
    systems = parse_systems(lines)
    solutions = [solve_system(system) for system in systems]

    for location in ["SHOVEL", "X"]:
        symbol = Symbol(location)
        x, y = [solution[symbol] for solution in solutions]
        print(f"{x},{y}")


if __name__ == "__main__":
    main()
