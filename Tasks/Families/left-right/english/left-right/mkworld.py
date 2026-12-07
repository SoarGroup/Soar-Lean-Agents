import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'english-tools'))
from common import world
open('init-left-right.world', 'w').write(world([('agent', 'mover', dict(location=0, moved=0)),
    ('direction', 'left', dict(offset=-1)), ('direction', 'right', dict(offset=1))], {}))
