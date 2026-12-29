"""Check in a running agent that every goal has a value (World-Conventions L8-032, L6-020; goal_pass.py writes the rules).

  python3 check_goal_values.py [--cap N] [--seed N] [--learn] LOADER.soar ...

Runs each agent decision by decision (every command is reported complete, as run_agent.py does), and after each decision looks
at every world, the real one and those of look-ahead: each object that a desired names has exactly one value, true or false, of
the mark the desired asks for, and no object has two. It also checks that the top state marks each desired either achieved or
unachieved. Prints one line per agent; the exit status is 1 when an agent has a fault, or never had an unmet goal to check.
Needs the soar_sml module (see run_agent.py)."""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soar_sml as S
import run_agent


def wmes(a, pattern):
    """The working memory elements that match, as (identifier, attribute, value)."""
    return re.findall(r'\(\d+: (\S+) \^(\S+) (\|[^|]*\||[^\s)]+)', a.ExecuteCommandLine(f'print --exact --internal {pattern}'))


def marks(rules):
    """{(object handle, mark)} that the desireds of the initialize rule ask to be true."""
    text = open(rules).read()
    declared = set(re.findall(r'\^dont-copy-object-attribute ([\w-]+)', text))
    return {(m.group(1), a) for m in re.finditer(r'\(<[^>\s]+> \^object-handle ([^\s()<>^]+)((?: \^[\w-]+ [^\s()^]+)+)\)', text)
            for a, v in re.findall(r'\^([\w-]+) (\S+)', m.group(2)) if v == 'true' and a in declared}


def check(loader, cap, seed, learn):
    d, f = os.path.split(os.path.abspath(loader))
    rules = os.path.join(d, re.search(r'(?m)^source (\S+-rules\S*\.soar)', open(loader).read()).group(1))
    want = marks(rules)
    k = S.Kernel.CreateKernelInNewThread(0); a = k.CreateAgent('a'); out = []
    a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda mid, ud, ag, msg: out.append(msg), None)
    run_agent.load(a, d, f, None)
    a.ExecuteCommandLine('watch 0'); a.ExecuteCommandLine(f'srand {seed}')
    a.ExecuteCommandLine('chunk ' + ('always' if learn else 'never'))
    faults, count, end = {}, {'true': 0, 'false': 0}, 'cap'
    for step in range(1, cap + 1):
        a.RunSelf(1)
        for i in range(a.GetNumberCommands()):
            c = a.GetCommand(i)
            if c.GetParameterValue('status') is None: c.AddStatusComplete()
        a.Commit(); a.ClearOutputLinkChanges()
        have = {}
        for m in {m for _, m in want}:
            for o, _, v in wmes(a, f'(* ^{m} *)'): have.setdefault((o, m), set()).add(v)
        for (o, m), v in have.items():
            if len(v) > 1: faults.setdefault(f'{m} has {" and ".join(sorted(v))}', step)
        members = {v for _, _, v in wmes(a, '(* ^object *)')} & {v for w, _, o in wmes(a, '(* ^objects *)')
                   if a.ExecuteCommandLine(f'print --exact --internal ({w} ^anchored-world true)').strip() for _, _, v in wmes(a, f'({o} ^object *)')}
        for h, m in want:
            for o, _, _ in wmes(a, f'(* ^object-handle {h})'):
                if o not in members: continue
                v = have.get((o, m))
                if not v: faults.setdefault(f'{h} has no {m}', step)
                else: count[next(iter(v))] += 1
        ds = wmes(a, '(s1 ^desireds *)')
        for _, _, i in ds:
            got = {x: [v for _, _, v in wmes(a, f'({i} ^{x} *)')] for x in ('desired', 'achieved', 'unachieved')}
            if wmes(a, '(s1 ^world *)') and sorted(got['achieved'] + got['unachieved']) != sorted(got['desired']): faults.setdefault('a desired is not marked achieved or unachieved, or both', step)
        if a.GetRunState() == S.sml_RUNSTATE_HALTED: end = 'halted'; break
        if a.ExecuteCommandLine('print --exact (s1 ^success *)').strip(): end = 'success'; break
        if a.ExecuteCommandLine('print --exact (s1 ^failure *)').strip(): end = 'failure'; break
    k.Shutdown()
    if want and not count['false']: faults['no unmet goal was seen'] = step
    text = '; '.join(f'{x} (decision {n})' for x, n in faults.items()) or 'ok'
    print(f"{'FAULT' if faults else 'ok   '} {f}: {len(want)} goals, values true {count['true']} false {count['false']}, {end} at {step}" + (f': {text}' if faults else ''), flush=True)
    return not faults


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('loader', nargs='+'); p.add_argument('--cap', type=int, default=300); p.add_argument('--seed', type=int, default=1)
    p.add_argument('--learn', action='store_true')
    q = p.parse_args(); here = os.getcwd(); ok = True
    for l in q.loader:
        os.chdir(here); ok = check(l, q.cap, q.seed, q.learn) and ok
    sys.exit(not ok)
