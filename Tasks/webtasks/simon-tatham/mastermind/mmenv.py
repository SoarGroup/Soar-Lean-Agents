"""mmenv.py: the Mastermind environment for the guesser agents (30 November 2026).

usage: python3 mmenv.py LOAD.soar [--seeds 1-3 | --all] [--cap 5000] [--max-guesses 10] [--chunk never|only|always]
                        [--reference consistent|split] [--trace] [--json OUT.jsonl]

The environment holds the secret code (4 pegs, 6 colours: red orange yellow green blue purple) and the agent never
sees it. Seed k draws the secret with random.Random(k); --all plays every one of the 1,296 codes. All games of a run
use one agent, with init-soar between games (learned rules kept, as in wsgame.py).

Output-link commands accepted (both are marked ^status complete when read):
  world agents (library default output map, World-Conventions L10-018):
      (<ol> ^perform-action <c>) (<c> ^name guess ^argument1 red-red-orange-orange)
  standard Soar agents (Soar-Conventions L2-014):
      (<ol> ^guess <c>) (<c> ^peg1 red ^peg2 red ^peg3 orange ^peg4 orange)
Input-link, written in the same input phase as the completion:
  ^feedback <f> per guess, kept for the whole game: ^number n ^code <code> ^peg1..^peg4 <colour> ^black b ^white w
  ^guesses n, ^game-over false|true, ^result none|solved|lost
The game ends when a guess scores 4 black (solved) or after --max-guesses guesses (lost). An illegal command
(unknown colour, wrong length) ends the game as 'illegal'. The agent is expected to halt after game-over
(Soar-Conventions L3-093); the run is stopped 50 decisions later if it does not.

--reference checks each game's guesses against the Python strategy (strategies.py): 'consistent' must match guess for
guess; 'split' must have every guess consistent with the feedback so far and of maximal part count.
"""
import argparse, json, os, random, re, sys, time
import soar_sml as S

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strategies as R

COLOURS = R.COLOURS


def decisions(a):
    m = re.search(r'(\d+) decisions', a.ExecuteCommandLine('stats'))
    return int(m.group(1)) if m else 0


def game_stats(a):
    """Production firings, working-memory changes and working-memory size (mean, maximum) since init-soar."""
    st = a.ExecuteCommandLine('stats')
    num = lambda pat: float(re.search(pat, st).group(1))
    return dict(firings=int(num(r'(\d+) production firings')), wme_changes=int(num(r'(\d+) wme changes')),
                wm_mean=round(num(r'WM size: \d+ current, ([\d.]+) mean'), 1),
                wm_max=int(num(r'WM size: \d+ current, [\d.]+ mean, (\d+) maximum')))


def read_command(c):
    """Return the code (tuple of colour names) of an output command, or None if it is not a guess."""
    name = c.GetCommandName()
    if name == 'perform-action' and c.GetParameterValue('name') == 'guess':
        code = c.GetParameterValue('argument1') or ''
        return tuple(code.split('-'))
    if name == 'guess':
        return tuple(c.GetParameterValue(f'peg{i}') for i in range(1, 5))
    return None


def play(a, secret, o, game_no):
    il = a.GetInputLink()
    over = a.CreateStringWME(il, 'game-over', 'false')
    res = a.CreateStringWME(il, 'result', 'none')
    ng = a.CreateIntWME(il, 'guesses', 0)
    a.Commit()
    guesses, result, after, fbs = [], None, None, []
    d0 = decisions(a); t0 = time.time()
    for step in range(o.cap):
        a.RunSelf(1)
        for i in range(a.GetNumberCommands()):
            c = a.GetCommand(i)
            if c.GetParameterValue('status') is not None:
                continue
            code = read_command(c)
            c.AddStatusComplete()
            if code is None or result:
                continue
            if len(code) != 4 or any(x not in COLOURS for x in code):
                result = 'illegal'; guesses.append(('-'.join(map(str, code)), None, None)); continue
            g = tuple(COLOURS.index(x) for x in code)
            b, w = R.score(secret, g)
            guesses.append(('-'.join(code), b, w))
            f = a.CreateIdWME(il, 'feedback'); fbs.append(f)
            a.CreateIntWME(f, 'number', len(guesses))
            a.CreateStringWME(f, 'code', '-'.join(code))
            for j, x in enumerate(code, 1):
                a.CreateStringWME(f, f'peg{j}', x)
            a.CreateIntWME(f, 'black', b); a.CreateIntWME(f, 'white', w)
            a.Update(ng, len(guesses))
            if b == 4:
                result = 'solved'
            elif len(guesses) >= o.max_guesses:
                result = 'lost'
            if result:
                a.Update(over, 'true'); a.Update(res, result)
        a.Commit(); a.ClearOutputLinkChanges()
        if a.GetRunState() == S.sml_RUNSTATE_HALTED:
            break
        if result and after is None:
            after = step
        if after is not None and step - after > 50:
            break
    halted = a.GetRunState() == S.sml_RUNSTATE_HALTED
    d1 = decisions(a)
    gs = game_stats(a)
    for wme in fbs + [over, res, ng]:
        a.DestroyWME(wme)
    a.Commit()
    return dict(game=game_no, secret='-'.join(COLOURS[x] for x in secret), result=result or 'cap', halted=halted,
                guesses=guesses, n_guesses=len(guesses), decisions=d1 - d0 if game_no == 0 else d1,
                wall_s=round(time.time() - t0, 3), **gs)


def check_reference(game, secret, kind):
    """None if the game's guesses agree with the Python strategy, else a message."""
    seq = [tuple(COLOURS.index(x) for x in g.split('-')) for g, b, w in game['guesses']]
    if kind == 'consistent':
        ref = R.play_consistent(secret)
        return None if seq == ref else f'reference {ref} vs agent {seq}'
    hist = []
    for k, g in enumerate(seq):
        if k == 0:
            if g != R.FIRST:
                return f'first guess {g}'
        else:
            cands = R.consistent(hist)
            if g not in cands:
                return f'guess {k + 1} {g} not consistent'
            if k >= R.SCORE_FROM:
                parts = {x: R.parts(x, cands) for x in cands}
                if parts[g] != max(parts.values()):
                    return f'guess {k + 1} {g} has {parts[g]} parts, best {max(parts.values())}'
        hist.append((g, R.score(secret, g)))
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('load')
    ap.add_argument('--seeds', default='1-3'); ap.add_argument('--all', action='store_true')
    ap.add_argument('--cap', type=int, default=5000); ap.add_argument('--max-guesses', type=int, default=10)
    ap.add_argument('--chunk', default=None); ap.add_argument('--reference', default=None)
    ap.add_argument('--trace', action='store_true'); ap.add_argument('--json', default=None)
    o = ap.parse_args()
    load = os.path.abspath(o.load)
    if o.all:
        secrets = list(R.ALL)
    else:
        lo, hi = map(int, o.seeds.split('-'))
        secrets = [random.Random(k).choice(R.ALL) for k in range(lo, hi + 1)]
    k = S.Kernel.CreateKernelInNewThread()
    a = k.CreateAgent('mastermind')
    out = []
    a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda mid, ud, ag, msg: out.append(msg), None)
    cwd = os.getcwd(); os.chdir(os.path.dirname(load))
    src = a.ExecuteCommandLine('source ' + os.path.basename(load))
    os.chdir(cwd)
    if 'productions sourced' not in src:
        print(src[-2000:]); sys.exit(1)
    productions = int(re.search(r'(\d+) productions \(', a.ExecuteCommandLine('stats')).group(1))
    if o.chunk:
        a.ExecuteCommandLine('chunk ' + o.chunk)
    a.ExecuteCommandLine('srand 1')
    a.ExecuteCommandLine('trace 0' if not o.trace else 'trace 1')
    games, bad = [], 0
    jf = open(o.json, 'w') if o.json else None
    for n, secret in enumerate(secrets):
        if n:
            a.ExecuteCommandLine('init-soar')
        out.clear()
        g = play(a, secret, o, n)
        if o.reference:
            msg = check_reference(g, secret, o.reference)
            g['reference'] = msg or 'agrees'
            bad += msg is not None
        games.append(g)
        if jf:
            jf.write(json.dumps(g) + '\n'); jf.flush()
        if o.trace or not o.all:
            print(json.dumps(g), flush=True)
            if o.trace:
                print(''.join(out)[-4000:])
    chunks = re.search(r'(\d+) chunks', a.ExecuteCommandLine('stats'))
    solved = [g for g in games if g['result'] == 'solved' and g['halted']]
    ng = [g['n_guesses'] for g in solved]
    summ = dict(load=o.load, games=len(games), solved_and_halted=len(solved),
                mean_guesses=round(sum(ng) / len(ng), 3) if ng else None, worst=max(ng) if ng else None,
                distribution={str(x): ng.count(x) for x in sorted(set(ng))},
                productions=productions,
                mean_decisions=round(sum(g['decisions'] for g in games) / len(games), 1),
                mean_firings=round(sum(g['firings'] for g in games) / len(games), 1),
                mean_wme_changes=round(sum(g['wme_changes'] for g in games) / len(games), 1),
                mean_wm_size=round(sum(g['wm_mean'] for g in games) / len(games), 1),
                max_wm_size=max(g['wm_max'] for g in games),
                max_decisions=max(g['decisions'] for g in games),
                wall_s=round(sum(g['wall_s'] for g in games), 1),
                chunks=int(chunks.group(1)) if chunks else None,
                reference_disagreements=bad if o.reference else None)
    print(json.dumps(summ), flush=True)
    if jf:
        jf.write(json.dumps(dict(summary=summ)) + '\n'); jf.close()
    k.DestroyAgent(a); k.Shutdown()


if __name__ == '__main__':
    main()
