# Left or right: WorldSpec description (statement numbers as in english-input.txt).
# Written from the family's human-description.md only; no Soar rules of the family were read.
from worldspec_py import *
def n(i): return val(num(i))
A = obj('a', 'agent')
TASK = task(
  name='left-right', title='Left or right (families, from English)', folder='Families/left-right/english/left-right', lean_name='leftRightEnglish',
  statements=[
    (1, 'You may move either left or right, once.'),
    (2, 'Moving right earns a reward of +1 and moving left a reward of -1.'),
    (3, 'You are not told this in advance: over repeated tries, learn to choose the better direction.')],
  world_rels=[],
  ops=[
    dict(name='move', params=[('a', 'agent'), ('d', 'direction')], stmts=[1],
         pre=[has('a', 'moved', 'eq', n(0))], bind=[],
         effects=[e_update('a', 'location', prop('d', 'offset')), e_update('a', 'moved', n(1))],
         report=[text('Move '), handle('d')])],
  goal=ex(A, has('a', 'moved', 'eq', n(1))), goalStmts=[1],
  rewards=[
    dict(name='right', stmts=[2], value=1, cond=ex(A, has('a', 'location', 'eq', n(1)))),
    dict(name='left', stmts=[2], value=-1, cond=ex(A, has('a', 'location', 'eq', n(-1))))],
  rl=True,
  assumptions=[
    dict(id='A-LR1', kind='intent', stmts=[1], text='An agent object with a location (0 at the start) and whether it has moved; the directions are objects with an offset (left -1, right 1). One move sets the location to the offset; the task ends after it (goal: moved).'),
    dict(id='A-LR2', kind='intent', stmts=[2], text='The rewards are given while the agent is at the location a move leads to: +1 at 1 (right), -1 at -1 (left).'),
    dict(id='A-LR3', kind='intent', stmts=[3], text='"not told in advance ... learn": reinforcement learning (WorldSpec rl): the moves are indifferent, so no look-ahead compares them, and the choice is epsilon-greedy over the values RL learns for each direction from the rewards, over repeated episodes.')])
