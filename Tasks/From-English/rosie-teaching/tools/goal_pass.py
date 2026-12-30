"""goal_pass.py: every mark a task derives for its goal has a value, true or false (World-Conventions L8-032, L3-110, L6-020;
JL, 28 and 29 Dec 2026). The generators write the rules that give a mark true; this pass, the last step of
every generator (convpass.goal_values), adds the rules that give it false, each from positive structure, so that a rule learned from an unmet
goal keeps the reason.

A mark is an attribute that an elaboration sets to true on an object and that the problem space lists as
^dont-copy-object-attribute, on an object that is, or stands for, a desired: ^goal-met, ^<phase>-met, ^goal-part and the
per-object marks. The pass reads the initial world, the effects of the operators and the rule that gives true, and splits the
conditions of that rule into those no operator can change, which say what the rule is about, and those that can fail. It
adds one rule for each condition that can fail (rules that differ only in one object's handle become one rule over
those handles):

  a value        (<o> ^p v)                    fails when (<o> ^p <> v)
  a relation     every <x> has one, always     fails when <x> has it to something else: (<r> ^argument1 <x> ^argument2 <> <y>),
                                               or to an object without the value asked for
  a relation     <x> may have none             fails when <x> has the opposite, a relation the operators keep: one that is there
                                               (clear for below) or, where there is none, no-<relation>, which this pass adds to the
                                               initial world and to the operator applications that add and remove the relation
                                               (L11-003). Where one removes it, the goal has to name every argument, and only
                                               the goal's own objects get it back
  alternatives   the goal can be met in        fails when every way has failed: ^unmet-way <h> on the task object for each way
                 several ways (three lines)    that has, and false when all of them have

It stops with an error where it finds no such rule, so a goal is never left without a value. That error names a gap: the
goal's generator has to keep a count or a mark (L8-032). tools/check_goal_values.py checks in running agents that each mark
has exactly one value.
"""
import itertools
import re

OPS = {'>': '<=', '<': '>=', '>=': '<', '<=': '>'}
PREF = ('+', '-', '>', '<', '=', '!', '~')


class Gap(Exception):
    """No rule from positive structure was found for a goal's unmet case."""


# ---- reading rules ----

def tokens(s):
    return re.findall(r'\|[^|]*\||<<|>>|<=>|<>|<=|>=|<[A-Za-z][\w*-]*>|-\{|-\(|[(){}]|\^[^\s(){}]+|[^\s(){}]+', s)


def value(tok, i):
    """One value test at tok[i] -> (list of (op, operand), next i); op '=' for a constant or a variable."""
    t = tok[i]
    if t == '{':
        out, i = [], i + 1
        while tok[i] != '}':
            v, i = value(tok, i)
            out += v
        return out, i + 1
    if t == '<<':
        j = tok.index('>>', i)
        return [('in', tuple(tok[i + 1:j]))], j + 1
    if t == '$':
        return value(tok, i + 1)
    if t in ('<>', '<', '>', '<=', '>=', '<=>'):
        return [(t, tok[i + 1])], i + 2
    return [('=', t)], i + 1


def conditions(lhs):
    """The left side as [(negated, facts)]; a fact is (id, attribute path, value test, source text of the value)."""
    lhs = re.sub(r'(?m)^\s*#.*$', '', lhs)
    tok = tokens(lhs)
    out, i = [], 0

    def cond(i):
        facts, i = [], i + 1
        if tok[i] == 'state': i += 1
        x, i = tok[i], i + 1
        while tok[i] != ')':
            neg = tok[i].startswith('-^')
            a, i = tok[i].lstrip('-')[1:], i + 1
            n = 0
            while i < len(tok) and tok[i] != ')' and not tok[i].startswith('^') and not tok[i].startswith('-^'):
                j = i
                v, i = value(tok, i)
                if tok[i] == '+': i += 1
                facts.append((x, a, v, ' '.join(tok[j:i]), neg))
                n += 1
            if not n: facts.append((x, a, [], '', neg))
        return facts, i + 1
    while i < len(tok):
        t = tok[i]
        if t == '(':
            f, i = cond(i)
            pos = [x[:4] for x in f if not x[4]]
            if pos: out.append((False, pos))
            out += [(True, [x[:4]]) for x in f if x[4]]
        elif t == '-(':
            f, i = cond(i)
            out.append((True, [x[:4] for x in f]))
        elif t == '-{':
            fs, i = [], i + 1
            while tok[i] != '}':
                f, i = cond(i) if tok[i] == '(' else ([], i + 1)
                fs += [x[:4] for x in f]
            out.append((True, fs))
            i += 1
        else:
            i += 1
    return out


def actions(rhs):
    """The right side as [(id, attribute, value, removed)] (values that are function calls as '(...)')."""
    tok = tokens(re.sub(r'(?m)^\s*#.*$', '', rhs))
    out, i = [], 0
    while i < len(tok):
        if tok[i] != '(':
            i += 1
            continue
        x, i = tok[i + 1], i + 2
        if not x.startswith('<'):
            d = 1
            while d:
                d += {'(': 1, '-(': 1, ')': -1}.get(tok[i], 0)
                i += 1
            continue
        while tok[i] != ')':
            if not tok[i].startswith('^'):
                i += 1
                continue
            a, i = tok[i][1:], i + 1
            while tok[i] != ')' and not tok[i].startswith('^'):
                if tok[i] == '(':
                    d, j = 1, i + 1
                    while d:
                        d += {'(': 1, ')': -1}.get(tok[j], 0)
                        j += 1
                    v, i = '(' + ' '.join(tok[i + 1:j - 1]) + ')', j
                else:
                    v, i = tok[i], i + 1
                rem = False
                if tok[i] == '-' : rem, i = True, i + 1
                elif tok[i] in PREF: i += 1
                out.append((x, a, v, rem))
        i += 1
    return out


def isvar(x):
    return x.startswith('<') and x.endswith('>') and len(x) > 2


def bound(test):
    """The variable a value test binds, if any."""
    return next((o for op, o in test if op == '=' and isvar(o)), None)


class Rule:
    def __init__(s, text):
        s.text = text
        s.name = text.split('{', 1)[1].split()[0]
        body = text.split('{', 1)[1][len(s.name) + 1:].rstrip()[:-1]
        lhs, _, rhs = body.partition('-->')
        s.lhs = lhs
        s.conds = conditions(re.sub(r'(?m)^\s*:[\w-]+\s*$', '', lhs))
        s.acts = actions(rhs)
        s.pos = [f for neg, fs in s.conds if not neg for f in fs]
        s.worlds = {bound(t) for x, a, t, _ in s.pos if a == 'world'} | {'<w>'}
        s.sets = {bound(t) for x, a, t, _ in s.pos if x in s.worlds and a == 'objects'}
        # object variable -> type (None for ^object)
        s.objs = {}
        for x, a, t, _ in s.pos:
            if (x in s.sets) or (x in s.worlds and a.startswith('objects.')):
                ty = a.split('.')[-1]
                s.objs[bound(t)] = None if ty == 'object' else ty
        for x, a, t, _ in s.pos:
            if x in s.objs and a == 'type' and s.objs[x] is None and len(t) == 1 and t[0][0] == '=' and not isvar(t[0][1]):
                s.objs[x] = t[0][1]
        s.rels = s.relations([f for f in s.pos])
        for r, (rel, args) in s.rels.items():      # an object known only as an argument of a relation (L3-104)
            for n, t in args.items():
                if bound(t) and bound(t) not in s.objs: s.objs[bound(t)] = None

    def relations(s, facts):
        """relation-object variable -> (relation, {argument number: value test})."""
        out = {}
        for x, a, t, _ in facts:
            if x in s.worlds and a not in ('objects',) and '.' not in a and bound(t): out[bound(t)] = (a, {})
        for x, a, t, _ in facts:
            m = re.fullmatch(r'argument(\d+)', a)
            if m and x in out: out[x][1][int(m.group(1))] = t
        return {r: v for r, v in out.items() if v[1]}


# ---- what the agent's rules say about its world ----

class World:
    """The initial world and what the operators can change, read from the rules of one agent."""
    def __init__(s, rules):
        s.rules = rules
        s.init = next((r for r in rules if re.search(r'\*apply\*(initialize|init)', r.name) and any(a == 'object-handle' for _, a, _, _ in r.acts)), None)
        if s.init is None: raise Gap('no initialization rule that makes the world')
        val, sub = {}, {}
        for x, a, v, rem in s.init.acts: val.setdefault(x, []).append((a, v))
        s.obj = {}      # handle -> {attribute: value}
        hv = {}
        for x, avs in val.items():
            d = dict(avs)
            if 'object-handle' in d and 'anchored' in d:
                for a, v in list(avs):
                    if isvar(v) and v in val:
                        for b, w in val[v]: d[f'{a}.{b}'] = w
                s.obj[d['object-handle']] = d
                hv[x] = d['object-handle']
        s.var = {h: x for x, h in hv.items()}
        s.rel = {}      # relation -> [{n: handle}]
        for x, a, v, rem in s.init.acts:
            if x in s.init.worlds and v in val and v not in hv:
                args = {int(b[8:]): hv.get(c, c) for b, c in val[v] if re.fullmatch(r'argument\d+', b)}
                if args: s.rel.setdefault(a, []).append(args)
        s.apply = [r for r in rules if r is not s.init and '*apply*' in r.name and not re.search(r'\*apply\*initialize', r.name)]
        s.attrs, s.changes, s.derived_rel, s.elaborated = set(), {}, set(), set()
        s.kept, s.named, s.marks = {}, set(), []
        s.typed = not any(a in ('object', 'objects.object') for r in rules for _, a, _, _ in r.pos)
        for r in s.apply:
            for x, a, v, rem in r.acts:
                if x in r.objs: s.attrs.add(a)
            for rel, ch in s.effects(r): s.changes.setdefault(rel, []).append((r, ch))
        for r in rules:
            if r in s.apply or r is s.init: continue
            for x, a, v, rem in r.acts:
                if x in r.objs: s.attrs.add(a); s.elaborated.add(a)
                if x in r.worlds and isvar(v): s.derived_rel.add(a)

    @staticmethod
    def effects(r):
        """[(relation, {'del': args or None, 'add': args or None, 'var': relation variable})] of one application rule; args
        maps an argument number to a variable or constant."""
        new = {}
        for x, a, v, rem in r.acts:
            m = re.fullmatch(r'argument(\d+)', a)
            if m: new.setdefault(x, []).append((int(m.group(1)), v, rem))
        out = []
        one = lambda t: next((o for op, o in t if op == '='), None)
        for x, a, v, rem in r.acts:
            if x in r.worlds and a != 'objects':
                if rem and v in r.rels: out.append((a, {'del': {n: one(t) for n, t in r.rels[v][1].items()}, 'add': None, 'var': v}))
                elif rem: out.append((a, {'del': {}, 'add': None, 'var': v}))
                elif v in new: out.append((a, {'del': None, 'add': {n: o for n, o, rm in new[v] if not rm}, 'var': v}))
        for x, chs in new.items():
            if x in r.rels:
                old = {n: one(t) for n, t in r.rels[x][1].items()}
                now = dict(old)
                for n, o, rm in chs:
                    if not rm: now[n] = o
                out.append((r.rels[x][0], {'del': old, 'add': now, 'var': x}))
        return out

    def dynamic(s, rel):
        return rel in s.changes or rel in s.derived_rel

    def handles(s, ty):
        return [h for h, d in s.obj.items() if ty in (None, 'object') or d.get('type') == ty]

    def total(s, rel, key, dom):
        """Has every object of dom exactly one <rel> with it as argument key, at the start and after every operator?"""
        if rel in s.derived_rel: return False
        n = {h: 0 for h in dom}
        for args in s.rel.get(rel, []):
            if args.get(key) in n: n[args[key]] += 1
        if any(c != 1 for c in n.values()): return False
        for r, _ in s.changes.get(rel, []):
            d, a = [], []
            for rl, ch in s.effects(r):
                if rl != rel: continue
                for k, l in (('del', d), ('add', a)):
                    if ch[k] is not None:
                        v = ch[k].get(key)
                        if not s.could_be(r, v) & set(dom): continue
                        l.append(v)
            if sorted(map(str, d)) != sorted(map(str, a)): return False
        return True

    def opposite(s, rel, key, dom, has, good=None):
        """(relation, argument number) of a relation that the operators keep and that exactly the objects of dom outside <has>
        have: a one-argument relation if there is one."""
        rest = set(dom) - set(has)
        for c, tuples in sorted(s.rel.items(), key=lambda q: (max(map(len, q[1])), q[0])):
            if c == rel or c not in s.changes: continue
            for n in sorted({n for t in tuples for n in t}):
                if {t.get(n) for t in tuples if t.get(n) in dom} == rest and s.paired(rel, key, c, n, dom, good): return c, n
        return None

    def keep(s, rel, keys, tuples, task):
        """Name no-<rel>, a relation of the objects that do not have <rel> (L11-003); write() adds it to the agent. An operator
        that adds <rel> removes it; one that removes <rel> gives it back, for the objects that the goal names, so the goal has
        to name every argument (an object can have another <rel> left)."""
        for r, ch in s.changes.get(rel, []):
            if ch['del'] is None: continue
            if not keys or any(set(t) != set(keys) for t in s.rel.get(rel, [])) or any(set(c) != set(keys) for c in (ch['del'], ch['add']) if c is not None):
                raise Gap(f'nothing says that an object has no ^{rel}, which an operator removes')
            if any(c['add'] is not None for q, c in s.changes[rel] if q is not r and s.operator(q) == s.operator(r)):
                raise Gap(f'an operator removes ^{rel} and adds it in another rule')
        if rel in s.derived_rel: raise Gap(f'^{rel} is derived')
        have = {tuple(t.get(k) for k in keys) for t in s.rel.get(rel, [])}
        k = s.kept.setdefault(rel, (keys, set(), task, set()))
        if k[0] != keys: raise Gap(f'two goals ask for ^{rel} of different arguments')
        k[1].update(t for t in tuples if t not in have)
        k[3].update(tuples)
        return f'no-{rel}'

    @staticmethod
    def operator(r):
        """(operator, internal or environment-effect) of an application rule."""
        m = re.match(r'[^*]+\*apply\*([^*]+)\*(internal|environment-effect)?', r.name)
        return (m.group(1), m.group(2)) if m else (r.name, '')

    def can_act_on(s, r, v):
        """could_be, less the objects for which the operator is never proposed: a proposal tests relations that nothing changes
        (only a truck is driven), and the application rule does not repeat them."""
        ok = s.could_be(r, v)
        hv = next((bound(t) for x, a, t, _ in r.pos if x == v and a == 'object-handle'), None)
        n = next((m.group(1) for x, a, t, _ in r.pos for m in [re.fullmatch(r'argument(\d+)(\.object-handle)?', a)] if m and hv and bound(t) == hv), None)
        ps = [q for q in s.rules if any(a == 'name' and w == s.operator(r)[0] for _, a, w, _ in q.acts) and any(a == 'operator' for _, a, _, _ in q.acts)]
        if n is None or not ps: return ok
        may = set()
        for q in ps:
            y = next((w for _, a, w, _ in q.acts if a == f'argument{n}'), None)
            if y not in q.objs: return ok
            may |= {h for h in s.could_be(q, y) if all(any(t.get(i) == h for t in s.rel.get(rel, []))
                    for rel, args in q.rels.values() if not s.dynamic(rel) for i, u in args.items() if bound(u) == y)}
        return ok & may

    def gives_back(s, r, ch, rel, keys, tuples):
        """The conditions under which rule r, which removes a <rel>, leaves objects of the goal without it: [lines], one for
        each rule. The objects are the goal's, by handle (L8-032), and the rule does not add the same <rel> again."""
        d = [ch['del'][k] for k in keys]
        can = [s.can_act_on(r, v) if isvar(v) else {v} for v in d]
        rest = {}
        for t in sorted(tuples):
            if all(h in c for h, c in zip(t, can)): rest.setdefault(t[1:], []).append(t[0])
        groups = {}
        for t, hs in rest.items(): groups.setdefault(tuple(hs), []).append(t)
        groups = [[hs] + [list(q) for q in zip(*ts)] if len(d) < 3 else None for hs, ts in groups.items()]
        if None in groups: groups = [[[h] for h in t] for t in sorted(tuples) if all(h in c for h, c in zip(t, can))]
        one = lambda hs: hs[0] if len(hs) == 1 else '<< ' + ' '.join(hs) + ' >>'
        named = [[f'   ({v} ^object-handle {one(hs)})' for v, hs in zip(d, g) if isvar(v)] for g in groups]
        other = [[]]        # not what the same rule adds: another object in the first argument that differs
        for a in [c['add'] for rl, c in s.effects(r) if rl == rel and c['add'] is not None]:
            diff = [k for k in keys if a[k] != ch['del'][k]]
            other = [o + [f"   ({ch['var']} ^argument{k} {a[k]})" for k in diff[:i]] + [f"   ({ch['var']} ^argument{diff[i]} <> {a[diff[i]]})"]
                     for o in other for i in range(len(diff))]
        return [n + o for n in named for o in other]

    def ends(s, rel, n):
        """The initial objects that can be argument n of a relation: of the types that are there at the start or that an
        operator puts there."""
        ty = {s.obj[t[n]].get('type') for t in s.rel.get(rel, []) if t.get(n) in s.obj}
        for r, ch in s.changes.get(rel, []):
            v = (ch['add'] or {}).get(n)
            if v in r.objs:
                if r.objs[v] is not None: ty.add(r.objs[v])
                elif v != (ch['del'] or {}).get(n) and not any(v in [bound(t) for t in a.values()] for _, a in r.rels.values()): return list(s.obj)
        return [h for h, d in s.obj.items() if d.get('type') in ty]

    def always(s, a, dom, t):
        """Does every value that an object of dom has, or that an operator gives, satisfy the test? (A cell's number is copied
        from a number object, and those are all more than zero.)"""
        if a in s.elaborated or any(isinstance(o, str) and isvar(o) for _, o in t): return False
        if any(sat(t, d[a], {}) is None for d in s.obj.values() if a in d): return False
        for r in s.apply:
            for x, b, v, rem in r.acts:
                if b != a or rem or x not in r.objs or not s.could_be(r, x) & set(dom): continue
                if not any(y in r.objs and bound(u) == v and (b2 == a or b2 not in s.attrs and all(b2 in s.obj[h] and sat(t, s.obj[h][b2], {}) is not None for h in s.could_be(r, y)))
                           for y, b2, u, _ in r.pos): return False
        return True

    def could_be(s, r, v):
        """The initial objects that variable v of rule r can be, by its type and its tests of constants."""
        if v not in r.objs: return set(s.obj)
        ok = set(s.handles(r.objs[v]))
        for x, a, t, _ in r.pos:
            if x == v and a not in s.attrs and a != 'type':
                k = [(op, o) for op, o in t if not (isinstance(o, str) and isvar(o))]
                if k: ok = {h for h in ok if a in s.obj[h] and sat(k, s.obj[h][a], {}) is not None}
        return ok

    def paired(s, rel, key, c, n, dom, good=None):
        """Do the operators remove <c> of an object of dom where they give it <rel>, and the reverse? With good (argument
        number -> objects), <rel> counts only when it is to one of those, and every <rel> an operator adds has to be. key None:
        rel is an attribute of the object. Rules are compared by operator, since one effect can be in several rules."""
        ops, dom = {}, set(dom)
        for r in s.apply:
            e = ops.setdefault(s.operator(r), {'r+': set(), 'r-': set(), 'c+': set(), 'c-': set()})
            hv = {}
            for x, a, t, _ in r.pos:     # variables are compared across rules by the operator argument they stand for
                if a == 'object-handle' and x in r.objs and bound(t): hv[x] = bound(t)
            can = lambda v: v is not None and s.could_be(r, v) & dom
            if key is None:
                e['r+'] |= {hv.get(x, x) for x, a, v, rem in r.acts if a == rel and not rem and can(x)}
            for rl, ch in s.effects(r):
                if rl == rel and key is not None:
                    d, a = (ch['del'] or {}).get(key), (ch['add'] or {}).get(key)
                    if good is not None and can(a) and any(not s.could_be(r, ch['add'].get(q)) <= set(g) for q, g in good.items()): return False
                    if d == a and good is None: continue
                    if can(a): e['r+'].add(hv.get(a, a))
                    if can(d) and d != a: e['r-'].add(hv.get(d, d))
                elif rl == c:
                    d, a = (ch['del'] or {}).get(n), (ch['add'] or {}).get(n)
                    if d == a: continue
                    if can(a): e['c+'].add(hv.get(a, a))
                    if can(d): e['c-'].add(hv.get(d, d))
        return all(e['r+'] - e['r-'] == e['c-'] - e['c+'] and e['r-'] - e['r+'] == e['c+'] - e['c-'] for e in ops.values())

    def grows(s, rel, key, dom):
        """Is <rel> of an object only ever added (never removed or moved away from it)?"""
        return rel not in s.derived_rel and not any(
            ch['del'] is not None and ch['del'].get(key) != (ch['add'] or {}).get(key) for _, ch in s.changes.get(rel, []))

    def one_at_most(s, rel, key, dom):
        """Can an object of dom have at most one <rel>? Each rule that adds one to it removes one, or tests that it has none."""
        if all(sum(1 for a in s.rel.get(rel, []) if a.get(key) == h) < 2 for h in dom) and \
           s.opposite(rel, key, dom, {a[key] for a in s.rel.get(rel, []) if a.get(key) in dom}): return True
        for h in dom:
            if sum(1 for a in s.rel.get(rel, []) if a.get(key) == h) > 1: return False
        for r, ch in s.changes.get(rel, []):
            if ch['add'] is None: continue
            v = ch['add'].get(key)
            if any(c['del'] is not None and c['del'].get(key) == v for rl, c in s.effects(r) if rl == rel): continue
            if any(neg and any(a == rel for _, a, _, _ in fs) and any(re.fullmatch(f'argument{key}', a) and ('=', v) in t for _, a, t, _ in fs)
                   for neg, fs in r.conds): continue
            return False
        return True


def sat(test, val, env):
    """Does a constant satisfy a value test, given the variables bound so far? Returns the new bindings, or None."""
    new = {}
    for op, o in test:
        w = env.get(o, new.get(o)) if isinstance(o, str) and isvar(o) else o
        if op == 'in':
            if val not in o: return None
        elif w is None:
            if op == '=': new[o] = val
            else: return None
        elif op == '=':
            if str(w) != str(val): return None
        elif op == '<>':
            if str(w) == str(val): return None
        elif op in OPS:
            try: a, b = float(val), float(w)
            except ValueError: return None
            if not {'>': a > b, '<': a < b, '>=': a >= b, '<=': a <= b}[op]: return None
    return new


class Goal:
    """One rule that gives a mark true, split into what is fixed and what can fail."""
    def __init__(s, W, rule, mark):
        s.W, s.rule, s.mark = W, rule, mark
        s.target = next(x for x, a, v, _ in rule.acts if a == mark)
        if any(neg for neg, _ in rule.conds): raise Gap('the goal tests that something is absent')
        s.way_mark = 'unmet-way' if mark == 'goal-met' else f'{mark}-unmet-way'
        s.known = {}                    # object variable -> how it is found: ('fixed', facts) or ('moves', relation variable, key)
        s.ways = [{}]                   # the choices of fixed objects (variable -> handle, and the values they bind)
        s.alternatives = False
        s.find()

    def attr_facts(s, x):
        return [f for f in s.rule.pos if f[0] == x and f[1] != 'type']

    def fixed_attr(s, a):
        return a not in s.W.attrs

    def candidates(s, x, env):
        """The initial objects that x can be, by the conditions that nothing changes and whose variables are bound."""
        out = []
        for h in s.W.handles(s.rule.objs[x]):
            if h in [v for k, v in env.items() if k in s.rule.objs and k != x and s.apart(x, k)]: continue
            e, ok = {}, True
            for f in s.attr_facts(x):
                if not s.fixed_attr(f[1]): continue
                if any(op != '=' and isinstance(o, str) and isvar(o) and o not in env and o not in e for op, o in f[2]): continue
                v = s.W.obj[h].get(f[1])
                n = sat(f[2], v, {**env, **e}) if v is not None else None
                if n is None: ok = False; break
                e.update(n)
            if not ok: continue
            for r, (rel, args) in s.rule.rels.items():
                if s.W.dynamic(rel): continue
                if x not in [bound(t) for t in args.values()]: continue
                full = {**env, x: h}
                if not any(all(sat(t, tup.get(n), full) is not None for n, t in args.items() if bound(t) in full or not isvar(bound(t) or 'c'))
                           for tup in s.W.rel.get(rel, [])): ok = False; break
            if ok: out.append({x: h, **e})
        return out

    def apart(s, x, y):
        """Do the conditions say that x and y are different objects (<> between them)?"""
        for f in s.rule.pos:
            if bound(f[2]) == x and ('<>', y) in f[2] or bound(f[2]) == y and ('<>', x) in f[2]: return True
        return False

    def dom(s, x):
        return sorted({w[x] for w in s.ways if x in w})

    def find(s):
        R = s.rule
        s.target_ways(s.target)
        todo = [x for x in R.objs if x not in s.known]
        while todo:
            done = None
            ready = [x for x in todo if all(o in s.known or o not in R.objs for f in R.pos if bound(f[2]) == x for op, o in f[2] if op != '=' and isinstance(o, str))]
            for x in ready:                             # an object that only one initial object can be
                if not s.constrained(x): continue
                c = [s.candidates(x, w) for w in s.ways]
                if all(len(k) == 1 for k in c):
                    s.ways = [{**w, **k[0]} for w, k in zip(s.ways, c)]
                    s.known[x] = ('fixed',)
                    done = x; break
            if done is None:                            # the other end of a relation that an object always has one of
                for r, (rel, args) in R.rels.items():
                    if not s.W.dynamic(rel) or len(args) < 2: continue
                    for k, t in args.items():
                        x = bound(t)
                        if x not in s.known: continue
                        for n, u in args.items():
                            y = bound(u)
                            if n != k and y in todo and s.known.get(x) and s.single(rel, k, x):
                                s.known[y] = ('moves', r, k)
                                done = y; break
                        if done: break
                    if done: break
            if done is None:                            # any object will do, as long as the relation is there (someone says so)
                for x in todo:
                    n = [r for r, (rel, a) in R.rels.items() if x in [bound(t) for t in a.values()]]
                    if len(n) == 1 and s.W.dynamic(R.rels[n[0]][0]) and not s.attr_facts(x) and not any(s.apart(x, y) or s.apart(y, x) for y in R.objs if y != x):
                        s.known[x], done = ('free',), x
                        break
            if done is None:                            # several objects can be it: the goal can be met in several ways
                still = lambda x: any(x in [bound(t) for t in a.values()] for rel, a in R.rels.values() if not s.W.dynamic(rel))
                moving = lambda x: any(x in [bound(t) for t in a.values()] for rel, a in R.rels.values() if s.W.dynamic(rel) and len(a) > 1)
                x = min(ready, key=lambda x: (moving(x) and not still(x), len(s.candidates(x, s.ways[0]))))
                n = []
                for w in s.ways:
                    for c in s.candidates(x, w): n.append({**w, **c})
                if not n: raise Gap(f'no object can be {x}')
                if len(n) > 5000: raise Gap('the goal can be met in too many ways')
                s.ways, s.known[x], s.alternatives, done = n, ('fixed',), True, x
            todo.remove(done)

    def target_ways(s, t):
        """Each object the mark is for starts one way."""
        c = s.candidates(t, {})
        if not c: raise Gap(f'no object can have ^{s.mark}')
        s.ways = c
        s.known[t] = ('fixed',)
        s.targets = len(c)

    def constrained(s, x):
        return bool([f for f in s.attr_facts(x) if s.fixed_attr(f[1])]) or len(s.W.handles(s.rule.objs[x])) == 1 or \
            any(x in [bound(t) for t in a.values()] and any(bound(t) in s.known for t in a.values()) for r, (rel, a) in s.rule.rels.items() if not s.W.dynamic(rel))

    def single(s, rel, key, x):
        if s.known[x][0] == 'moves': return False
        return s.W.total(rel, key, s.dom(x)) or s.partial(rel, key, x)

    def partial(s, rel, key, x):
        return s.W.one_at_most(rel, key, s.dom(x)) or s.W.grows(rel, key, s.dom(x))

    # ---- what can fail ----

    def tests(s):
        """[(label, lines)] one for each condition that can fail; the lines state the failure."""
        R, W, out = s.rule, s.W, []
        for f in R.pos:
            x, a, t, src = f
            if x not in R.objs or a == 'type' or s.known[x][0] != 'fixed' or s.fixed_attr(a): continue
            if not s.asked(t): continue
            if any(a not in W.obj[h] and a not in W.elaborated for h in s.dom(x)):     # no value until an operator gives one
                dom = s.wide(x)
                c = W.opposite(a, None, dom, {h for h in dom if a in W.obj[h]})
                if c is None: raise Gap(f'^{a} may have no value')
                if any(a not in W.obj[h] for h in s.dom(x)): out.append((a, [('rel', '<unmet>', c[0], {c[1]: x})]))
            if W.always(a, s.wide(x), s.one_value(t)): continue
            out.append((a.split('.')[-1], [('obj', x, a, s.fails(t))]))
        for r, (rel, args) in R.rels.items():
            if not W.dynamic(rel): continue
            keys = [k for k, t in args.items() if s.known.get(bound(t), ('',))[0] == 'fixed']
            k = next((k for k in keys if len(args) > 1 and W.total(rel, k, s.wide(bound(args[k])))), None)
            if k is None: out += s.absent(r, rel, keys, args)
            else:
                for n, t in args.items():
                    if n != k: out += s.other_end(r, rel, k, n, t, args)
        return out

    def asked(s, t):
        """The parts of a value test that ask something (all but the binding of a new variable)."""
        return [(op, o) for op, o in t if not (op == '=' and isvar(o) and not any(o in w for w in s.ways))]

    def fails(s, t):
        """The value test of the unmet case."""
        real = s.asked(t)
        if len(real) != 1: raise Gap('a value with more than one test')
        op, o = real[0]
        if op == '=': return f'<> {o}'
        if op == '<>': return o
        if op in OPS: return f'{OPS[op]} {o}'
        if op == 'in': return '{ ' + ' '.join(f'<> {v}' for v in o) + ' }'
        raise Gap(f'the test {op}')

    def wide(s, x):
        """The objects like x that the goal rules name: a relation is judged over all of them."""
        ty = {s.W.obj[h].get('type') for h in s.dom(x)}
        return sorted(set(s.dom(x)) | {h for h in s.W.named if s.W.obj[h].get('type') in ty})

    def one_value(s, u):
        """u with each variable that has the same value in every way replaced by that value."""
        out = []
        for op, o in u:
            vs = {w.get(o) for w in s.ways} if isinstance(o, str) and isvar(o) else {o}
            if isinstance(o, str) and isvar(o) and len(vs) == 1 and None not in vs: o = next(iter(vs))
            out.append((op, o))
        return out

    def end_tests(s, y):
        """What the goal asks of the object y at the moving end of a relation."""
        return [(f[1], f[2]) for f in s.attr_facts(y) if s.asked(f[2])]

    def other_end(s, r, rel, k, n, t, args):
        """The object at the other end of a relation that <x> always has: it is another one, or lacks what is asked of it."""
        x, y = bound(args[k]), bound(t)
        if y is None: return [(rel, [('rel', r, rel, {k: x, n: s.fails(t)})])]
        if s.known[y][0] == 'fixed': return [(rel, [('rel', r, rel, {k: x, n: f'<> {y}'})])]
        if s.known[y][1] != r: return []
        out, ends, ty = [], s.W.ends(rel, n), s.rule.objs[y]
        head = ('rel', r, rel, {k: x, n: y})
        if s.links(y):
            good = [h for h in s.good(n, rel, t) if h in ends]
            if not good: raise Gap(f'no object at the other end of ^{rel} will do')
            return [(rel, [head, ('obj', y, 'object-handle', '{ ' + ' '.join(f'<> {h}' for h in good) + ' }' if len(good) > 1 else f'<> {good[0]}')])]
        for a, u in s.end_tests(y):
            if ends and all(a in s.W.obj[h] for h in ends):
                out.append((a.split('.')[-1], [head, ('obj', y, a, s.fails(u))]))
                continue
            u = s.one_value(u)
            if not s.fixed_attr(a) or any(isinstance(o, str) and isvar(o) for _, o in u): raise Gap(f'^{a} of the object at the other end of ^{rel} may have no value')
            good = [h for h in ends if a in s.W.obj[h] and sat(u, s.W.obj[h][a], {}) is not None and ty in (None, s.W.obj[h].get('type'))]
            if not good: raise Gap(f'no object at the other end of ^{rel} has the ^{a} asked for')
            return [(rel, [head, ('obj', y, 'object-handle', '{ ' + ' '.join(f'<> {h}' for h in good) + f' }}' if len(good) > 1 else f'<> {good[0]}')])]
        if ty is not None and {s.W.obj[h].get('type') for h in ends} != {ty}:
            out.append((rel, [head, ('obj', y, 'type', f'<> {ty}')]))
        return out

    def good(s, n, rel, t):
        """The objects that the goal accepts as argument n of a relation."""
        y = bound(t)
        if y is None: return [h for h in s.W.obj if sat(s.one_value(t), h, {}) is not None]
        if s.known[y][0] == 'fixed': return s.dom(y)
        if s.known[y][0] == 'free': return list(s.W.obj)
        return [h for h in s.W.handles(s.rule.objs[y]) if s.linked(y, h) and all(a in s.W.obj[h] and sat(s.one_value(u), s.W.obj[h][a], {}) is not None for a, u in s.end_tests(y))]

    def links(s, y):
        """The relations that nothing changes between y, at the moving end of a relation, and other objects."""
        return [(rel, a) for rel, a in s.rule.rels.values() if not s.W.dynamic(rel) and y in [bound(t) for t in a.values()]]

    def linked(s, y, h):
        for rel, a in s.links(y):
            if any(bound(t) != y and s.known.get(bound(t), ('',))[0] != 'fixed' for t in a.values()): raise Gap(f'^{rel} between two objects that change')
            if s.targets > 1 or s.alternatives: raise Gap(f'^{rel} of the object at the other end of a relation, in a goal with alternatives')
            if not any(all((tup.get(n) == h) if bound(t) == y else tup.get(n) in s.dom(bound(t)) for n, t in a.items()) for tup in s.W.rel.get(rel, [])): return False
        return True

    def holds(s, rel, k, args, dom):
        """The objects of dom for which the goal's condition on this relation, with what it asks of the other end, holds at the start."""
        good = {n: set(s.good(n, rel, t)) for n, t in args.items() if n != k}
        return {tup[k] for tup in s.W.rel.get(rel, []) if tup.get(k) in dom and all(tup.get(n) in g for n, g in good.items())}

    def absent(s, r, rel, keys, args):
        """The relation may be absent: the opposite that the operators keep, or no-<relation>, which this pass adds."""
        for k in keys:
            x = bound(args[k]); dom = s.wide(x)
            c = s.W.opposite(rel, k, dom, s.holds(rel, k, args, dom), {n: s.good(n, rel, t) for n, t in args.items() if n != k})
            if c: return [(rel, [('rel', '<unmet>', c[0], {c[1]: x})])]
        for k in keys:      # an opposite of having the relation at all, and the other end when it is there
            x = bound(args[k]); dom = s.wide(x)
            if len(args) == 1 or not s.W.one_at_most(rel, k, dom): continue
            c = s.W.opposite(rel, k, dom, {t[k] for t in s.W.rel.get(rel, []) if t.get(k) in dom})
            if c: return [(rel, [('rel', '<unmet>', c[0], {c[1]: x})])] + [q for n, t in args.items() if n != k for q in s.other_end(r, rel, k, n, t, args)]
        ks = [k for k in sorted(args) if k in keys]
        if any(bound(t) is None or s.known[bound(t)][0] == 'moves' and s.end_tests(bound(t)) for t in args.values()): raise Gap(f'nothing says that an object has no ^{rel}')
        name = s.W.keep(rel, ks, {tuple(w[bound(args[k])] for k in ks) for w in s.ways}, s.ways[0][s.target])
        return [(rel, [('rel', '<unmet>', name, {i: bound(args[k]) for i, k in enumerate(ks, 1)} or {1: s.target})])]

    # ---- writing the rules ----

    def needed(s, lines, extra=()):
        """The fixed objects that a rule with these lines has to find."""
        R = s.rule
        used = {v for l in lines for v in re.findall(r'<[A-Za-z][\w*-]*>', str(l))} | set(extra)
        need = {s.target} | {x for x in R.objs if x in used and s.known[x][0] == 'fixed'}
        while True:      # objects that give a value the rule uses
            vals = {v for f in R.pos if f[0] in need and (f[0] in R.objs) for v in s.vars_of(f)} | used
            more = {f[0] for f in R.pos if f[0] in R.objs and s.known[f[0]][0] == 'fixed' and f[0] not in need and bound(f[2]) in vals and bound(f[2]) not in s.given(need)}
            if not more: break
            need |= more
        if s.alternatives: return need
        while not s.exact(need):     # objects found only by their relation to others
            more = [x for x in R.objs if s.known[x][0] == 'fixed' and x not in need]
            linked = [x for x in more if any({x} <= set(o := [bound(t) for t in a.values()]) and set(o) & need for r, (rel, a) in R.rels.items() if not s.W.dynamic(rel))]
            if not more: raise Gap('the objects of the goal cannot be told apart')
            need |= set(linked or more)
        return need

    def vars_of(s, f): return {o for op, o in f[2] if isinstance(o, str) and isvar(o)}

    def given(s, need): return {bound(f[2]) for f in s.rule.pos if f[0] in need and f[0] in s.rule.objs}

    def exact(s, need):
        """Do the fixed conditions on these objects alone find just the objects the goal is about?"""
        envs = [{}]
        for x in sorted(need, key=lambda x: (x != s.target, len(s.candidates(x, {})))):
            if x != s.target and len(envs) > 200: return False
            envs = [{**e, **c} for e in envs for c in s.candidates(x, e)]
        ok = {tuple(w[x] for x in sorted(need)) for w in s.ways}
        return {tuple(e[x] for x in sorted(need)) for e in envs} <= ok

    def rule_text(s, name, lines, need, rhs, note):
        R = s.rule
        first = re.search(r'(?m)^[ \t]*\(state [^)]*\)', R.text).group(0)
        w = next(bound(t) for x, a, t, _ in R.pos if a == 'world')
        first = re.sub(r'\s*\n\s*', ' ', first)
        member, wa = [], ['^anchored-world true'] if re.search(r'\^anchored-world true', R.lhs) else []
        for x, a, t, src in R.pos:
            if x == w and a == 'objects': wa.append(f'^objects {src}')
        objs = [x for x in R.objs if x in need]
        out = [first]
        sets = []
        for x, a, t, src in R.pos:
            if bound(t) in objs and (x in R.sets or x == w and a.startswith('objects.')):
                if x == w: wa.append(f'^{a} {bound(t)}')
                else: sets.append((x, f'^{a} {bound(t)}'))
        for x in objs:      # an object that the goal rule finds only as an argument of a relation
            if any(bound(t) == x for y, a, t, _ in R.pos if y in R.sets or y == w and a.startswith('objects.')): continue
            tys = {s.W.obj[h].get('type') for h in s.dom(x)}
            if any('rel' == l[0] and x in [str(v) for v in l[3].values()] for l in lines) and not s.attr_facts(x): continue
            if R.sets and None in R.sets | {None} and [q for q in R.sets if q]: sets.append((next(q for q in R.sets if q), f"^{next(iter(tys)) if len(tys) == 1 and s.W.typed else 'object'} {x}"))
            else: wa.append(f'^objects.object {x}')
        out.append(f'   ({w} ' + ' '.join(wa) + ')') if wa else None
        for x in dict.fromkeys(x for x, _ in sets): out.append(f'   ({x} ' + ' '.join(v for y, v in sets if y == x) + ')')
        used = ' '.join(str(l) for l in lines) + ' ' + rhs
        for x in objs:
            fs = [f for f in s.attr_facts(x) if s.fixed_attr(f[1]) or bound(f[2]) and bound(f[2]) in used and not any(bound(g[2]) == bound(f[2]) and s.fixed_attr(g[1]) and g[0] in need for g in R.pos)]
            if fs and not s.W.typed and R.objs[x]: fs = [(x, 'type', None, R.objs[x])] + fs
            if fs: out.append(f'   ({x} ' + ' '.join(f'^{f[1]} {f[3]}' for f in fs) + ')')
        for r, (rel, args) in R.rels.items():
            if s.W.dynamic(rel) or not {bound(t) for t in args.values()} <= need: continue
            src = {f[1]: f[3] for f in R.pos if f[0] == r}
            out += [f'   ({w} ^{rel} {r})', f'   ({r} ' + ' '.join(f'^argument{n} {src[f"argument{n}"]}' for n in sorted(args)) + ')']
        for l in lines:
            if l[0] == 'rel': out += [f'   ({w} ^{l[2]} {l[1]})', f'   ({l[1]} ' + ' '.join(f'^argument{n} {v}' for n, v in sorted(l[3].items())) + ')']
            else: out.append(f'   ({l[1]} ^{l[2]} {l[3]})')
        return (name, note, out, rhs)

    def rules(s):
        """The rules that give the mark false, as text."""
        T, name = s.tests(), s.rule.name
        false = f'   ({s.target} ^{s.mark} false)'
        if not T: return ''        # always met: a cell that is given
        if not s.alternatives:
            got = [s.rule_text(name, l, s.needed(l), false, f'^{s.mark} false, {lab}') for lab, l in T]
        else:
            got = s.some_fail(T, name, false) or s.each_way(T, name, false)
        return show(merge(got, s.W), name, s.mark)

    def some_fail(s, T, name, false):
        """k of n like objects are asked for: the goal fails when n - k + 1 of them do (all three of four are clear)."""
        R = s.rule
        xs = [x for x in R.objs if s.known[x] == ('fixed',) and x != s.target]
        if len(T) != len(xs) or any(sum(x in str(l) for x in xs) != 1 for _, l in T): return None
        if len({re.sub(r'<[A-Za-z][\w*-]*>', '<v>', str(l)) for _, l in T}) != 1: return None
        dom = sorted({w[x] for w in s.ways for x in xs})
        if {frozenset(w[x] for x in xs) for w in s.ways} != {frozenset(c) for c in itertools.combinations(dom, len(xs))}: return None
        m = len(dom) - len(xs) + 1
        if m > len(xs): return None
        pick = [next(p for p in T if x in str(p[1])) for x in xs[:m]]
        lines = []
        for j, (lab, l) in enumerate(pick):
            lines += [(q[0], f'<unmet-{j + 1}>') + q[2:] if q[0] == 'rel' and q[1] == '<unmet>' and m > 1 else q for q in l]
        need = {s.target} | set(xs[:m])
        return [s.rule_text(name, lines, need, false, f'^{s.mark} false: {m} of the {len(dom)} objects that can count do not' if m > 1 else f'^{s.mark} false, {pick[0][0]}')]

    def each_way(s, T, name, false):
        """The goal can be met in several ways, told apart by one object (a line): each way that has failed is marked, and the
        goal is unmet when all have."""
        R = s.rule
        xs = [x for x in R.objs if s.known[x] == ('fixed',) and x != s.target]
        used = [x for x in xs if any(x in str(l) for _, l in T)]
        parts = lambda w: frozenset(w[x] for x in used)
        way = next((x for x in xs if x not in used and len({w[x] for w in s.ways}) == len({parts(w) for w in s.ways}) ==
                    len({(w[x], parts(w)) for w in s.ways})), None)
        if way is None or s.targets > 1: raise Gap('the goal can be met in several ways that no one object tells apart')
        out, seen = [], set()
        for lab, l in T:
            sh = re.sub(r'<[A-Za-z][\w*-]*>', '<v>', str(l))
            if sh in seen: continue         # the same test of another of the objects that make up the way
            seen.add(sh)
            need = {s.target, way} | {x for x in used if x in str(l)}
            t = s.rule_text(name, l, need, f'   ({s.target} ^{s.way_mark} <way>)', f'^{s.way_mark}: {lab}')
            k = next((i for i, q in enumerate(t[2]) if q.startswith(f'   ({way} ')), None)
            if k is None: t[2].insert(next(i for i, q in enumerate(t[2]) if way in q) + 1, f'   ({way} ^object-handle <way>)')
            elif '^object-handle' not in t[2][k]: t[2][k] = t[2][k][:-1] + ' ^object-handle <way>)'
            else: raise Gap('the object that tells the ways apart')
            t[2][:] = [re.sub(r'\{ (<> <[\w-]+> )+(<[\w-]+>) \}', lambda m: m.group(2) if any(v not in ' '.join(t[2]).replace(m.group(0), '') for v in re.findall(r'<> (<[\w-]+>)', m.group(0))) else m.group(0), q) for q in t[2]]
            out.append(t)
        ways = sorted({w[way] for w in s.ways})
        t = s.rule_text(name, [], {s.target}, false, f'^{s.mark} false: no way to meet it is left')
        t[2].append(f'   ({s.target} ' + ' '.join(f'^{s.way_mark} {h}' for h in ways) + ')')
        s.W.marks.append((s.mark, f'{s.way_mark}'))
        return out + [t]


HV = re.compile(r'\^object-handle ([^\s(){}<>$]+)')


def merge(rules, W):
    """Rules that differ only in the handle of one object become one rule over those handles."""
    out, groups = [], {}
    for r in rules:
        name, note, lines, rhs = r
        text = '\n'.join(lines + ['-->', rhs])
        hs = HV.findall(text)
        key = None
        if len(hs) == 1:
            order = {}
            key = re.sub(r'<[A-Za-z][\w*-]*>', lambda m: order.setdefault(m.group(0), f'<v{len(order)}>'), HV.sub('^object-handle @', text))
        if key is None or key not in groups:
            e = [r, hs]
            out.append(e)
            if key is not None: groups[key] = e
        elif hs[0] not in groups[key][1]: groups[key][1].append(hs[0])
    done = []
    for (name, note, lines, rhs), hs in out:
        if len(hs) > 1 and len(HV.findall('\n'.join(lines))) == 1:
            h = hs[0]
            names = set(re.findall(r'<[A-Za-z][\w*-]*>', '\n'.join(lines + [rhs])))
            def short(m):
                v = m.group(0)
                u = v[:-len(h) - 2] + '>' if v.endswith(f'-{h}>') else v
                return u if u not in names and len(u) > 2 else v
            lines = [re.sub(r'<[A-Za-z][\w*-]*>', short, l) for l in lines]
            rhs = re.sub(r'<[A-Za-z][\w*-]*>', short, rhs)
            lines = [l.replace(f'^object-handle {h}', '^object-handle << ' + ' '.join(hs) + ' >>') for l in lines]
        done.append((name, note, lines, rhs))
    return done


def show(rules, name, mark):
    out, seen = '', {}
    for _, note, lines, rhs in rules:
        lab = 'unmet' if len(rules) == 1 else 'unmet*' + ('all-ways' if 'no way' in note else re.sub(r'[^\w-]', '', note.split()[-1]))
        seen[lab] = seen.get(lab, 0) + 1
        if seen[lab] > 1: lab += f'-{seen[lab]}'
        m = re.match(r'(\^[\w-]+)( false,|:) ([\w-]+)$', note)       # '^goal-met false, on' and '^unmet-way: color'
        if m: note = f"{m.group(1)} false: the goal's condition on ^{m.group(3)} fails" if m.group(2) == ' false,' else f"{m.group(1)}: a way to meet the goal whose condition on ^{m.group(3)} fails"
        out += f'\n\n## {note} (World-Conventions L8-032).\nsp {{{name}*{lab}\n' + '\n'.join(lines) + f'\n-->\n{rhs}\n}}'
    return out


# ---- the pass ----

def write(text, W, split):
    """Add the relations no-<rel> (World.keep) and the marks of ways (Goal.each_way) to the agent."""
    for rel, (keys, tuples, task, asked) in sorted(W.kept.items()):
        no, lines = f'no-{rel}', []
        for i, t in enumerate(sorted(tuples) or [], 1):
            args = ' '.join(f'^argument{k} {W.var[h]}' for k, h in enumerate(t, 1)) if t else f'^argument1 {W.var[task]}'
            lines += [f'   (<w> ^{no} <{no}-{i}>)', f'   (<{no}-{i}> {args})']
        out = []
        for pre, r in split(text):
            out.append(pre)
            if r is None: continue
            name = r.split('{', 1)[1].split()[0]
            if name == W.init.name:
                k = r.rfind('\n   (log ') if '\n   (log ' in r else r.rfind('\n}')
                r = r[:k] + '\n' + '\n'.join(lines) + r[k:]
            if '^copy-relation' in r or re.fullmatch(r'[^*]+\*elaborate\*problem-space', name):
                r = re.sub(r'(\(<\w+> \^name [\w-]+)', rf'\1 ^copy-relation {no}', r.partition('-->')[2], count=1).join([r.partition('-->')[0] + '-->', ''])
            out.append(r)
            for rule, ch in W.changes.get(rel, []):
                if rule.name != name: continue
                w = next(bound(t) for x, a, t, _ in rule.pos if a == 'world')
                if ch['del'] is not None:
                    lhs = r.partition('-->')[0].rstrip()
                    args = ' '.join(f"^argument{i} {ch['del'][k]}" for i, k in enumerate(keys, 1))
                    for lines in W.gives_back(rule, ch, rel, keys, asked):
                        n = sum(q.count(f'sp {{{name}*{no}-again') for q in out)
                        out.append(f'\n\n## ... and objects of the goal are again without ^{rel}: ^{no} (World-Conventions L8-032, L11-003).\n' +
                                   lhs.replace(name, f'{name}*{no}-again' + (f'-{n + 1}' if n else ''), 1) + '\n' + '\n'.join(lines) +
                                   f'\n-->\n   ({w} ^{no} <{no}>)\n   (<{no}> {args})\n}}')
                if ch['add'] is None: continue
                args = ' '.join(f"^argument{i} {ch['add'][k]}" for i, k in enumerate(keys, 1))
                n = sum(len(re.findall(rf'sp {{{re.escape(name)}\*{no}(?:-\d+)?\n', q)) for q in out)      # an operator can add two (a swap)
                lhs = r.partition('-->')[0].rstrip().replace(name, f'{name}*{no}' + (f'-{n + 1}' if n else ''), 1)
                out.append(f'\n\n## ... and it no longer has none: ^{no} (World-Conventions L8-032, L11-003).\n' + lhs +
                           f'\n   ({w} ^{no} <{no}>)' + (f'\n   (<{no}> {args})' if args else '') + f'\n-->\n   ({w} ^{no} <{no}> -)\n}}')
        text = ''.join(out)
    for mark, way in W.marks:
        text = text.replace(f'^dont-copy-object-attribute {mark}', f'^dont-copy-object-attribute {mark} ^dont-copy-object-attribute {way}')
    return text


def apply(text, split):
    """Add the rules that give each goal mark false. split is convpass.split_rules. A mark that already has such a rule, or
    that no desired of the agent uses, is left as it is."""
    parts = [(p, Rule(r) if r else None) for p, r in split(text)]
    rs = [r for _, r in parts if r]
    marks = set(re.findall(r'\^dont-copy-object-attribute ([\w-]+)', text))
    gives = [(r, a, v) for r in rs if '*apply*' not in r.name for x, a, v, rem in r.acts if a in marks and x in r.objs and v in ('true', 'false')]
    done = {a for _, a, v in gives if v == 'false'}
    wanted = {a for r in rs if '*apply*' in r.name for x, a, v, rem in r.acts if v == 'true' and re.search(r'-o>$', x)}
    todo = [(r, a) for r, a, v in gives if v == 'true' and a not in done and (a in wanted or a == 'goal-met')]
    if not todo: return text
    W = World(rs)
    goals = []
    for r, a in todo:
        try: goals.append((r, a, Goal(W, r, a)))
        except Gap as e: raise Gap(f'{r.name}: {e}')
    for _, _, g in goals:
        if not g.alternatives: W.named |= {h for x, k in g.known.items() if k[0] == 'fixed' for w in g.ways for h in [w[x]]}
    new = {}
    for r, a, g in goals:
        try: new[r.name] = g.rules()
        except Gap as e: raise Gap(f'{r.name}: {e}')
    return write(''.join(p + (r.text + new.get(r.name, '') if r else '') for p, r in parts), W, split)


if __name__ == '__main__':
    import sys, convpass
    for f in sys.argv[1:]:
        text = open(f).read()
        try: new = apply(text, convpass.split_rules)
        except Gap as e: print('GAP', f.split('/')[-1], e); continue
        if '-w' in sys.argv: open(f, 'w').write(new)
        old = {r.split()[1] for _, r in convpass.split_rules(text) if r}
        for _, r in convpass.split_rules(new):
            if r and r.split()[1] not in old: print(r)
