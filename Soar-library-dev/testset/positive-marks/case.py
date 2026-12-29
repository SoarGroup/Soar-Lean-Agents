"""L8-035: a desired is marked ^unachieved by a positive test where the world has another value, and as before where it has none.
marks   one desired of each kind, with the world's value the same, different, missing, or two values: the mark must be right,
        and which rule makes it (the positive one, or *no-value); a held object has one rule, which tests for absence
goals   the agent learns on goal 1 (C on B) and gets goal 2 (B on C on A, one move) with its learned rules: it must make the move
        (needs Soar 9.6.6: up to 9.6.5 a learned rule is built from the rule that made the mark first, *no-value, which fires
        before the look-ahead state has its copies of the relations, so there this case is skipped)
Usage: python case.py LIBDIR     (needs the Soar bindings; exit code 1 when a case fails)"""
import sys, os, re, subprocess
try: import Python_sml_ClientInterface as S     # a Soar build (SOAR_HOME on PYTHONPATH)
except ImportError: import soar_sml as S          # the PyPI package
LIB = os.path.abspath(sys.argv[1]); bad = 0
k = S.Kernel.CreateKernelInNewThread(0); n = 0
def agent():
    global n; n += 1; a = k.CreateAgent(f't{n}')
    for c in (f'pushd "{LIB}"', 'source soar-library.soar', 'popd', 'watch 0'): a.ExecuteCommandLine(c)
    return a
def rules(a, text):
    for r in re.split(r'\n(?=sp \{)', text.strip()):
        x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
def check(name, ok, info=''):
    global bad; bad += not ok; print('pass' if ok else 'FAIL', name, info)
OBJ = '(<os> ^object <x> <y> <z>) (<x> ^object-handle x ^anchored true) (<y> ^object-handle y ^anchored true) (<z> ^object-handle z ^anchored true)'
KIND = dict(
    property=('object*property', '(<d> ^object <dx>) (<dx> ^object-handle x ^color red)', {'same': '(<x> ^color red)', 'different': '(<x> ^color blue)', 'missing': '', 'two': '(<x> ^color red blue)'}),
    relation=('relation', '(<d> ^on <dr>) (<dr> ^argument1.object-handle x ^argument2.object-handle y)',
              {'same': '(<w> ^on <r>) (<r> ^argument1 <x> ^argument2 <y>)', 'different': '(<w> ^on <r>) (<r> ^argument1 <x> ^argument2 <z>)', 'missing': '',
               'two': '(<w> ^on <r> <q>) (<r> ^argument1 <x> ^argument2 <y>) (<q> ^argument1 <x> ^argument2 <z>)', 'other object': '(<w> ^on <r>) (<r> ^argument1 <z> ^argument2 <y>)'}),
    holding=('holding-object', '(<d> ^holding-object.object-handle x)', {'same': '(<w> ^holding-object <x>)', 'different': '(<w> ^holding-object <z>)', 'missing': '', 'two': '(<w> ^holding-object <x> <z>)'}))
for kind, (rule, desired, worlds) in KIND.items():
    for w, wmes in worlds.items():
        a = agent()
        rules(a, f'''sp {{t*propose (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}}
sp {{t*apply (state <s> ^operator.name initialize-t ^world <w>) (<w> ^objects <os>) --> (<s> ^name t ^desireds <ds>) (<ds> ^desired-count 1 ^desired <d>) {desired} {OBJ} {wmes}}}
sp {{t*space (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t ^desired-property-achieved color ^desired-property-unachieved color ^desired-relation on ^desired-holding-object true)}}
sp {{t*seen (state <s> ^superstate nil ^name t ^desireds <ds>) (<ds> ^{{ << achieved unachieved >> <m> }} <d>) --> (<s> ^seen <m>)}}''')
        a.ExecuteCommandLine('run 3'); seen = re.findall(r'\^seen (\w+)', a.ExecuteCommandLine('print s1'))
        fc = lambda r: int((re.search(r'(\d+):', a.ExecuteCommandLine('production firing-counts agent-world*elaborate*state*unachieved-desired*' + r)) or [0, 0])[1])
        want = 'achieved' if w in ('same', 'two') else 'unachieved'
        by = 'positive' if fc(rule) else 'no-value' if fc(rule + '*no-value') else '-'
        check(f'marks {kind}, {w}', seen == [want] and by == ('-' if want == 'achieved' else 'positive' if w == 'different' or kind == 'holding' else 'no-value'), f'{seen} by {by}')
# goals: the generated blocks world, with the goal as three ^on desireds that the library marks (^desired-relation on)
D = os.path.join(LIB, '../../Tasks/Families/blocks-world/english/blocks-world/blocks-world-rules.soar')
t = open(D).read()
t = t.replace('^dont-copy-object-attribute goal-met ^desired-property-achieved goal-met ^desired-property-unachieved goal-met', '^desired-relation on')
t = re.sub(r'sp \{blocks-world\*elaborate\*goal\n.*?\n\}\n', '', t, flags=re.S)
init = re.search(r'sp \{blocks-world\*apply\*initialize-blocks-world\n.*?\n\}\n', t, re.S)[0]; t = t.replace(init, '')
def start(goal):
    g = '(<ds> ^desired-count 3 ^desired <d1> <d2> <d3>)\n' + ''.join(f'(<d{i}> ^on <r{i}>) (<r{i}> ^argument1.object-handle {b} ^argument2.object-handle {p})\n' for i, (b, p) in enumerate(goal, 1))
    return re.sub(r'\(<ds> .*?\n   \(<d1-o>.*?\n', lambda m: g, init, flags=re.S)
def run(a, cap=400):
    a.ExecuteCommandLine('srand 1')
    for _ in range(cap):
        a.RunSelf(1)
        for i in range(a.GetNumberCommands()):
            c = a.GetCommand(i)
            if c.GetParameterValue('status') is None: c.AddStatusComplete()
        a.Commit(); a.ClearOutputLinkChanges()
        if a.GetRunState() == S.sml_RUNSTATE_HALTED: return True
    return False
a = agent(); old = '9.6.5' in a.ExecuteCommandLine('version') or 'Soar 9.6.5' in a.ExecuteCommandLine('stats'); tmp = f'/tmp/case-{os.getpid()}.soar'; open(tmp, 'w').write(t); a.ExecuteCommandLine('source ' + tmp); os.unlink(tmp)
rules(a, start([('a', 'table'), ('b', 'table'), ('c', 'b')])); check('goals 1, C on B', run(a))
x = a.ExecuteCommandLine('print --chunks'); check('goals, rules learned', 'chunk*' in x, f"{x.count('chunk*')}")
a.ExecuteCommandLine('init-soar'); a.ExecuteCommandLine('excise blocks-world*apply*initialize-blocks-world'); a.ExecuteCommandLine('chunk never')
rules(a, start([('a', 'table'), ('b', 'c'), ('c', 'a')])); print('skip goals 2 (Soar 9.6.5)') if old else check('goals 2, B on C on A, with the learned rules', run(a))
print('failed:' if bad else 'all passed', bad or ''); sys.stdout.flush(); os._exit(bool(bad))
