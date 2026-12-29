"""L3-073, L4-004: what the agent learns from a success found after a random choice in look-ahead. It always uses the success.
A counter goes from 0 to a goal; 'a' and 'b' both add 1, so every step is a tie. The agent looks ahead at the start, with the
depth counted in ties and at most 2; a rule learned from its first success tests the counter's start value, 0.
  random    the goal is 3 steps away: look-ahead goes on at random past the limit and finds a success. Not learned
  value     the same, with standing desireds and the task's ^numeric-value (L14-076). Not learned
  partial   the same, with the task's mark ^partial-success. Not learned
  search    the goal is 1 step away: look-ahead finds the success without a random choice. Learned
  equal     the goal is 2 steps away: at the second step look-ahead finds a success for both operators, so the library makes them
            indifferent and one is picked at random. Learned (v2.73)
  task      the same, but a task rule makes them indifferent at the second step. Learned (v2.73)
  numeric   the same, but the task rule gives them numeric-indifferent preferences and marks them ^numeric-indifferent-operator.
            Not learned
  better    the same, but a task rule prefers a at the second step. Learned
  lasts     the goal is out of reach. At the second step a and b are proposed only while the agent's state has ^ok-a and ^ok-b, a task
            rule makes them numeric-indifferent, and another gives ^partial-success as soon as one is picked, whichever it is. The preference
            that look-ahead returns must last when the other operator is no longer proposed, so no justification may test both ^ok-a
            and ^ok-b (v2.73). Not learned
Usage: python case.py LIBDIR [CASE [never|only]]     (needs soar-sml; without CASE runs them all with learning off and on)"""
import sys, subprocess, re
CASES = ['random', 'value', 'partial', 'search', 'equal', 'task', 'numeric', 'better', 'lasts']
if len(sys.argv) < 3:
    bad = [f'{c}/{l}' for c in CASES for l in ('never', 'only') if subprocess.run([sys.executable, __file__, sys.argv[1], c, l]).returncode]
    print('failed: ' + ' '.join(bad) if bad else 'all passed'); sys.exit(bool(bad))
import soar_sml as S
lib, case = sys.argv[1:3]; learn = sys.argv[3] if len(sys.argv) > 3 else 'only'
goal = {'search': 1, 'equal': 2, 'task': 2, 'numeric': 2, 'better': 2, 'lasts': 9}.get(case, 3); C = '(<c> ^object-handle ctr'
ST = '^standing true ^better higher' if case == 'value' else ''
rules = ['sp {t*propose*init (state <s> ^superstate nil ^world <w> -^name) --> (<s> ^operator <o> + >) (<o> ^name initialize-t ^task-operator false)}',
f'''sp {{t*apply*init (state <s> ^operator.name initialize-t ^world.objects <objs>) --> (<s> ^name t ^environment none ^desireds <ds> ^flag-override <f>)
 (<f> ^cost-metric none ^iterative-step tie-impasse ^init-evaluation-depth one ^max-evaluation-depth 2) (<objs> ^object <c>) (<c> ^object-handle ctr ^anchored true ^value 0)
 (<ds> ^desired-count 1 ^desired <d> {ST}) (<d> ^object <o>) (<o> ^object-handle ctr ^value {goal})}}''',
'sp {t*ps (state <s> ^name t) --> (<s> ^problem-space <p>) (<p> ^name t ^agent-world true)}',
f'sp {{t*unach (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) {C} ^value <> {goal}) --> (<ds> ^unachieved <d>)}}']
if case != 'partial': rules.append(f'sp {{t*ach (state <s> ^desireds <ds> ^world <w>) (<w> ^anchored-world true ^objects.object <c>) (<ds> ^desired <d>) {C} ^value {goal}) --> (<ds> ^achieved <d>)}}')
if case == 'value': rules.append(f'sp {{t*value (state <s> ^name t -^superstate nil ^world.objects.object <c>) {C} ^value {goal}) --> (<s> ^numeric-value 7)}}')
if case == 'partial': rules.append(f'sp {{t*partial (state <s> ^name t -^superstate nil ^desireds <ds> ^world.objects.object <c>) {C} ^value {goal}) --> (<s> ^partial-success <ds>)}}')
if case == 'lasts': rules.append('sp {t*partial (state <s> ^name t ^real false ^random-pick true ^desireds <ds>) --> (<s> ^partial-success <ds>)}')
for n in 'ab':
    for part, value, ok in ([('', f'< {goal}', '')] if case != 'lasts' else [('*first', '0', ''), ('*second', '1', f'^superstate.superstate.ok-{n} true')]):
        rules.append(f'''sp {{t*propose*{n}{part} (state <s> {ok} ^problem-space.name t ^world <w>) (<w> ^anchored-world true ^objects.object <c>) {C} ^value {value}) --> (<s> ^operator <o> +)
 (<o> ^name {n} ^action-handle {n} ^task-operator true ^argument1 <c> ^argument-count 1 ^desireds <pre>) (<pre> ^desired-count 0)}}''')
    rules.append(f'sp {{t*apply*{n} (state <s> ^operator.name {n} ^internal-actions true ^world.objects.object <c>) {C} ^value <v>) --> (<c> ^value <v> - (+ <v> 1))}}')
if case == 'lasts': rules.append('sp {t*ok (state <s> ^superstate nil ^name t) --> (<s> ^ok-a true ^ok-b true)}')
if case in ('task', 'numeric', 'better', 'lasts'):
    act = {'task': '= <y>', 'better': '> <y>'}.get(case, '= 1 ^operator <y> = 1 ^numeric-indifferent-operator <x> <y>')
    rules.append(f'sp {{t*compare (state <s> ^problem-space.name t ^world.objects.object <c> ^operator <x> + ^operator <y> +) {C} ^value 1) (<x> ^name a) (<y> ^name b) --> (<s> ^operator <x> {act})}}')
rules += ['sp {test*pick (state <s> ^real true ^operator.name { << a b >> <n> }) --> (write (crlf) |PICK | <n> (crlf))}',
          'sp {test*random (state <s> ^random-continuation true) --> (write (crlf) |RANDOM | (crlf))}',
          'sp {test*marked (state <s> ^random-pick true) --> (write (crlf) |MARKED | (crlf))}',
          'sp {test*first (state <s> ^name selection ^superstate.superstate nil ^evaluation <e>) (<e> ^<< symbolic-value numeric-value >> << success partial-success 7 >>) --> (write (crlf) |FIRST | (crlf))}',
          'sp {test*result (state <s> ^name selection ^evaluation <e>) (<e> ^<< symbolic-value numeric-value >> << success partial-success 7 >>) --> (write (crlf) |RESULT | (crlf))}']
k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('t'); out = []
a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda *x: out.append(x[3]), None)
for c in (f'pushd "{lib}"', 'source soar-library.soar', 'popd', 'chunk ' + learn): a.ExecuteCommandLine(c)
for r in rules:
    x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
a.ExecuteCommandLine('srand 1'); a.ExecuteCommandLine('watch 0'); out.clear(); steps = 0; picks = []
def start():   # the learned rules that test the start value; None before the start's first success
    if 'FIRST' not in ''.join(out): return None
    names = re.findall(r'chunk\S+', a.ExecuteCommandLine('print --chunks'))
    return [r for r in (a.ExecuteCommandLine('print ' + n) for n in names) if re.search(r'\^value 0\b', r.split('-->')[0])]
learned = None; both = False
while steps < 400 and not picks:
    a.RunSelf(1); steps += 1; picks = [w.split()[0] for w in ''.join(out).split('PICK ')[1:]]
    if learned is None: learned = start()
    if case == 'lasts':
        names = re.findall(r'justify\S+', a.ExecuteCommandLine('print --justifications'))
        both |= any('ok-a true' in r and 'ok-b true' in r for r in (a.ExecuteCommandLine('print ' + n) for n in names))
text = ''.join(out)
rand, mark, found = (text.count(x) for x in ('RANDOM', 'MARKED', 'RESULT'))
learns = case in ('search', 'equal', 'task', 'better'); marks = goal == 3 or case in ('numeric', 'lasts')
ok = bool(picks) and found > 0 and (rand > 0) == (goal == 3) and (mark > 0) == marks and bool(learned) == (learns and learn == 'only') and not both
print(('PASS ' if ok else 'FAIL ') + f'{case}/{learn}: picks {"".join(picks)}, {rand} random continuations, {mark} states with a random pick, {found} successes used, {len(learned or ())} rules learned from the first, {steps} decisions' + ', a justification has both proposals' * both)
if '-v' in sys.argv: print('\n'.join(learned))
k.Shutdown(); sys.exit(not ok)
