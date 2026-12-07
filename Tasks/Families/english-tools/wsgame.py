"""wsgame.py: play a WorldSpec game agent against an opponent that the environment plays (30 November 2026).

usage: python3 wsgame.py DIR LOAD.soar SPEC.py WORLD [--seeds 1-3] [--games 10] [--cap 3000] [--chunk only]

The agent's operators are the description's ordinary operators; the opponent's are those with player 'opponent'. This
environment keeps the game in the WorldSpec semantics (worldspec_py.py, from WG, default Tasks/webtasks/tools, its shared copy):
it applies each agent action (an illegal one ends the game), then makes a random legal opponent move and reports it on
the input-link (^turn agent, ^opponent-moves N, ^opponent-move with ^name, ^argument1.., ^number N). A game ends when the
goal holds (the agent wins), a losing condition holds (the opponent wins), or the side to move has no legal move (draw).
The games of one seed run in one agent, with init-soar between them (learned rules kept). Prints one JSON line per seed.
"""
import argparse, json, os, random, re, sys, time
import soar_sml as S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dir'); ap.add_argument('load'); ap.add_argument('spec'); ap.add_argument('world')
    ap.add_argument('--seeds', default='1-3'); ap.add_argument('--games', type=int, default=10)
    ap.add_argument('--cap', type=int, default=3000); ap.add_argument('--chunk', default=None)
    o = ap.parse_args(); o.dir = os.path.abspath(o.dir)
    wg = os.environ.get('WG') or os.path.join(o.dir, '..', '..', '..', '..', 'webtasks', 'tools')
    sys.path.insert(0, wg)
    import worldspec_py as W
    os.chdir(o.dir)
    t = W.load_task(o.spec)
    st0 = W.initial(t, open(o.world).read())
    opp = {op['name'] for op in t['ops'] if op.get('player') == 'opponent'}
    lo, hi = map(int, o.seeds.split('-'))
    k = S.Kernel.CreateKernelInNewThread()
    for seed in range(lo, hi + 1):
        rng = random.Random(seed)
        a = k.CreateAgent(f'g{seed}'); out = []
        a.RegisterForPrintEvent(S.smlEVENT_PRINT, lambda mid, ud, ag, msg: out.append(msg), None)
        src = a.ExecuteCommandLine('source ' + o.load)
        if o.chunk: a.ExecuteCommandLine('chunk ' + o.chunk)
        a.ExecuteCommandLine(f'srand {seed}')
        games = []
        for g in range(o.games):
            if g: a.ExecuteCommandLine('init-soar')
            a.ExecuteCommandLine('trace 0')
            il = a.GetInputLink()
            turn = a.CreateStringWME(il, 'turn', 'agent'); cnt = a.CreateIntWME(il, 'opponent-moves', 0); om = None
            a.Commit()
            st, log, result, n_opp, t0 = st0, [], None, 0, time.time()
            d0 = int(re.search(r'(\d+) decisions', a.ExecuteCommandLine('stats')).group(1))
            after = None
            for step in range(o.cap):
                a.RunSelf(1)
                for i in range(a.GetNumberCommands()):
                    c = a.GetCommand(i)
                    if c.GetParameterValue('status') is not None: continue
                    name = c.GetParameterValue('name') or c.GetCommandName()
                    args = []
                    for j in range(1, 6):
                        x = c.GetParameterValue(f'argument{j}')
                        if x is None: break
                        args.append(x)
                    c.AddStatusComplete()
                    if result: continue
                    try:
                        st = W.apply_op(t, st, name, args); log.append(f'agent {name} ' + ' '.join(args))
                    except ValueError as e:
                        log.append(f'agent {name} ' + ' '.join(args) + '  ILLEGAL'); result = 'illegal agent move'; continue
                    if W.goal_met(t, st): result = 'win'; continue
                    if W.failed(t, st): result = 'loss'; continue
                    moves = [(n, xs) for n, xs in W.legal_moves(t, st) if n in opp]
                    if not moves: result = 'draw'; continue
                    n, xs = rng.choice(moves); st = W.apply_op(t, st, n, xs); n_opp += 1
                    log.append(f'opponent {n} ' + ' '.join(xs))
                    if om: a.DestroyWME(om)
                    om = a.CreateIdWME(il, 'opponent-move'); a.CreateStringWME(om, 'name', n)
                    for j, x in enumerate(xs, 1): a.CreateStringWME(om, f'argument{j}', x)
                    a.CreateIntWME(om, 'number', n_opp); a.Update(cnt, n_opp)
                    if W.failed(t, st): result = 'loss'
                    elif not [m for m in W.legal_moves(t, st) if m[0] not in opp]: result = 'draw'
                a.Commit(); a.ClearOutputLinkChanges()
                if a.GetRunState() == S.sml_RUNSTATE_HALTED: break
                if result and after is None: after = step
                if after is not None and step - after > 30: break   # time for the agent to see the end
            d1 = int(re.search(r'(\d+) decisions', a.ExecuteCommandLine('stats')).group(1))
            for w in (turn, cnt, om):
                if w: a.DestroyWME(w)
            a.Commit()
            games.append(dict(result=result or 'cap', moves=log, decisions=d1 - d0 if g == 0 else d1,
                              wall_s=round(time.time() - t0, 3)))
        chunks = re.search(r'(\d+) chunks', a.ExecuteCommandLine('stats'))
        print(json.dumps(dict(seed=seed, load_ok='productions sourced' in src, chunks=int(chunks.group(1)) if chunks else None,
                              games=games)), flush=True)
        k.DestroyAgent(a)
    k.Shutdown()


main()
