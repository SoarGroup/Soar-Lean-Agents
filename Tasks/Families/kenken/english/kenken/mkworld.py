import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'english-tools'))
from common import world
cages=[('one',[(1,1),(1,2)],'sub',1),('two',[(2,1),(2,2)],'sub',1),('three',[(3,1),(4,1),(4,2)],'mul',8),('four',[(3,2),(3,3)],'sub',2),
       ('five',[(1,3),(1,4)],'div',2),('six',[(2,3),(2,4)],'add',5),('seven',[(4,3),(4,4)],'sub',1),('eight',[(3,4)],'add',2)]
objs=[]; inc=[]; empty=[]
for r in range(1,5):
    for c in range(1,5):
        objs.append(('cell',f'cell-{r}-{c}',dict(row=r,column=c,value=0,turn=1 if (r,c)==(1,1) else 0))); empty.append((f'cell-{r}-{c}',))
for i,w in enumerate(['one','two','three','four'],1): objs.append(('number',w,dict(number=i)))
for n,cells,k,t in cages:
    objs.append(('cage',f'cage-{n}',dict(kind=k,size=len(cells),target=t,square=t*t,filled=0,sum=0,product=1,difference=0,ratio=0)))
    for r,c in cells: inc.append((f'cell-{r}-{c}',f'cage-{n}'))
order=[f'cell-{r}-{c}' for r in range(1,5) for c in range(1,5)]
nxt=list(zip(order,order[1:]))
open('init-kenken.world','w').write(world(objs,{'in-cage':inc,'empty':empty,'next':nxt}))
