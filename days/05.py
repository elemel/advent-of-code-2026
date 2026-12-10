from collections import deque
from sys import stdin


def parse_button(token):
    inner = token.strip('[]')

    if inner == 'oct':
        return ('oct', None, None)
    elif inner == 'bksp':
        return ('bksp', None, None)
    elif '->' in inner:
        a, b = inner.split('->')
        return ('rep', a, b)
    elif inner.startswith('*'):
        return ('mul', int(inner[1:]), None)
    elif inner.startswith('/'):
        return ('div', int(inner[1:]), None)
    else:
        return ('app', inner, None)


def apply_button(val, btn):
    op, a, b = btn

    if op == 'app':
        return int(a) if val == 0 else int(str(val) + a)
    elif op == 'mul':
        return val * a
    elif op == 'div':
        return val // a
    elif op == 'rep':
        return int(str(val).replace(a, b))
    elif op == 'oct':
        return int(oct(val)[2:])
    elif op == 'bksp':
        s = str(val)
        return 0 if len(s) <= 1 else int(s[:-1])

    return val


def solve(buttons, max_steps=None, max_val=None):
    visited = {0}
    queue = deque([(0, 0)])

    while queue:
        curr, steps = queue.popleft()

        if max_steps is not None and steps == max_steps:
            continue

        for btn in buttons:
            nxt = apply_button(curr, btn)

            if max_val is not None and nxt > max_val:
                continue

            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, steps + 1))

    return sum(visited)


def main():
    buttons = [parse_button(token) for token in stdin.read().split()]
    print(solve(buttons, max_steps=3))
    print(solve(buttons, max_val=9999))


if __name__ == '__main__':
    main()
