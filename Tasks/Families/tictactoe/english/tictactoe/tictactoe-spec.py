# Tic-tac-toe: WorldSpec description (statement numbers as in english-input.txt).
# Written from the family's human-description.md only; no Soar rules of the family were read.
from worldspec_py import *
def k(s): return val(sym(s))
def three(m):
    """Three squares of one line, all marked m."""
    return ex(obj('l', 'line'), obj('a', 'square'), obj('b', 'square'), obj('c', 'square'),
              rel('in-line', V('a'), V('l')), rel('in-line', V('b'), V('l')), rel('in-line', V('c'), V('l')),
              distinct('a', 'b'), distinct('a', 'c'), distinct('b', 'c'),
              has('a', 'mark', 'eq', k(m)), has('b', 'mark', 'eq', k(m)), has('c', 'mark', 'eq', k(m)))
TASK = task(
  name='tictactoe', title='Tic-tac-toe (families, from English)', folder='Families/tictactoe/english/tictactoe', lean_name='tictactoeEnglish',
  statements=[
    (1, 'Two players take turns marking empty squares of a 3 x 3 grid, one with X and the other with O.'),
    (2, 'The first to get three of their marks in a row, column or diagonal wins.'),
    (3, 'If all nine squares fill with no line, the game is a draw.'),
    (4, 'The board starts empty.')],
  world_rels=['in-line'],
  ops=[
    dict(name='mark-x', params=[('q', 'square')], stmts=[1],
         pre=[has('q', 'mark', 'eq', k('empty'))], bind=[],
         effects=[e_update('q', 'mark', k('x'))],
         report=[text('X on '), handle('q')]),
    dict(name='mark-o', params=[('q', 'square')], stmts=[1], player='opponent',
         pre=[has('q', 'mark', 'eq', k('empty'))], bind=[],
         effects=[e_update('q', 'mark', k('o'))],
         report=[text('O on '), handle('q')])],
  goal=three('x'), goalStmts=[2],
  failures=[dict(name='opponent-three', stmts=[2], cond=three('o'))],
  slot_order=False,
  assumptions=[
    dict(id='A-TT1', kind='intent', stmts=[1, 4], text='Nine square objects with a row, a column and a mark (empty, x or o; all empty at the start), and eight line objects (three rows, three columns, two diagonals) with an in-line relation from each of their squares.'),
    dict(id='A-TT2', kind='intent', stmts=[1], text='The agent plays X and moves first; the opponent plays O. The opponent is the environment (WorldSpec player opponent): its mark-o moves arrive on the input-link and are applied to the world; the agent proposes its own move only on its turn, after the opponent\'s last move is applied. Look-ahead covers the agent\'s own moves only (as the Rosie tic-tac-toe, JL 16 Nov 2026).'),
    dict(id='A-TT3', kind='intent', stmts=[2], text='The goal is three X in one line; three O in one line is a losing state.'),
    dict(id='A-TT4', kind='intent', stmts=[3], text='A draw (the board full, no line) is neither: the environment ends the game when the side to move has no move.'),
    dict(id='A-TT5', kind='intent', stmts=[1], text='No generated slot order (World-Conventions L21-001): the squares are not filled in a fixed order in a game.')])
