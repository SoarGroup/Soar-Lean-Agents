import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'english-tools'))
from common import world
cells = [(r, c) for r in range(1, 4) for c in range(1, 4)]
objs = [('square', f'square-{r}-{c}', dict(row=r, column=c, mark='empty')) for r, c in cells]
lines = [[(r, c) for c in range(1, 4)] for r in range(1, 4)] + [[(r, c) for r in range(1, 4)] for c in range(1, 4)] + \
        [[(i, i) for i in range(1, 4)], [(i, 4 - i) for i in range(1, 4)]]
names = ['row-a', 'row-b', 'row-c', 'column-a', 'column-b', 'column-c', 'diagonal-down', 'diagonal-up']
objs += [('line', n, {}) for n in names]
inl = [(f'square-{r}-{c}', n) for n, ln in zip(names, lines) for r, c in ln]
open('init-tictactoe.world', 'w').write(world(objs, {'in-line': inl}))
