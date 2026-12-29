"""Library v2.66: rules that named the objects of one kitchen now go by class (D10 of the review of 28 Dec 2026).
Each case loads only the named rules from the library's files, builds the state they test and looks at the result.
  plate               what is on any plate is not in what holds the plate
  counter, counter-2  clean-counters keeps the things on the counter that holds the most of them, whatever its name
  counter-fixtures    food, shakers and fixtures don't count in that choice
  counter-empty       with nothing to count, one counter is still chosen
  cabinet, used, used-only   a cabinet by class for the first shaker, then the cabinet that holds it
Usage: python case.py LIBDIR [CASE]     (needs soar-sml; without CASE runs them all; exit code 1 if one fails)"""
import sys, subprocess, re, os
CC = 'thor-soar/clean-counters/'
def on(*things):   # (object handle, class, counter) on two counters
    return ' '.join(f'(<w> ^on <n{i}>) (<n{i}> ^argument1 <a{i}> ^argument2 <{c}>) (<a{i}> ^object-handle {h} ^class {k})' for i, (h, k, c) in enumerate(things))
# The rules test the state above (^superstate.operator.name clean-counters); the case gives the top state a stand-in for it.
BASE = """(<s> ^name clean-counters ^above <x> ^world <w>) (<x> ^operator <xo> ^desireds <ds>) (<xo> ^name clean-counters) (<ds> ^desired <d>) (<d> ^clean-counters true)
 (<w> ^objects <wo>) (<wo> ^object <c1> <c2>) (<c1> ^object-handle CounterTop5 ^class countertop ^anchored true) (<c2> ^object-handle CounterTop9 ^class countertop ^anchored true) """
CHOOSE = [(CC + 'choose-storage-counter.soar', '*')]; KEPT = '(<s> ^above.desireds.desired.storage-counter %s)'
SHAKER = BASE + '(<d> ^storage-counter CounterTop5) (<wo> ^object <p>) (<p> ^object-handle SaltShaker3 ^class saltshaker ^graspable true)'
IN = "(<w> ^in <i>) (<i> ^argument1 <q> ^argument2 <cab>) (<q> ^object-handle PepperShaker4 ^class peppershaker) (<cab> ^object-handle Cabinet2 ^class cabinet ^anchored true)"
SURF = [(CC + 'clean-surface.soar', x) for x in ('thor-soar*propose*clean-counters*cabinet', 'thor-soar*propose*clean-counters*cabinet*used')]
PUT = '(<s> ^operator <o> +) (<o> ^desireds.desired.in.argument2.object-handle %s)'
C = {
 'plate': ([('thor-soar/elaborations/on-location.soar', 'thor-soar*elaborate*on-location*plate')],
           """(<s> ^problem-space.name thor-world ^scene.objects <so>) (<so> ^object <p> <t> <e>) (<p> ^class plate ^object-handle Plate7 ^derived-from-input.contains-object-handle Egg1)
           (<e> ^object-handle Egg1) (<t> ^object-handle CounterTop5 ^derived-from-input.contains-object-handle Plate7)""", '(<s> ^scene.objects.object <t>) (<t> ^object-handle CounterTop5 ^not-contain.object-handle Egg1)', True),
 'counter':   (CHOOSE, BASE + on(('Book2', 'book', 'c1'), ('Mug1', 'mug', 'c1'), ('Bowl10', 'bowl', 'c1'), ('Cup3', 'cup', 'c2'), ('Pot4', 'pot', 'c2')), KEPT % 'CounterTop5', True),
 'counter-2': (CHOOSE, BASE + on(('Book2', 'book', 'c1'), ('Cup3', 'cup', 'c2'), ('Pot4', 'pot', 'c2')), KEPT % 'CounterTop9', True),
 'counter-fixtures': (CHOOSE, BASE + on(('Toaster1', 'toaster', 'c1'), ('Apple1', 'apple', 'c1'), ('SaltShaker1', 'saltshaker', 'c1'), ('Cup3', 'cup', 'c2')), KEPT % 'CounterTop9', True),
 'counter-empty': (CHOOSE, BASE, KEPT % '<any>', True),
 'cabinet':      (SURF, SHAKER, PUT % '|Undefined-cabinet|', True),
 'used':         (SURF, SHAKER + IN, PUT % 'Cabinet2', True),
 'used-only':    (SURF, SHAKER + IN, PUT % '|Undefined-cabinet|', False)}
if len(sys.argv) < 3:
    bad = [c for c in C if subprocess.run([sys.executable, __file__, sys.argv[1], c]).returncode]
    print('failed: ' + ' '.join(bad) if bad else 'all passed'); sys.exit(bool(bad))
import soar_sml as S
lib, case = sys.argv[1:3]; files, wm, cond, want = C[case]
k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('t'); out = []
a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda *x: out.append(x[3]), None)
def add(r):
    x = a.ExecuteCommandLine(r); assert 'rror' not in x, (x, r)
for f, name in files:
    text = open(os.path.join(lib, f), encoding='utf8').read()
    found = [m[0] for m in re.finditer(r'^sp \{(\S+)\s.*?^\s*[^#\n]*\}[ \t]*$(?=\s*(?:^#|^sp |\Z))', text, re.S | re.M) if name in ('*', m[1])]
    assert found, name
    for r in found: add(re.sub(r'\^superstate\b', '^above', r) if f.startswith(CC) else r)
add('sp {case*setup :o-support (state <s> ^superstate nil) --> ' + wm + '}')
add('sp {case*result (state <s> ^superstate nil ^checked true) ' + cond + ' --> (write |RESULT|)}')
a.ExecuteCommandLine('watch 0'); a.RunSelf(1); a.RunSelf(1)
add('sp {case*check (state <s> ^superstate nil) --> (<s> ^checked true)}'); a.RunSelf(1)
got = 'RESULT' in ''.join(out); ok = got == want
print(('PASS ' if ok else 'FAIL ') + f'{case}: {cond} {"holds" if got else "does not hold"}')
k.Shutdown(); sys.exit(not ok)
