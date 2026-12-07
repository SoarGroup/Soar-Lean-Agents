import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'english-tools'))
from common import world
N = 6; START = (2, 3)
cols = 'abcdefgh'
name = lambda c, r: f'square-{c}{r}'
sq = [(c, r) for r in range(1, N + 1) for c in range(1, N + 1)]
objs = [('square', name(c, r), dict(column=c, row=r, visited=1 if (c, r) == START else 0, start=1 if (c, r) == START else 0)) for c, r in sq]
objs.append(('knight', 'knight', dict(steps=1, moves=0, tours=0, closed=0, recorded=0, finished=0, size=N * N)))
jumps = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
km = [(name(c, r), name(c + dc, r + dr)) for c, r in sq for dc, dr in jumps if 1 <= c + dc <= N and 1 <= r + dr <= N]
untried = [(a, b) for a, b in km if a == name(*START)]
open('init-knights.world', 'w').write(world(objs, {'knight-move': km, 'at': [('knight', name(*START))], 'untried': untried}))
