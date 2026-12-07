# KenKen: WorldSpec description (statement numbers as in english-input.txt).
# Written from the family's human-description.md; only the cages of kenken-4-1 were read from the original initialize rules.
from worldspec_py import *
def p(x, q): return prop(x, q)
def n(i): return val(num(i))
def k(s): return val(sym(s))
N = p('n', 'number')
S1 = plus(p('g', 'sum'), N)                     # the cage's sum after the write
P1 = times(p('g', 'product'), N)                # the cage's product after the write
T = p('g', 'target')
FULL = [obj('g', 'cage'), has('g', 'filled', 'eq', p('g', 'size'))]
TASK = task(
  name='kenken', title='KenKen (families, from English)', folder='Families/kenken/english/kenken', lean_name='kenkenEnglish',
  statements=[
    (1, 'Fill an n x n grid with the numbers 1 to n so that no number repeats in any row or column.'),
    (2, 'The grid is divided into outlined groups of cells called cages; each cage shows a target number and an operation (+, -, x or /).'),
    (3, 'The numbers in a cage, combined with that operation in any order, must give the target.'),
    (4, 'A single-cell cage simply contains its target.'),
    (5, 'A number may repeat within a cage if the repeats are in different rows and columns.'),
    (6, 'This instance is the 4 x 4 puzzle kenken-4-1 with eight cages: 1- (r1c1, r1c2), 1- (r2c1, r2c2), 8x (r3c1, r4c1, r4c2), 2- (r3c2, r3c3), 2/ (r1c3, r1c4), 5+ (r2c3, r2c4), 1- (r4c3, r4c4) and 2 (r3c4).')],
  world_rels=['in-cage', 'empty', 'next'],
  flags=[('max-evaluation-depth', '16')],
  ops=[
    dict(name='write', params=[('l', 'cell'), ('n', 'number'), ('g', 'cage'), ('m', 'cell')], stmts=[1, 2],
         pre=[rel('empty', V('l')), has('l', 'turn', 'eq', n(1)), rel('in-cage', V('l'), V('g')), rel('next', V('l'), V('m'))], bind=[],
         effects=[e_update('l', 'value', N), e_del('empty', V('l')), e_update('l', 'turn', n(0)), e_update('m', 'turn', n(1)),
                  e_update('g', 'filled', plus(p('g', 'filled'), n(1))),
                  e_update('g', 'sum', S1), e_update('g', 'product', P1),
                  e_update('g', 'difference', minus(times(S1, S1), times(n(4), P1))),
                  e_update('g', 'ratio', minus(times(P1, times(plus(n(1), T), plus(n(1), T))), times(T, times(S1, S1))))],
         report=[text('Write '), p('n', 'number'), text(' in '), handle('l')]),
    dict(name='write-last', params=[('l', 'cell'), ('n', 'number'), ('g', 'cage')], stmts=[1, 2],
         pre=[rel('empty', V('l')), has('l', 'turn', 'eq', n(1)), has('l', 'row', 'eq', n(4)), has('l', 'column', 'eq', n(4)), rel('in-cage', V('l'), V('g'))], bind=[],
         effects=[e_update('l', 'value', N), e_del('empty', V('l')), e_update('l', 'turn', n(0)),
                  e_update('g', 'filled', plus(p('g', 'filled'), n(1))),
                  e_update('g', 'sum', S1), e_update('g', 'product', P1),
                  e_update('g', 'difference', minus(times(S1, S1), times(n(4), P1))),
                  e_update('g', 'ratio', minus(times(P1, times(plus(n(1), T), plus(n(1), T))), times(T, times(S1, S1))))],
         report=[text('Write '), p('n', 'number'), text(' in '), handle('l')])],
  failures=[
    dict(name='same-row', stmts=[1, 5], cond=ex(obj('a', 'cell'), obj('b', 'cell'), distinct('a', 'b'), has('a', 'value', 'gt', n(0)),
         has('a', 'row', 'eq', p('b', 'row')), has('a', 'value', 'eq', p('b', 'value')))),
    dict(name='same-column', stmts=[1, 5], cond=ex(obj('a', 'cell'), obj('b', 'cell'), distinct('a', 'b'), has('a', 'value', 'gt', n(0)),
         has('a', 'column', 'eq', p('b', 'column')), has('a', 'value', 'eq', p('b', 'value')))),
    dict(name='sum-too-large', stmts=[3, 4], cond=ex(obj('g', 'cage'), has('g', 'kind', 'eq', k('add')), has('g', 'sum', 'gt', T))),
    dict(name='wrong-sum', stmts=[3, 4], cond=ex(*FULL, has('g', 'kind', 'eq', k('add')), has('g', 'sum', 'ne', T))),
    dict(name='wrong-product', stmts=[3], cond=ex(*FULL, has('g', 'kind', 'eq', k('mul')), has('g', 'product', 'ne', T))),
    dict(name='wrong-difference', stmts=[3], cond=ex(*FULL, has('g', 'kind', 'eq', k('sub')), has('g', 'difference', 'ne', p('g', 'square')))),
    dict(name='wrong-quotient', stmts=[3], cond=ex(*FULL, has('g', 'kind', 'eq', k('div')), has('g', 'ratio', 'ne', n(0))))],
  goal=forall('x', 'cell', [has('x', 'value', 'gt', n(0))]), goalStmts=[1],
  assumptions=[
    dict(id='A-KK1', kind='intent', stmts=[1, 6], text='Each cell is an object with its row, column and value (0 while empty, with an empty relation); the numbers 1 to 4 are number objects; each cage is an object with its operation (kind add, mul, sub or div), size and target, and an in-cage relation from each of its cells. A single-cell cage is an add cage of size 1.'),
    dict(id='A-KK2', kind='intent', stmts=[2, 3], text='Arithmetic cannot be compiled in a condition, so each cage keeps running values that the write action updates: the number of filled cells, the sum and the product of its values, and for two-cell cages two checks that need no order: difference = (a + b)^2 - 4ab = (a - b)^2, compared with the square of the target (kept on the cage as square), and ratio = ab(1 + q)^2 - q(a + b)^2, which is 0 exactly when a = qb or b = qa for the target q.'),
    dict(id='A-KK3', kind='intent', stmts=[1, 5], text='A repeated number in a row or column is a losing state (failure), whatever the cages; within a cage the same rule applies, which is statement 5.'),
    dict(id='A-KK4', kind='intent', stmts=[3], text='A full cage whose sum, product, difference or quotient is not its target is a losing state; an add cage whose sum already exceeds its target loses at once (values are positive).'),
    dict(id='A-KK6', kind='intent', stmts=[1], text='Search order, not from the English: the cells are filled in reading order (row by row, left to right), each cell taking its turn once the one before it is written, so the look-ahead chooses only the number for the next cell (4 choices) instead of a cell and a number (up to 64). The writes commute, so any order reaches the same full grids; without an order no action was chosen within 20,000 decisions.'),
    dict(id='A-KK7', kind='intent', stmts=[1], text='Search depth, not from the English: a full grid takes 16 writes, beyond the library\'s default look-ahead depth limit of 12, so the task sets ^max-evaluation-depth 16; with 12 no action was chosen within 100,000 decisions.'),
    dict(id='A-KK5', kind='intent', stmts=[6], text='The instance: the cages of kenken-4-1, read from the original initialize rules (its allowed value tuples; the operations and targets were inferred from them).')])
