"""List every state attribute that the library's rules test or make (World-Conventions L6-004). An operator attribute is copied
onto the operator's substate, so a task or environment operator must not use one of these names for something else.
State attributes are the attributes of a rule's (state <s>) and of the states it reaches by ^superstate, ^top-state,
^external-top-state and the like. A name that the library's rules also use on operators is listed separately: an operator may
have it, with the library's meaning. Names that a rule matches only with a variable are not seen.
Usage: python3 state_attributes.py LIBDIR [--check]
Writes LIBDIR/state-attributes.md; --check only reports whether that file is up to date (exit code 1 when it is not)."""
import os, sys, collections
from dmcheck import rules, clauses, values

LINKS = {'superstate', 'top-state', 'external-top-state', 'original-superstate'}

def collect(lib):
    state = collections.defaultdict(set); oper = set()
    for _, layer, _, _, text in rules(lib):
        C = list(clauses(text)); S = {v for _, v, isstate, _ in C if isstate}; O = set()
        while True:
            n = len(S) + len(O)
            for _, var, _, items in C:
                for path, vals, _ in items:
                    parts = path.split('.'); at = 's' if var in S else 'o' if var in O else None
                    for i, a in enumerate(parts):
                        if at == 's' and not a.startswith('<'): state[a].add(layer)
                        if at == 'o' and not a.startswith('<'): oper.add(a)
                        at = ('s' if a in LINKS else 'o' if a == 'operator' else None) if at == 's' else None
                    if at:
                        for v in values(vals)[0][:2 if at == 'o' else 1]: (S if at == 's' else O).add(v)
            if len(S) + len(O) == n: break
    return state, oper

def table(names, state):
    return ''.join(f'| `^{a}` | {", ".join(sorted(state[a]))} |\n' for a in sorted(names))

def text(lib):
    state, oper = collect(lib); both = {a for a in state if a in oper}; only = set(state) - both
    return f'''# State attributes that the library uses

Written by `tools/state_attributes.py` from the rules of this library; do not edit it by hand. World-Conventions L6-004: every
attribute of an operator is copied onto the operator's substate, so an operator must not have an attribute with one of
these names. Run the script again for each release.

## Names an operator must not use ({len(only)})

| State attribute | Projects whose rules use it |
|---|---|
{table(only, state)}
## Names the library also uses on operators ({len(both)})

An operator may have these, with the meaning the library gives them.

| Attribute | Projects whose rules use it on a state |
|---|---|
{table(both, state)}'''

if __name__ == '__main__':
    lib = sys.argv[1]; path = os.path.join(lib, 'state-attributes.md'); new = text(lib)
    if '--check' in sys.argv:
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        print('up to date' if old == new else 'state-attributes.md is out of date: run the script without --check'); sys.exit(old != new)
    open(path, 'w', encoding='utf-8').write(new); print(path)
