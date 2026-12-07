import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'english-tools'))
from common import world
objs=[]; left=[]
def problem(tag, kind, top, bottom):
    t=str(top); b=str(bottom).rjust(len(t),'0'); n=len(t)
    names=[f'{tag}-{["ones","tens","hundreds","thousands"][i]}' for i in range(n)]
    for i in range(n):
        d=n-1-i
        a=dict(kind=kind, place=i+1, top=float(t[d]), bottom=float(b[d]), ready=1.0 if i==0 else 0.0, done=0.0, answer=0.0, last=1.0 if i==n-1 else 0.0)
        if kind=='add': a['carry']=0.0
        else: a['avail']=float(t[d])
        objs.append(('column', names[i], a))
    for i in range(n-1): left.append((names[i], names[i+1]))
problem('sum', 'add', 456, 789)
problem('difference', 'sub', 503, 278)
open('init-arithmetic.world','w').write(world(objs, {'left': left}))
