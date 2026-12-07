# Knight's tour: WorldSpec description (statement numbers as in english-input.txt).
# Written from the family's human-description.md only; no Soar rules of the family were read.
from worldspec_py import *
def n(i): return val(num(i))
def p(x, q): return prop(x, q)
def inc(x, q, by=1): return e_update(x, q, plus(p(x, q), n(by)))
def dec(x, q): return e_update(x, q, minus(p(x, q), n(1)))
LIVE = [has('n', 'finished', 'eq', n(0))]
BACK = lambda: [e_change('at', [V('n'), V('q')], 2, V('b')), e_update('q', 'visited', n(0)), e_del('prev', V('q'), V('b')),
                e_each([rel('untried', V('q'), V('u'))], e_del('untried', V('q'), V('u'))), dec('n', 'steps'), inc('n', 'moves')]
TASK = task(
  name='knights', title="Knight's tour, counting closed tours (families, from English)", folder='Families/knights/english/knights', lean_name='knightsEnglish',
  statements=[
    (1, 'A chess knight moves in an L: two squares in one direction and one square at right angles.'),
    (2, 'Starting from a given square, move the knight so that it lands on every square of the board exactly once.'),
    (3, 'This instance uses a 6 x 6 board, and the knight starts on b3 (column 2, row 3).'),
    (4, "The task is to find many solutions, not one: search all tours from the start square, backing up after each tour and at each dead end, and count the closed tours (a closed tour ends a knight's move away from the start)."),
    (5, 'Stop after 100 closed tours, after 30,000 moves (each knight move and each backup counts), or when the search is exhausted, and report the count.')],
  world_rels=['knight-move', 'at', 'untried'],
  derived=[
    dict(name='stuck', vars=['q'], stmts=[4],
         defn=[obj('q', 'square'), none(obj('u', 'square'), rel('untried', V('q'), V('u')), has('u', 'visited', 'eq', n(0)))]),
    dict(name='open-end', vars=['q'], stmts=[4],
         defn=[obj('q', 'square'), none(obj('z', 'square'), rel('knight-move', V('q'), V('z')), has('z', 'start', 'eq', n(1)))])],
  ops=[
    dict(name='move', params=[('n', 'knight'), ('q', 'square'), ('t', 'square')], stmts=[1, 2, 4],
         pre=[rel('at', V('n'), V('q')), rel('untried', V('q'), V('t')), has('t', 'visited', 'eq', n(0))] + LIVE, bind=[],
         effects=[e_change('at', [V('n'), V('q')], 2, V('t')), e_del('untried', V('q'), V('t')), e_add('prev', V('t'), V('q')),
                  e_update('t', 'visited', n(1)), inc('n', 'steps'), inc('n', 'moves'),
                  e_each([rel('knight-move', V('t'), V('u'))], e_add('untried', V('t'), V('u')))],
         report=[]),
    dict(name='back-up', params=[('n', 'knight'), ('q', 'square'), ('b', 'square')], stmts=[4, 5],
         pre=[rel('at', V('n'), V('q')), rel('prev', V('q'), V('b')), rel('stuck', V('q')), has('n', 'steps', 'lt', p('n', 'size'))] + LIVE, bind=[],
         effects=BACK(), report=[]),
    dict(name='back-up-after-tour', params=[('n', 'knight'), ('q', 'square'), ('b', 'square')], stmts=[4, 5],
         pre=[rel('at', V('n'), V('q')), rel('prev', V('q'), V('b')), has('n', 'recorded', 'eq', n(1))] + LIVE, bind=[],
         effects=BACK() + [e_update('n', 'recorded', n(0))], report=[]),
    dict(name='record-closed-tour', params=[('n', 'knight'), ('q', 'square'), ('z', 'square')], stmts=[2, 4],
         pre=[rel('at', V('n'), V('q')), has('n', 'steps', 'eq', p('n', 'size')), has('n', 'recorded', 'eq', n(0)),
              has('z', 'start', 'eq', n(1)), rel('knight-move', V('q'), V('z'))] + LIVE, bind=[],
         effects=[inc('n', 'tours'), inc('n', 'closed'), e_update('n', 'recorded', n(1))], report=[]),
    dict(name='record-open-tour', params=[('n', 'knight'), ('q', 'square')], stmts=[2, 4],
         pre=[rel('at', V('n'), V('q')), has('n', 'steps', 'eq', p('n', 'size')), has('n', 'recorded', 'eq', n(0)), rel('open-end', V('q'))] + LIVE, bind=[],
         effects=[inc('n', 'tours'), e_update('n', 'recorded', n(1))], report=[]),
    dict(name='finish-closed-tours', params=[('n', 'knight')], stmts=[5],
         pre=[has('n', 'closed', 'ge', n(100))] + LIVE, bind=[],
         effects=[e_update('n', 'finished', n(1))],
         report=[text('Stopped after 100 closed tours: '), p('n', 'tours'), text(' tours, '), p('n', 'closed'), text(' closed, '), p('n', 'moves'), text(' moves')]),
    dict(name='finish-moves', params=[('n', 'knight')], stmts=[5],
         pre=[has('n', 'moves', 'ge', n(30000))] + LIVE, bind=[],
         effects=[e_update('n', 'finished', n(1))],
         report=[text('Stopped after 30,000 moves: '), p('n', 'tours'), text(' tours, '), p('n', 'closed'), text(' closed')]),
    dict(name='finish-exhausted', params=[('n', 'knight'), ('q', 'square')], stmts=[5],
         pre=[rel('at', V('n'), V('q')), has('q', 'start', 'eq', n(1)), rel('stuck', V('q'))] + LIVE, bind=[],
         effects=[e_update('n', 'finished', n(1))],
         report=[text('Search exhausted: '), p('n', 'tours'), text(' tours, '), p('n', 'closed'), text(' closed, '), p('n', 'moves'), text(' moves')])],
  goal=ex(obj('n', 'knight'), has('n', 'finished', 'eq', n(1))), goalStmts=[5],
  indifferent=True,
  priority=[['finish-closed-tours', 'finish-moves', 'finish-exhausted'], ['record-closed-tour', 'record-open-tour'],
            ['back-up', 'back-up-after-tour'], ['move']],
  slot_order=False,
  assumptions=[
    dict(id='A-KN1', kind='intent', stmts=[1, 3], text='36 square objects (column, row, visited, start) and a static knight-move relation between squares an L apart; a knight object with its counters: squares on the path (steps), moves, tours, closed tours, whether the current tour is recorded, finished, and the board size (36).'),
    dict(id='A-KN2', kind='intent', stmts=[2, 4], text='Depth-first search on the board itself, with no look-ahead (WorldSpec indifferent): the path is an at relation for the knight and prev relations back to the start; untried relations record the moves not yet tried from each square on the path, added when the knight arrives on a square and removed by each move from it or when the knight backs up.'),
    dict(id='A-KN3', kind='intent', stmts=[4], text='A dead end (derived relation stuck): no untried move to an unvisited square. The knight backs up from it along prev, unmarking the square; after a full tour (steps = size) it records the tour and backs up. A closed tour ends a knight move from the start square (derived relation open-end for the others).'),
    dict(id='A-KN4', kind='intent', stmts=[5], text='Stopping: 100 closed tours, 30,000 moves (moves and backups), or a dead end at the start square (exhausted); finished is the goal, and the finishing action reports the counts.'),
    dict(id='A-KN5', kind='intent', stmts=[4], text='Order of actions (WorldSpec priority): finishing first, then recording a tour, then backing up, then moving; the moves from a square are tried in random order (no Warnsdorff ordering: the English gives none).')])
