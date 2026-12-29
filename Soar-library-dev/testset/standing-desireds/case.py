"""L8-038: desireds marked ^standing true are conditions to keep; achieving them all does not end the task.
A counter has to reach 4 (each command adds 1). When it has, and the task has not ended, the environment sets it back to
0 (twice, as a lost condition), and the agent has to restore it.
  goal         no mark: the library gives ^standing false, and the task ends the first time
  false        the task itself gives ^standing false: the same
  standing     never ends; restores the condition after each loss
  phase        an ordinary phase (reach 2), then a standing phase (reach 4): the first ends in the second, which is kept
  goal-phase   an ordinary phase, then an ordinary phase: ends (control for phase)
  termination  standing, with termination desireds (two losses): ends through them
  repeat       standing, with ^repeat-count 0 after two losses: ends through it
  failure      standing, with ^failure after two losses: ends as failed
Usage: python case.py LIBDIR [CASE]     (needs soar-sml; without CASE runs them all; exit code 1 if one fails)"""
import sys, subprocess
#            commands, ending
EXPECT = {'goal': (4, 'success'), 'false': (4, 'success'), 'standing': (12, None), 'phase': (12, None), 'goal-phase': (4, 'success'),
          'termination': (12, 'termination'), 'repeat': (12, 'repeat'), 'failure': (12, 'failed')}
if len(sys.argv) < 3:
    bad = [c for c in EXPECT if subprocess.run([sys.executable, __file__, sys.argv[1], c]).returncode]
    print('failed: ' + ' '.join(bad) if bad else 'all passed'); sys.exit(bool(bad))
import soar_sml as S
lib, case = sys.argv[1:3]
def ds(v, goal, extra=''): return f'(<{v}> ^desired-count 1 ^desired <{v}d> {extra}) (<{v}d> ^object <{v}o>) (<{v}o> ^object-handle ctr ^value {goal})'
mark = {'goal': '', 'false': '^standing false', 'goal-phase': ''}.get(case, '^standing true')
goal = (ds('ds', 2, '^next-desireds <n>') + ds('n', 4, mark)) if 'phase' in case else ds('ds', 4, mark)
if case == 'termination': goal += '(<s> ^termination-desireds <t>) (<t> ^desired-count 1 ^desired <td>) (<td> ^losses 2)'
LOST = '^io.input-link.losses 2 ^world.objects.object.value 4'
rules = ['sp {t*propose*init (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}',
f'sp {{t*apply*init (state <s> ^operator.name initialize-t ^world.objects <objs>) --> (<s> ^name t ^desireds <ds>) (<objs> ^object <c>) (<c> ^object-handle ctr ^anchored true ^value 0) {goal}}}',
'sp {t*ps (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t)}',
'''sp {t*ach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) (<d> ^object.value <v>)
 (<c> ^object-handle ctr ^value <v>) --> (<ds> ^achieved <d>)}''',
'''sp {t*unach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) (<d> ^object.value <v>)
 (<c> ^object-handle ctr ^value { <> <v> }) --> (<ds> ^unachieved <d>)}''',
f'sp {{t*term*ach (state <s> ^superstate nil ^termination-desireds <t> {LOST}) (<t> ^desired <d>) --> (<t> ^achieved <d>)}}',
f'sp {{t*term*unach (state <s> ^superstate nil ^termination-desireds <t> -^io.input-link.losses 2) (<t> ^desired <d>) --> (<t> ^unachieved <d>)}}',
'''sp {t*propose*ship (state <s> ^problem-space.name t ^superstate nil ^world.objects.object <c> ^desireds <ds>)
 (<ds> ^unachieved) (<c> ^object-handle ctr ^value <v>)
 --> (<s> ^operator <op> +) (<op> ^name ship ^at <v> ^task-operator true ^action-handle ship ^argument1 <c> ^argument-count 1 ^pre-conditions-satisfied true)}''',
'''sp {t*effect :o-support (state <s> ^superstate nil ^io.output-link.perform-action <pa> ^world.objects.object <c>)
 (<pa> ^name ship ^status complete -^done true) (<c> ^object-handle ctr ^value <v>) --> (<c> ^value <v> - (+ <v> 1)) (<pa> ^done true)}''',
'''sp {t*loss :o-support (state <s> ^superstate nil ^io.input-link.losses { <n> > 0 } ^world.objects.object <c>)
 -(<s> ^lost <n>) (<c> ^object-handle ctr ^value <v>) --> (<c> ^value <v> - 0) (<s> ^lost <n>)}''']
if case == 'repeat': rules.append(f'sp {{t*repeat (state <s> ^superstate nil {LOST}) --> (<s> ^repeat-count 0)}}')
if case == 'failure': rules.append(f'sp {{t*fail (state <s> ^superstate nil ^desireds <ds> {LOST}) --> (<s> ^failure <ds>)}}')
k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('t'); out = []
a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda *x: out.append(x[3]), None)
for c in (f'pushd "{lib}"', 'source soar-library.soar', 'popd'): a.ExecuteCommandLine(c)
for r in rules:
    x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
a.ExecuteCommandLine('watch 0'); il = a.GetInputLink(); losses = il.CreateIntWME('losses', 0); a.Commit(); out.clear()
n = quiet = lost = steps = 0; halted = False
while steps < 400 and not halted:
    a.RunSelf(1); steps += 1; quiet += 1
    halted = 'halted' in a.ExecuteCommandLine('run 0') or a.GetRunState() == S.sml_RUNSTATE_HALTED
    for i in range(a.GetNumberCommands()):
        c = a.GetCommand(i)
        if c.GetCommandName() == 'perform-action' and c.GetParameterValue('status') is None: c.AddStatusComplete(); n += 1; quiet = 0
    if quiet > 20 and lost < 2: lost += 1; a.Update(losses, lost); quiet = 0
    a.Commit(); a.ClearOutputLinkChanges()
text = ''.join(out)
end = next((e for e, m in (('termination', 'achieved termination desireds'), ('repeat', 'completed its repeat count'), ('failed', '| failed'), ('failed', ' failed'), ('success', 'achieved - success')) if m in text), None)
val = a.ExecuteCommandLine('print --depth 3 s1'); marks = sorted(set(w for w in ('true', 'false') if '^standing ' + w in val))
ok = (n, end) == EXPECT[case] and halted == (end is not None) and len(marks) < 2
print(('PASS ' if ok else 'FAIL ') + f'{case}: {n} commands, {lost} losses, ending {end}, halted {halted}, {steps} decisions, ^standing {marks}')
k.Shutdown(); sys.exit(not ok)
