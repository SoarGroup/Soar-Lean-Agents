"""Datamap ownership: each project's datamap (<project>.vsa.json) holds only the edges owned by that project and the ones below
it, so an edge owned too high is missing from a lower project's datamap even though the merged check (dmcheck.py) passes.
Usage: python3 dmowner.py LIBDIR          check: the rules of each project against the edges owned by it and the projects below
       python3 dmowner.py LIBDIR --fix    recompute every edge's owner as the lowest project whose rules use it (edges no rule
                                          uses keep their owner), then run: python3 datamaps.py LIBDIR --assemble
Added 4 Dec 2026 (v2.50): the load-order change left agent-world edges owned by selection-world (agent-world.vsa.json had no ^world)."""
import sys, os, json, tempfile, shutil, importlib
lib = os.path.abspath(sys.argv[1]); fix = '--fix' in sys.argv
sys.path.insert(0, os.path.join(lib, 'tools')); import dmcheck
ALL = list(dmcheck.LAYERS)
path = os.path.join(lib, 'datamaps', 'library-datamap.json'); full = json.load(open(path))
V = {v['id']: v for v in full['vertices']}

def misses(li):
    tmp = tempfile.mkdtemp(); os.makedirs(os.path.join(tmp, 'datamaps'))
    for p in ALL[:li+1]: os.symlink(os.path.join(lib, p), os.path.join(tmp, p))
    d = json.loads(json.dumps(full))
    for v in d['vertices']:
        if 'outEdges' in v: v['outEdges'] = [e for e in v['outEdges'] if e.get('layer') is None or e['layer'] <= li]
    json.dump(d, open(os.path.join(tmp, 'datamaps', 'library-datamap.json'), 'w'))
    importlib.reload(dmcheck); dmcheck.LAYERS = ALL[:li+1]
    _, Vt, miss, _, _, _, _ = dmcheck.run(tmp, False); shutil.rmtree(tmp)
    return miss, Vt, d['rootId']

if fix:
    orig = {(v['id'], i): e.get('layer') for v in full['vertices'] for i, e in enumerate(v.get('outEdges', []))}
    for v in full['vertices']:
        for e in v.get('outEdges', []):
            if e.get('layer') is not None: e['layer'] = 99
    for li in range(len(ALL)):
        for _ in range(20):
            miss, _, _ = misses(li); n = 0
            for (ps, name), m in miss.items():
                for p in ps:
                    for e in V[p].get('outEdges', []):
                        if e['name'] == name and e.get('layer') is not None and e['layer'] > li: e['layer'] = li; n += 1
            if not n: break
    changed = 0
    for v in full['vertices']:
        for i, e in enumerate(v.get('outEdges', [])):
            if e.get('layer') == 99: e['layer'] = orig[(v['id'], i)]
            elif e.get('layer') != orig[(v['id'], i)]: changed += 1
    json.dump(full, open(path, 'w'), indent=0); print(changed, 'edges changed owner')
bad = 0
for li in range(len(ALL)):
    miss, Vt, root = misses(li); bad += len(miss)
    print(f'{ALL[li]}: {len(miss)} attributes its rules use are not in its datamap')
    for (ps, n), m in sorted(miss.items(), key=lambda x: x[0][1])[:20]:
        print('   ', ', '.join(sorted(dmcheck.where(Vt, root, p) for p in ps))[:80], '^' + n, sorted(m['rules'])[:1])
sys.exit(1 if bad else 0)
