"""L8-038, L14-076: look-ahead does not count achieved standing desireds as a success; the task's ^numeric-value decides.
Every round the agent picks 'keep' (the condition, value 1, holds; score 1) or 'risk' (it does not hold; score 5), and
another agent replies. The score of an outcome is known only after the reply. The condition holds at the start.
  score      standing, ^better higher: the score decides, so 'risk' every round, and no evaluation is a success
  no-better  standing, equal scores, no ^better: no success either, so both are picked at random
  goal       not standing: 'keep' is a success and the task ends as soon as it starts
  success    not standing, condition not holding at the start: look-ahead finds the success, 'keep' is picked, the task ends
  nested     as score, in a second round of look-ahead (score known after two rounds)
  subgoal    not standing: the tie is in the substate of an operator whose precondition is the condition; look-ahead there
             finds the success, 'keep' is picked, then the operator applies and the task ends
  unit       as score, with ^cost-metric unit
Usage: python look_ahead.py LIBDIR [CASE [never|only]]     (needs soar-sml; without CASE runs them all with learning off and on)"""
import sys, subprocess
CASES = ['score', 'no-better', 'goal', 'success', 'nested', 'subgoal', 'unit']
if len(sys.argv) < 3:
    bad = [f'{c}/{l}' for c in CASES for l in ('never', 'only') if subprocess.run([sys.executable, __file__, sys.argv[1], c, l]).returncode]
    print('failed: ' + ' '.join(bad) if bad else 'all passed'); sys.exit(bool(bad))
import soar_sml as S
lib, case = sys.argv[1:3]; learn = sys.argv[3] if len(sys.argv) > 3 else 'never'
standing = case not in ('goal', 'success', 'subgoal'); start = 0 if case in ('success', 'subgoal') else 1; rounds = 2 if case == 'nested' else 1
marks = ('^standing true ' if standing else '') + ('^better higher' if case in ('score', 'nested', 'unit') else '')
flags = '^cost-metric unit' if case == 'unit' else '^cost-metric none'
score = {'keep': 1, 'risk': 1 if case == 'no-better' else 5}
C = '(<c> ^object-handle ctr'
rules = ['sp {t*propose*init (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}',
f'''sp {{t*apply*init (state <s> ^operator.name initialize-t ^world.objects <objs>) --> (<s> ^name t ^environment none ^desireds <ds> ^flag-override <f>)
 (<f> {flags}) (<objs> ^object <c>) (<c> ^object-handle ctr ^anchored true ^value {start} ^turn me ^round 0 ^score 0 ^delivered no)
 (<ds> ^desired-count 1 ^desired <d> {marks}) (<d> ^object <o>) (<o> ^object-handle ctr {'^delivered yes' if case == 'subgoal' else '^value 1'})}}''',
'sp {t*ps (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t ^agent-world true)}',
f'sp {{t*ach (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) {C} ^value 1) --> (<ds> ^achieved <d>)}}',
f'sp {{t*unach (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) {C} ^value <> 1) --> (<ds> ^unachieved <d>)}}']
if case == 'subgoal':
    rules[-2:] = [f'sp {{t*ach*{v} (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) (<d> ^object.{v} <x>) {C} ^{v} <x>) --> (<ds> ^achieved <d>)}}' for v in ('value', 'delivered')] + \
     [f'sp {{t*unach*{v} (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) (<d> ^object.{v} <x>) {C} ^{v} <> <x>) --> (<ds> ^unachieved <d>)}}' for v in ('value', 'delivered')] + \
     [f'''sp {{t*opach (state <s> ^operator <o> + ^world.objects.object <c>) (<o> ^name deliver ^desireds <ds>) (<ds> ^desired <d>) {C} ^value 1) --> (<ds> ^achieved <d>)}}''',
      f'''sp {{t*opunach (state <s> ^operator <o> + ^world.objects.object <c>) (<o> ^name deliver ^desireds <ds>) (<ds> ^desired <d>) {C} ^value <> 1) --> (<ds> ^unachieved <d>)}}''',
      f'''sp {{t*propose*deliver (state <s> ^superstate nil ^name t ^world.objects.object <c>) {C} ^delivered no) --> (<s> ^operator <o> +)
 (<o> ^name deliver ^task-operator true ^action-handle deliver ^argument1 <c> ^argument-count 1 ^desireds <pre>) (<pre> ^desired-count 1 ^desired <d>) (<d> ^object <x>) (<x> ^object-handle ctr ^value 1)}}''',
      f'''sp {{t*apply*deliver (state <s> ^superstate nil ^operator <o> ^world.objects.object <c>) (<o> ^name deliver ^pre-conditions-satisfied true) {C} ^delivered no) --> (<c> ^delivered no - yes)}}''',
      'sp {t*substate (state <s> ^superstate.operator.name deliver) --> (<s> ^name t)}']
OP = '^task-operator true ^argument1 <c> ^argument-count 1 ^desireds <pre>) (<pre> ^desired-count 0'
TOP = '-^superstate nil' if case == 'subgoal' else ''
for n, v in (('keep', 1), ('risk', 2)):
    rules.append(f'sp {{t*propose*{n} (state <s> ^problem-space.name t {TOP} ^world <w>) (<w> ^anchored-world true ^objects.object <c>) {C} ^turn me) --> (<s> ^operator <o> +) (<o> ^name {n} ^action-handle {n} {OP})}}')
    rules.append(f'''sp {{t*apply*{n} (state <s> ^operator.name {n} ^internal-actions true ^world.objects.object <c>) {C} ^turn me ^value <v> ^score <x>)
 --> (<c> ^turn me - other ^value <v> - {v} ^score <x> - (+ <x> {score[n]}))}}''')
rules.append(f'sp {{t*propose*reply (state <s> ^problem-space.name t ^world <w>) (<w> ^anchored-world true ^objects.object <c>) {C} ^turn other) --> (<s> ^operator <o> +) (<o> ^name reply ^action-handle reply {OP})}}')
rules.append(f'sp {{t*apply*reply (state <s> ^operator.name reply ^internal-actions true ^world.objects.object <c>) {C} ^turn other ^round <r>) --> (<c> ^turn other - me ^round <r> - (+ <r> 1))}}')
rules.append(f'''sp {{t*score (state <s> ^name t -^superstate nil ^external-top-state.world.objects.object <t> ^world.objects.object <c>) (<t> ^object-handle ctr ^round <r>)
 {C} ^turn me ^score <x> ^round {{ > <r> <r2> }}) --> (<s> ^at-round (- <r2> <r>))}}''')
rules.append(f'sp {{t*value (state <s> ^at-round {rounds} ^desireds <d> ^world.objects.object <c>) {C} ^score <x>) --> (<s> ^numeric-value <x>)}}')
rules.append('sp {test*pick (state <s> ^real true ^operator.name { << keep risk >> <n> }) --> (write (crlf) |PICK | <n> (crlf))}')
rules.append('sp {test*success (state <s> ^evaluation <e>) (<e> ^symbolic-value success) --> (write (crlf) |EVAL-SUCCESS | (crlf))}')
k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('t'); out = []
a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda *x: out.append(x[3]), None)
for c in (f'pushd "{lib}"', 'source soar-library.soar', 'popd', 'chunk ' + learn): a.ExecuteCommandLine(c)
for r in rules:
    x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
a.ExecuteCommandLine('srand 1'); a.ExecuteCommandLine('watch 0'); out.clear()
halted = False; steps = 0; picks = []
while steps < (3000 if case == 'nested' else 600) and not halted and len(picks) < 12:
    a.RunSelf(1); steps += 1; picks = [w.split()[0] for w in ''.join(out).split('PICK ')[1:]]
    halted = a.GetRunState() == S.sml_RUNSTATE_HALTED or 'halted' in ''.join(out[-3:])
wins = ''.join(out).count('EVAL-SUCCESS')
ok = {'score': wins == 0 and set(picks) == {'risk'} and len(picks) == 12, 'nested': wins == 0 and set(picks) == {'risk'} and len(picks) == 12,
      'unit': wins == 0 and set(picks) == {'risk'} and len(picks) == 12, 'no-better': wins == 0 and len(set(picks)) == 2 and len(picks) == 12,
      'goal': halted and not picks, **dict.fromkeys(('success', 'subgoal'), halted and wins > 0 and picks == ['keep'])}[case]
chunks = a.ExecuteCommandLine('print --chunks').count('chunk')
print(('PASS ' if ok else 'FAIL ') + f'{case}/{learn}: picks {" ".join(p[0] for p in picks)}, {wins} successes in look-ahead, halted {halted}, {steps} decisions, {chunks} chunks')
k.Shutdown(); sys.exit(not ok)
