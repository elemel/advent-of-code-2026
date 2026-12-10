from collections import deque
from sys import stdin


def apply_button(val, btn):
    if btn == 'oct':
        return int(oct(val)[2:])
    elif btn == 'bksp':
        s = str(val)
        return 0 if len(s) <= 1 else int(s[:-1])
    elif '->' in btn:
        a, b = btn.split('->')
        return int(str(val).replace(a, b))
    elif btn.startswith('*'):
        return val * int(btn[1:])
    elif btn.startswith('/'):
        return val // int(btn[1:])
    else:
        return int(btn) if val == 0 else int(str(val) + btn)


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
    buttons = [token.strip('[]') for token in stdin.read().split()]

    print(solve(buttons, max_steps=3))
    print(solve(buttons, max_val=9999))


if __name__ == '__main__':
    main()
