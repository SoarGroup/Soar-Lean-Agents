"""Library v2.69: how a run ends (L8-031), commands that fail or never finish (L10-016, L10-023), reward for failure
(L11-006) and go-to with a locked object (L18-007). A counter goes from 0 to 2; the operators step (preferred) and hop each
add 1 through a command that this script completes.
  single       default run mode: the run halts when the goal is reached
  end          run-mode environment-end: the goal is reached, the agent waits without acting; it halts at the signal, as a success
  end-early    the signal comes before the goal: the run halts, as a failure, without a reward
  end-standing the desireds are standing: the agent waits; the signal ends the run, as a success
  end-stuck    no operator at all: the agent is not declared stuck; the signal ends the run
  end-fail     the task fails (^failure): the agent waits without acting; the signal ends the run
  limit        output-wait-limit 5, step is never answered: after 5 decisions of waiting it is an output error, hop is used instead
  limit-slow   output-wait-limit 5, every command is answered after 3 decisions: no error
  no-limit     step is never answered and the flag is not set: the agent waits
  error        step is refused in an active interaction segment: the event is recorded, no interrupt, hop is used instead
  interrupt    the same with output-error interrupt: the event is recorded and the run is interrupted
  reward       rl true: reaching the goal gives reward 1.0
  reward-fail  rl true: a failed task gives reward -1.0
  locked       a pending event locks an object: step on it is rejected, go-to is not
Usage: python case.py LIBDIR [CASE [never|only]]     (needs soar-sml; without CASE runs them all with learning off and on)"""
import sys, subprocess, re
CASES = 'single end end-early end-standing end-stuck end-fail limit limit-slow no-limit error interrupt reward reward-fail locked'.split()
if len(sys.argv) < 3:
    bad = [f'{c}/{l}' for c in CASES for l in ('never', 'only') if subprocess.run([sys.executable, __file__, sys.argv[1], c, l]).returncode]
    print('failed: ' + ' '.join(bad) if bad else 'all passed'); sys.exit(bool(bad))
import soar_sml as S
lib, case = sys.argv[1:3]; learn = sys.argv[3] if len(sys.argv) > 3 else 'never'
flags = {'limit': '^output-wait-limit 5', 'limit-slow': '^output-wait-limit 5', 'interrupt': '^output-error interrupt'}.get(case, '')
if case.startswith('end'): flags = '^run-mode environment-end'
if case.startswith('reward'): flags = '^rl true'
C = '(<c> ^object-handle ctr'
rules = ['sp {t*propose*init (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}',
f'''sp {{t*apply*init (state <s> ^operator.name initialize-t ^world.objects <objs>) --> (<s> ^name t ^desireds <ds> ^flag-override <f>)
 (<f> ^agent-mode run {flags}) (<objs> ^object <c> <e>) (<c> ^object-handle ctr ^anchored true ^value 0) (<e> ^object-handle box ^anchored true)
 (<ds> ^desired-count 1 ^desired <d> {"^standing true" if case == "end-standing" else ""}) (<d> ^object <o>) (<o> ^object-handle ctr ^value 2)}}''',
'sp {t*ps (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t)}',
f'sp {{t*ach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) {C} ^value 2) --> (<ds> ^achieved <d>)}}',
f'sp {{t*unach (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) (<ds> ^desired <d>) {C} ^value <> 2) --> (<ds> ^unachieved <d>)}}',
f'''sp {{t*effect :o-support (state <s> ^superstate nil ^io.output-link.perform-action <pa> ^world.objects.object <c>) (<pa> ^status complete -^done true)
 {C} ^value <v>) --> (<c> ^value <v> - (+ <v> 1)) (<pa> ^done true)}}''',
'sp {t*signal (state <s> ^superstate nil ^io.input-link.game-over true) --> (<s> ^environment-ended true)}',
'sp {t*show (state <s> ^superstate nil ^reward-link.reward.value <v>) --> (write (crlf) |REWARD | <v> (crlf))}',
'sp {t*event (state <s> ^superstate nil ^events.failed-action.action-handle <v>) --> (write (crlf) |EVENT | <v> (crlf))}',
'sp {t*pref (state <s> ^superstate nil ^operator <a> + ^operator <b> +) (<a> ^name step) (<b> ^name hop) --> (<s> ^operator <a> > <b>)}']
acts = {'end-stuck': [], 'locked': ['step', 'go-to']}.get(case, ['step', 'hop'])
for n in acts:   # proposed whatever the counter is, so that only the library can keep the agent from acting after its goal
    rules.append(f'''sp {{t*propose*{n} (state <s> ^problem-space.name t ^superstate nil ^world.objects <objs>) (<objs> ^object <c> ^object <e>) {C} ^value {'{ <v> < 2 }' if case == 'end-standing' else '<v>'})
 (<e> ^object-handle box) --> (<s> ^operator <op> +) (<op> ^name {n} ^at <v> ^task-operator true ^action-handle {n} ^argument-count 1 ^argument1 <e> ^pre-conditions-satisfied true)}}''')
if case in ('error', 'interrupt'): rules.append('sp {t*segment (state <s> ^superstate nil) --> (<s> ^interaction-stack.top-segment <x>) (<x> ^type t)}')
if case in ('error', 'interrupt'): rules.append('sp {t*events (state <s> ^superstate nil) --> (<s> ^events <x>) (<x> ^type t)}')
if case in ('end-fail', 'reward-fail'): rules.append(f'sp {{t*fail (state <s> ^superstate nil ^desireds <ds> ^world.objects.object <c>) {C} ^value 1) --> (<s> ^failure <ds>)}}')
if case == 'locked': rules.append('''sp {t*lock :o-support (state <s> ^superstate nil ^name t ^world <w>) (<w> ^objects.object <e>) (<e> ^object-handle box)
 --> (<w> ^time 1 ^future-event <f>) (<f> ^type t ^argument1 <e> ^completion-time 1000000000)}''')
k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('t'); out = []
a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda *x: out.append(x[3]), None)
for c in (f'pushd "{lib}"', 'source soar-library.soar', 'popd', 'chunk ' + learn): a.ExecuteCommandLine(c)
for r in rules:
    x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
a.ExecuteCommandLine('watch 0'); a.ExecuteCommandLine('srand 1'); out.clear()
signal = {'end-early': 6}.get(case, 60 if case.startswith('end') else 0)
log = []; seen = {}; halted = interrupted = 0
for step in range(1, 121):
    if step == signal: a.GetInputLink().CreateStringWME('game-over', 'true'); a.Commit()
    r = a.RunSelf(1)
    for i in range(a.GetNumberCommands()):
        c = a.GetCommand(i)
        if c.GetCommandName() != 'perform-action': continue
        t = c.GetTimeTag()
        if t not in seen: seen[t] = step; log.append(c.GetParameterValue('name'))
    ol = a.GetOutputLink()
    for i in range(ol.GetNumberChildren() if ol else 0):
        c = ol.GetChild(i).ConvertToIdentifier()
        if not c or c.GetCommandName() != 'perform-action' or c.GetParameterValue('status') is not None: continue
        n = c.GetParameterValue('name'); late = step - seen.get(c.GetTimeTag(), step)
        if n == 'step' and case in ('limit', 'no-limit'): continue
        if case == 'limit-slow' and late < 3: continue
        if n == 'step' and case in ('error', 'interrupt'): c.AddStatusError()
        else: c.AddStatusComplete()
    a.Commit(); a.ClearOutputLinkChanges()
    text = ''.join(out)
    if 'halted' in str(r) + text: halted = step; break
    if 'nterrupt' in str(r) + text: interrupted = step; break
text = ''.join(out); L = ' '.join(log); W = re.findall(r'REWARD (\S+)', text); EV = 'EVENT step' in text
end = 'halted' if halted else 'interrupted' if interrupted else 'running'
two = L == 'step step'
ok = {'single': halted and two and 'achieved - success' in text,
      'end': halted >= 60 and two and 'achieved - success' in text,
      'end-early': 6 <= halted < 20 and 'before its desireds were achieved' in text and not W,
      'end-standing': halted >= 60 and 'desireds held' in text,
      'end-stuck': halted >= 60 and 'Stuck' not in text and 'before its desireds were achieved' in text,
      'end-fail': halted >= 60 and L == 'step' and 't failed' in text,
      'limit': halted and L.startswith('step hop') and 'no response' in text and 'achieved - success' in text,
      'limit-slow': halted and two and 'no response' not in text,
      'no-limit': end == 'running' and L == 'step',
      'error': halted and EV and L.startswith('step hop'),
      'interrupt': interrupted and EV and L == 'step',
      'reward': halted and [float(w) for w in W] == [1.0], 'reward-fail': halted and [float(w) for w in W] == [-1.0],
      'locked': log and set(log) == {'go-to'}}[case]
print(('PASS ' if ok else 'FAIL ') + f'{case}/{learn}: {end} at decision {halted or interrupted or step}; commands {" ".join(log[:8]) or "none"}; rewards {" ".join(W) or "none"}')
if '-v' in sys.argv: print(text[-3000:])
k.Shutdown(); sys.exit(not ok)
