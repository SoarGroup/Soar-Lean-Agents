"""L10-019: a failed-operator record tells operators apart by any of their seven arguments.
Two operators differ in one argument slot; the environment refuses the preferred one. Expected: the other one is still
selected, so the task is solved with commands BGBGBGG (B refused, G done; after three failures the record is permanent).
Usage: python case.py LIBDIR SLOT obj|val [NARGS] [-v]     (needs soar-sml; slots 4 to 7 fail before library v2.56)"""
import sys,soar_sml as S
lib,slot,kind=sys.argv[1],int(sys.argv[2]),sys.argv[3]; n=int(sys.argv[4]) if len(sys.argv)>4 else 7
def args(which):
    o=[]
    for i in range(1,n+1):
        if i==slot: o.append(f'^argument{i} '+(f'<{which}>' if kind=='obj' else f'{which}-value'))
        else: o.append(f'^argument{i} <x{i}>' if i%2 else f'^argument{i} v{i}')
    return ' '.join(o)
objs=['bad','good']+[f'x{i}' for i in range(1,8)]
mk=''.join(f'(<objs> ^object <{o}>) (<{o}> ^object-handle {o}-h ^anchored true)\n' for o in objs)
need=[f'x{i}' for i in range(1,n+1) if i%2 and i!=slot]+(['OBJ'] if kind=='obj' else [])
def prop(w):
    c=''.join(f'(<objs> ^object <{w if o=="OBJ" else o}>) (<{w if o=="OBJ" else o}> ^object-handle {w if o=="OBJ" else o}-h)\n' for o in need)
    return f'''sp {{t*propose*ship*{w}
   (state <s> ^problem-space.name t ^superstate nil ^world <w> ^desireds.unachieved-desireds true)
   (<w> ^objects <objs>)
   (<objs> ^object <cc>) (<cc> ^object-handle ctr ^value <cv>)
   {c}-->
   (<s> ^operator <op> +)
   (<op> ^name ship ^at <cv> ^kind {w} ^task-operator true ^action-handle ship ^argument-count {n} ^pre-conditions-satisfied true {args(w)})}}'''
rules=['''sp {t*propose*init (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}''',
f'''sp {{t*apply*init (state <s> ^operator.name initialize-t ^world <w>) (<w> ^objects <objs>)
--> (<s> ^name t ^desireds <ds>) {mk} (<objs> ^object <c>) (<c> ^object-handle ctr ^anchored true ^value 0)
 (<ds> ^desired-count 1 ^desired <d>) (<d> ^object <do>) (<do> ^object-handle ctr ^value 4)}}''',
'sp {t*ps (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t)}',
'''sp {t*ach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) (<c> ^object-handle ctr ^value 4) --> (<ds> ^achieved <d>)}''',
'''sp {t*unach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) (<c> ^object-handle ctr ^value < 4) --> (<ds> ^unachieved <d>)}''',
prop('bad'),prop('good'),
'''sp {t*pref (state <s> ^superstate nil ^operator <a> + ^operator <b> +) (<a> ^kind bad) (<b> ^kind good) --> (<s> ^operator <a> > <b>)}''',
'''sp {t*effect :o-support (state <s> ^superstate nil ^io.output-link.perform-action <pa> ^world.objects.object <c>) (<pa> ^name ship ^status complete -^done true) (<c> ^object-handle ctr ^value <v>) --> (<c> ^value <v> - (+ <v> 1)) (<pa> ^done true)}''']
k=S.Kernel.CreateKernelInNewThread(0); a=k.CreateAgent('t'); out=[]
a.RegisterForPrintEvent(S.smlEVENT_PRINT,lambda *x: out.append(x[3]),None)
for c in(f'pushd "{lib}"','source soar-library.soar','popd'): a.ExecuteCommandLine(c)
for r in rules:
    x=a.ExecuteCommandLine(r); assert 'rror' not in x,(x,r)
a.ExecuteCommandLine('watch 0')
log=[]; ds=0; val='no-goal'
for step in range(300):
    a.RunSelf(1); ds+=1
    for i in range(a.GetNumberCommands()):
        c=a.GetCommand(i)
        if c.GetCommandName()=='perform-action' and c.GetParameterValue('status') is None:
            v=[c.GetParameterValue(f'argument{j}') for j in range(1,n+1)]
            b=any(str(z).startswith('bad') for z in v); log.append('B' if b else 'G')
            c.AddStatusError() if b else c.AddStatusComplete()
    a.Commit(); a.ClearOutputLinkChanges()
    if 'success' in a.ExecuteCommandLine('print (s1 ^success *)'): val='solved'; break
f=a.ExecuteCommandLine('print (* ^failure-count *)')
import re
i=re.search(r'\((F\d+)',f); rec=a.ExecuteCommandLine('print '+i[1]) if i else 'none'
print(f'slot {slot} {kind} n={n}: {val} decisions={ds} commands={"".join(log)}'); 
if '-v' in sys.argv: print(rec)
k.Shutdown()
