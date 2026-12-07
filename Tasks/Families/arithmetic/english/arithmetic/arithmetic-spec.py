# Multi-column arithmetic: WorldSpec description (statement numbers as in english-input.txt).
# Written from the family's human-description.md only; no Soar rules of the family were read.
from worldspec_py import *
def p(x, q): return prop(x, q)
def n(i): return val(num(i))
def k(s): return val(sym(s))
SUM = plus(plus(p('c', 'top'), p('c', 'bottom')), p('c', 'carry'))
READY = [has('c', 'ready', 'eq', n(1)), has('c', 'done', 'eq', n(0))]
TASK = task(
  name='arithmetic', title='Multi-column arithmetic (families, from English)', folder='Families/arithmetic/english/arithmetic', lean_name='arithmeticEnglish',
  statements=[
    (1, 'Solve multi-digit addition and subtraction problems column by column, as taught in school.'),
    (2, 'Write the numbers one above the other and work from the ones column leftwards.'),
    (3, "Carry 1 to the next column when a column's sum is 10 or more."),
    (4, 'Borrow from the next column when a digit to subtract is larger than the digit above it.'),
    (5, 'The goal is to give the correct answer to each problem.'),
    (6, 'This instance solves one addition and one subtraction problem: 456 + 789 and 503 - 278.')],
  world_rels=['left'],
  ops=[
    dict(name='add-column', params=[('c', 'column'), ('l', 'column')], stmts=[1, 2, 3],
         pre=[has('c', 'kind', 'eq', k('add'))] + READY + [rel('left', V('c'), V('l'))], bind=[],
         effects=[e_update('c', 'answer', rem(SUM, n(10))), e_update('c', 'done', n(1)),
                  e_update('l', 'carry', quot(SUM, n(10))), e_update('l', 'ready', n(1))],
         report=[text('Add column '), handle('c')]),
    dict(name='add-last-column', params=[('c', 'column')], stmts=[1, 3],
         pre=[has('c', 'kind', 'eq', k('add'))] + READY + [has('c', 'last', 'eq', n(1))], bind=[],
         effects=[e_update('c', 'answer', SUM), e_update('c', 'done', n(1))],
         report=[text('Add the last column '), handle('c')]),
    dict(name='subtract-column', params=[('c', 'column'), ('l', 'column')], stmts=[1, 2],
         pre=[has('c', 'kind', 'eq', k('sub'))] + READY + [rel('left', V('c'), V('l')), has('c', 'avail', 'ge', p('c', 'bottom'))], bind=[],
         effects=[e_update('c', 'answer', minus(p('c', 'avail'), p('c', 'bottom'))), e_update('c', 'done', n(1)),
                  e_update('l', 'ready', n(1))],
         report=[text('Subtract column '), handle('c')]),
    dict(name='subtract-column-borrow', params=[('c', 'column'), ('l', 'column')], stmts=[1, 2, 4],
         pre=[has('c', 'kind', 'eq', k('sub'))] + READY + [rel('left', V('c'), V('l')), has('c', 'avail', 'lt', p('c', 'bottom'))], bind=[],
         effects=[e_update('c', 'answer', minus(plus(p('c', 'avail'), n(10)), p('c', 'bottom'))), e_update('c', 'done', n(1)),
                  e_update('l', 'avail', minus(p('l', 'avail'), n(1))), e_update('l', 'ready', n(1))],
         report=[text('Subtract column '), handle('c'), text(', borrowing from the next column')]),
    dict(name='subtract-last-column', params=[('c', 'column')], stmts=[1],
         pre=[has('c', 'kind', 'eq', k('sub'))] + READY + [has('c', 'last', 'eq', n(1)), has('c', 'avail', 'ge', p('c', 'bottom'))], bind=[],
         effects=[e_update('c', 'answer', minus(p('c', 'avail'), p('c', 'bottom'))), e_update('c', 'done', n(1))],
         report=[text('Subtract the last column '), handle('c')])],
  goal=forall('x', 'column', [has('x', 'done', 'eq', n(1))]), goalStmts=[5],
  assumptions=[
    dict(id='A-AR1', kind='intent', stmts=[1, 2, 6], text='Each column of a problem is an object: its kind (add or sub), its place (1 = ones), the top and bottom digits, and a left relation to the next column. The ones column starts ready; a column becomes ready when the column to its right is done. The leftmost column is marked last.'),
    dict(id='A-AR2', kind='intent', stmts=[3], text='Addition: a column adds top, bottom and the carry it received; its answer digit is the sum mod 10 and the carry to the next column the sum div 10 (0 or 1). The last column writes its whole sum, so a final carry shows as a leading 1 (456 + 789 = 1245).'),
    dict(id='A-AR3', kind='intent', stmts=[4], text='Subtraction: borrowing lowers the next column\'s top digit, so each column keeps avail = its top digit less what was borrowed from it, in a property beside top, since arithmetic cannot be compiled in a condition. A column whose avail is below its bottom digit adds 10 and lowers the next column\'s avail by 1; borrowing from a 0 leaves -1 there, which borrows in turn (503 - 278 = 225). The top number is assumed not smaller than the bottom one.'),
    dict(id='A-AR4', kind='intent', stmts=[6], text='The problems: the family\'s addition and subtraction agents generate random problems; this instance fixes one 3-digit problem of each kind, chosen so that every addition column carries and the subtraction borrows across a 0. Not from the original rules.'),
    dict(id='A-AR5', kind='intent', stmts=[5], text='"the correct answer": every column has its answer digit (done = 1); the answers are in the columns\' answer properties.')])
