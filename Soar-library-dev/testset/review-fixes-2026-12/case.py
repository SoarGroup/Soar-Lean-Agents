"""Library v2.65: the rules corrected after the review of 28 Dec 2026, each run alone on a small working memory.
The internal Thor simulator doesn't reach most of these situations, so each case loads only the named rules from the
library's files, builds the state they test, runs one or two decisions and looks at the result.
  D1-other, D1-holds         open-container beats go-to only for the container that holds the object
  D2-found, D2-task          finding the object of a failed grounding doesn't achieve the task; the task's own info desired does
  D3-holding, D3-receptacle  what is on a held object is on the world (receptacles are in-container's)
  D3-held-stays, D3-gone     on is kept while the object under it is held, and removed when the environment stops listing it
  D3-moved, D3-nested        on is removed when only another container lists the object, kept when both do
  D4-...                     a task defines one ^desireds
  D5-...                     the proposals' ^super-desired is the desired that they serve
  D6-moved, D6-listed, D6-percept   ^contains-object-handle goes when the object is elsewhere, stays while it is listed
  D7-out, D7-in              a desired for each dirty object that is not in the dishwasher, compared by handle
Usage: python case.py LIBDIR [CASE]     (needs soar-sml; without CASE runs them all; exit code 1 if one fails)"""
import sys, subprocess, re, os
OW, TS, AW = 'object-world/', 'thor-soar/', 'agent-world/elaborations/'
PS = '(<s> ^problem-space <p> ^flags <f> ^scene <sc> ^world <w> ^io-x <x>) (<p> ^name thor-world) (<sc> ^objects <so>) (<w> ^objects <wo> ^anchored-world true)'
D1 = PS + '''(<f> ^task-search-control true) (<w> ^in <i>) (<i> ^argument1 <k> ^argument2 <c1>) (<k> ^object-handle knife) (<c1> ^object-handle drawer1)
 (<s> ^operator <o1> + ^operator <o2> +) (<o1> ^name open-container ^argument1 <c>) (<o2> ^name go-to ^argument1 <k>) (<c> ^object-handle %s)'''
D2 = '''(<s> ^name selection ^evaluation <e> ^desireds <ds> ^world <w>) (<e> ^symbolic-value %s ^failed-grounding-info <if> ^desireds <de>)
 (<de> ^duplicate-of <ds>) (<ds> ^desired <d> ^desired-count 1) (<d> %s) (<if> ^unanchored-object <u>) (<u> ^object-handle knife)
 (<w> ^info <wi>) (<wi> ^unanchored-object <u> ^anchored-object <a>) (<a> ^object-handle Knife7)'''
def on(plate, table='', world='', egg=''):   # an egg that the scene has on a plate, and a table
    return PS + f'''(<f> ^view-frustum %s) (<so> ^object <e> <pl> <t>) (<wo> ^object <e> <pl>) (<e> ^object-handle egg {egg})
 (<pl> ^object-handle plate ^derived-from-input <di>) (<di> ^x 1 {plate}) (<t> ^object-handle table ^derived-from-input <dt>) (<dt> ^x 1 {table})
 (<sc> ^on <on>) (<on> ^argument1 <e> ^argument2 <pl>) {world}'''
HOLD = '(<w> ^holding-object <pl>) (<pl> ^contains-object-handle egg)'
D3H = PS + '(<wo> ^object <e>) (<w> ^holding-object <pl>) (<e> ^object-handle egg) (<pl> ^object-handle plate ^contains-object-handle egg %s)'
D5 = PS + '''(<s> ^quiescence t ^desireds <ds> ^external-top-state <s> ^memory-exhausted <a>) (<f> ^view-frustum true) (<w> ^real true) (<ds> ^desired <d> <d2>)
 (<d2> ^other true) (<so> ^object <r>) (<r> ^object-handle drawer1 ^class drawer ^receptacle true ^openable true) (<a> ^object-handle knife) '''
D6 = PS + '''(<so> ^object <pan> <e>) (<e> ^object-handle egg %s) (<pan> ^object-handle pan ^contains-object-handle egg ^derived-from-input <di>)
 (<di> ^contains-object-handle fork %s) (<sc> ^on <on>) (<on> ^argument1 <e> ^argument2 <pl>) (<pl> ^object-handle plate)'''
D7 = '''(<s> ^name clean-dishwasher ^problem-space <p> ^argument1 <dw> ^world <w> ^desireds <ds>) (<p> ^name clean-dishwasher) (<dw> ^object-handle dw)
 (<ds> ^desired <d>) (<d> ^dirty-dishes-in-dishwasher true) (<w> ^anchored-world true ^objects <wo>) (<wo> ^object <pl>) (<pl> ^object-handle plate ^dirty true) %s'''
ON, SC, SEARCH, OC = TS+'elaborations/on-location.soar', TS+'scene-creation.soar', TS+'search-closed-receptacles.soar', TS+'open-container.soar'
LOC, CD = 'thor-soar*elaborate*on-location', 'thor-soar*elaborate*clean-dishwasher*substate*desired-dirty-in-dishwasher'
G = [(OW+'Impasse__Operator_Tie/elaborations.soar', '*'), (OW+'elaborations/info-desireds.soar', '*'), (AW+'achieved-desireds.soar', '*')]
OPEN = [(OC, 'thor-soar*compare*open-container*better-than*go-to')]; F2 = [(SC, 'thor-soar*elaborate*scene-creation*scene-attribute-value*false2')]
def rel(*k): return [(ON, LOC + x) for x in k]
SEL, KNIFE = '(<s> ^operator <o>) (<o> ^name %s)', '(<s> ^operator <o> +) (<o> ^super-desired <d>) (<d> ^%s)'
# case: rules, working memory, condition, expected
C = {
 'D1-other':  (OPEN, D1 % 'drawer2', SEL % 'open-container', False),
 'D1-holds':  (OPEN, D1 % 'drawer1', SEL % 'open-container', True),
 'D2-found':  (G, D2 % ('failed-grounding', '^object <o>') + '(<o> ^object-handle cup ^broken true) (<ds> ^unachieved <d>)', '(<s> ^success)', False),
 'D2-task':   (G, D2 % ('partial-success', '^info <if>'), '(<s> ^success)', True),
 'D3-holding':    (rel('*holding'), D3H % '', '(<s> ^world.on <o>) (<o> ^argument1.object-handle egg ^argument2.object-handle plate)', True),
 'D3-receptacle': (rel('*holding'), D3H % '^receptacle true', '(<s> ^world.on)', False),
 'D3-held-stays': (rel('-remove'), on('', world=HOLD) % 'false', '(<s> ^scene.on)', True),
 'D3-gone':       (rel('-remove'), on('') % 'false', '(<s> ^scene.on)', False),
 'D3-moved':      (rel('-remove*contained-in-another-object'), on('', '^contains-object-handle egg') % 'true', '(<s> ^scene.on)', False),
 'D3-nested':     (rel('-remove*contained-in-another-object'), on('^contains-object-handle egg', '^contains-object-handle egg') % 'true', '(<s> ^scene.on)', True),
 'D5-handle':  ([(SEARCH, 'thor-soar*propose*search-closed-receptacles*info*object-handle')], D5 + '(<d> ^info <i>) (<i> ^unanchored-object <a>)', KNIFE % 'info', True),
 'D5-storage': ([(SEARCH, 'thor-soar*propose*search-closed-receptacles*info*object-handle*storage-known')], D5 + '(<d> ^info <i>) (<i> ^anchored-object <a>) (<a> ^storage-location <l>) (<l> ^class-handle drawer)', KNIFE % 'info', True),
 'D5-explore': ([(TS+'explore-receptacles.soar', 'thor-soar*propose*explore-receptacles')], D5 + '(<d> ^explore-receptacles true)', KNIFE % 'explore-receptacles', True),
 'D6-moved':   (F2, D6 % ('', ''), '(<s> ^scene.objects.object.contains-object-handle egg)', False),
 'D6-listed':  (F2, D6 % ('', '^contains-object-handle egg'), '(<s> ^scene.objects.object.contains-object-handle egg)', True),
 'D6-percept': (F2, D6 % ('^percept-handle egg2', '^contains-object-handle egg2'), '(<s> ^scene.objects.object.contains-object-handle egg)', True),
 'D7-out':     ([(TS+'clean-dishwasher/elaborations.soar', CD)], D7 % '', '(<s> ^desireds.desired.in)', True),
 'D7-in':      ([(TS+'clean-dishwasher/elaborations.soar', CD)], D7 % '(<w> ^in <i>) (<i> ^argument1 <pl> ^argument2 <dw2>) (<dw2> ^object-handle dw)', '(<s> ^desireds.desired.in)', False)}
for t in ('reachable-potato-class', 'turn-off-lightswitch-class', 'potato-in-microwave-class'):
    C['D4-' + t] = ([('thor-tasks/elaborations/desireds.soar', '*'), ('thor-tasks/elaborations/desireds-single.soar', '*')],
                    f'(<s> ^name thor-soar ^flags <f>) (<f> ^desired-selection {t})', '(<s> ^desireds <a> { <> <a> <b> })', False)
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
    for r in found: add(r)
add('sp {case*setup :o-support (state <s> ^superstate nil) --> ' + wm + '}')
add('sp {case*result (state <s> ^superstate nil ^checked true) ' + cond + ' --> (write |RESULT|)}')
a.ExecuteCommandLine('watch 0'); a.RunSelf(1); a.RunSelf(1)
add('sp {case*check (state <s> ^superstate nil) --> (<s> ^checked true)}'); a.RunSelf(1)
got = 'RESULT' in ''.join(out); ok = got == want
print(('PASS ' if ok else 'FAIL ') + f'{case}: {cond} {"holds" if got else "does not hold"}')
k.Shutdown(); sys.exit(not ok)
