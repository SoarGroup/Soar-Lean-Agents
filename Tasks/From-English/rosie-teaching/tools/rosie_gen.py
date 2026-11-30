"""Shared pieces for translating a Rosie teaching dialog into a world-convention Soar agent (pilot, 16 Nov 2026).

What is shared across tasks (see rosie-language.md for the reading of each statement form):
  - reading a .world file (objects, relations, relation sets) into world-convention objects and relation objects;
  - the task object that carries the goal (^goal-met true, a derived attribute) and the failure (state ^failure);
  - the loader file, the problem space, flags and achievement rules (from wg.py, worldgen v19);
  - writing the same rules with any example state (init, fail, final) as the initial world, for the state checks.
What each task's gen.py supplies: the operators (proposal + application), the maintained concepts and how
each action changes them, and the goal and failure elaborations, each with the statement it comes from."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wg

def _val(v):
    """World-file values: symbols lose Rosie's trailing sense number (red1 -> red); numbers stay numbers (4.0 -> 4)."""
    try:
        f = float(v)
        return int(f) if f == int(f) else f
    except ValueError:
        return re.sub(r'1$', '', v)

def read_world(path):
    """-> objects {id: {attr: value}}, relations {name: [(id1, id2)]}, sets {name: [[ids]]}"""
    objs, rels, sets = {}, {}, {}
    for block in open(path).read().strip().split('\n\n'):
        lines = [l.split() for l in block.strip().splitlines() if l.strip()]
        if not lines: continue
        head = lines[0]
        if head[0] == 'objid':
            objs[int(head[1])] = {l[0]: _val(l[1]) for l in lines[1:]}
        elif head[0] == 'predicate':
            rels.setdefault(_val(head[1]), []).extend((int(a), int(b)) for a, b in lines[1:])
        elif head[0] == 'predicate-set':
            sets.setdefault(head[1], []).extend([int(x) for x in l] for l in lines[1:])
    return objs, rels, sets

class RosieTask:
    """name: task name; desc: header comment; world: path of the initial world file;
    handle(id, attrs) -> handle string; maintained: names of one-argument relations kept by the actions,
    computed for the initial world by concept(name, objs, rels) -> set of ids."""
    def __init__(s, name, desc, world, handle, maintained=(), concept=None, static=(), derived=('goal-met',),
                 member_sets=(), copy_relations=('below',), extra_flags='', task_props=None,
                 extra_props=None, static_relations=None, aggregate=None):
        # aggregate: interchangeable objects kept as counts (tools/aggregate.py, World-Conventions L7-027): the members
        # and their membership relations are left out; each place gets ^<kind>-count and each kind a ^type kind object.
        s.name = name
        s.objs, s.rels, s.sets = read_world(world)
        s.h = {i: handle(i, a) for i, a in s.objs.items()}
        s.groups = aggregate or {}
        gone = {i for g in s.groups.values() for i in g['members']}
        places = sorted({p for g in s.groups.values() for p in g['places']} |
                        {b for g in s.groups.values() for a, b in s.rels.get(g['relation'], []) if b not in gone and
                         s.objs[b].get('category') == s.objs[next(iter(g['places']))].get('category')}) if s.groups else []
        place_cat = {s.objs[p].get('category') for p in places}
        t = s.t = wg.Task(name, desc, layout='flat', static=static, derived=list(derived))
        for i, a in sorted(s.objs.items()):
            if i in gone: continue
            props = {'type': a['category'], **{k: v for k, v in a.items() if k != 'category'},
                     **(extra_props(i, a, s.rels) if extra_props else {})}
            if a.get('category') in place_cat:
                props.update({f'{k}-count': g['places'].get(i, 0) for k, g in s.groups.items()})
            t.objects.append((s.h[i], props, []))
        for k, g in sorted(s.groups.items()):
            t.objects.append((k, {'type': 'kind', **{a: v for a, v in g['attrs'].items() if a != 'category'},
                                  'kind-of': g['attrs'].get('category'), 'total': len(g['members'])}, []))
        t.objects.append(('task', {'type': 'task', **(task_props or {})}, []))
        for rel in ('on', 'below'):
            for k, (a, b) in enumerate(s.rels.get(rel, [])):
                if a in gone or b in gone: continue
                v = f'<{rel}-{k}>'
                t.init_extra += [f'(<w> ^{rel} {v})', f'({v} ^argument1 <o-{s.h[a]}> ^argument2 <o-{s.h[b]}>)']
        for name_ in maintained:
            for i in sorted(concept(name_, s.objs, s.rels)):
                v = f'<{name_}-{s.h[i]}>'
                t.init_extra += [f'(<w> ^{name_} {v})', f'({v} ^argument1 <o-{s.h[i]}>)']
        for setname, objtype in member_sets:   # a predicate-set becomes objects of objtype and a static member relation
            for k, members in enumerate(s.sets.get(setname, []), 1):
                lh = f'{objtype}-{k}'
                t.objects.append((lh, {'type': objtype}, []))
                for m in members:
                    v = f'<member-{k}-{s.h[m]}>'
                    t.init_extra += [f'(<w> ^member {v})', f'({v} ^argument1 <o-{lh}> ^argument2 <o-{s.h[m]}>)']
        for rel, pairs in (static_relations or {}).items():   # static relations computed by the task from the world file
            for k, (a, b) in enumerate(pairs):
                v = f'<{rel}-{k}>'
                t.init_extra += [f'(<w> ^{rel} {v})', f'({v} ^argument1 <o-{s.h[a]}> ^argument2 <o-{s.h[b]}>)']
        t.copy_relations = list(copy_relations) + list(static_relations or {}) + list(maintained) + (['member'] if member_sets else [])
        t.extra_flags = extra_flags
        t.desired.append(('task', {'goal-met': 'true'}))
        t.add(t.achievement())

    def add(s, text): s.t.add(text)

    # Goals over every object of a kind (World-Conventions L8-032, JL 29 Nov 2026): "all the red blocks are on a red
    # location" is given to the library as one desired per object, (<h> ^<attr> true), with an elaboration that sets
    # ^<attr> on each object that meets its part of the goal. The library's counts of achieved and unachieved desireds
    # then show progress (iterative deepening starts at the number unachieved; each move that achieves one is seen),
    # where one ^goal-met desired on the task object showed none. The task's ^goal-met rule is kept for the state checks.
    MAX_DESIREDS = 10   # the library counts at most 10 desireds (L8-004); more objects keep the single goal desired
    def per_object_goal(s, attr, handles, rule, goal='goal-met'):
        """Replace the desired (task ^<goal> true) by one desired (h ^<attr> true) per handle, when there are at most
        MAX_DESIREDS; rule is the elaboration that sets ^<attr> true on an object. Returns the desired list (or None)."""
        if not handles or len(handles) > s.MAX_DESIREDS: return None
        des = [(h, {attr: 'true'}) for h in handles]
        if goal == 'goal-met':
            s.t.desired = [d for d in s.t.desired if d != ('task', {'goal-met': 'true'})] + des
        s.t.goal_desireds = getattr(s.t, 'goal_desireds', {})
        s.t.goal_desireds[goal] = des
        if attr not in s.t.derived: s.t.derived.append(attr)
        s.t.add(per_object_rules(rule, attr, handles))
        return des

    def text(s): return s.t.text()

    def write(s, out):
        # Learning setting from the task's English statement (tools/learning.py, World-Conventions L5-021).
        import learning, solution_length, sequence, output_form
        extra = learning.block('english-input.txt') if os.path.exists('english-input.txt') else ''
        if os.path.exists('english-input.txt'):
            extra = solution_length.block('english-input.txt', s.name) + extra
            # Phases and loops (tools/sequence.py, World-Conventions L8-026 to L8-030); the task's generator has written
            # a rule that sets ^<name>-met on the task object for each goal the sequence names.
            seq = sequence.read('english-input.txt')
            if seq: sequence.apply(s.t, seq)
            # The environment's output form (tools/output_form.py, World-Conventions L10-018).
            form = output_form.read('english-input.txt')
            if form: s.t.output = form
        open(out, 'w').write(s.text() + extra)

def per_object_rules(rule, attr, handles):
    """One copy of the per-object elaboration per handle, each testing its object's handle as a constant (World-Conventions
    L8-032; as spec_backend.goal_part_rule). With one rule over a variable object, a rule learned from a success left each
    desired's handle a variable, and several desireds could then match one object (29 Nov 2026: English towers-of-hanoi
    learned 'small to c succeeds' with only the large disk on c)."""
    import re
    m = re.search(r'sp \{(\S+)\n', rule); x = re.search(r'\((<[^>]+>) \^' + re.escape(attr) + r' true\)', rule)
    assert m and x, ('per-object rule not recognized', attr)
    head, body = rule[:m.start()], rule[m.start():]
    return head + '\n'.join(body.replace(m.group(0), f'sp {{{m.group(1)}*{h}\n', 1)
                             .replace('\n-->', f'\n   ({x.group(1)} ^object-handle {h})\n-->', 1) for h in handles)


def loader(task_file, rules_file, depth_to_repo):
    """The task's .soar loader: the shared library from the repository, then the task rules."""
    lib = '/'.join(['..'] * depth_to_repo + ['Soar', 'soar-library'])
    return f'''# Loads the shared Soar library from the repository (Soar/soar-library), then the task rules.
# The path assumes this folder sits at Tasks/From-English/rosie-teaching/<category>/<task>.
# To use another library location: SOAR_LIBRARY=/path/to/soar-library python3 gen.py
pushd "{os.environ.get('SOAR_LIBRARY', lib)}"
source soar-library.soar
popd
source {rules_file}
'''
