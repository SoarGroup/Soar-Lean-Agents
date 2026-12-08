"""batch_settings.py ROOT KIND OUT.jsonl [--only fam,...] [--all]
Every variant in ROOT/list.txt under three learning settings: chunk never (1 episode), chunk only and chunk always
(2 episodes: run, init-soar, run again), seeds 1-3, through run2.py --chunk. KIND = original | world-lean | ...
Caps and time limits from ROOT/caps.json; a 3 GB memory limit per run. Settings listed
under a variant's skip_settings are reported as skipped, unless --all is given (comprehensive regression runs). Used for
the English-derived agents (run2.py, which has the world-convention end test since 7 Dec 2026)."""
import sys, os, json, subprocess, resource, concurrent.futures as cf
root, kind, outp = sys.argv[1:4]
only = sys.argv[sys.argv.index('--only')+1].split(',') if '--only' in sys.argv else None
ALL = '--all' in sys.argv   # comprehensive runs: also the settings listed under skip_settings
L = [l.split() for l in open(os.path.join(root, os.environ.get('LIST', 'list.txt'))) if l.strip()]
if only: L = [x for x in L if x[0] in only or x[1] in only]
C = json.load(open(os.path.join(root, os.environ.get('CAPS', 'caps.json'))))
def skipped(v, ch): return not ALL and ch in C['variants'].get(v, {}).get('skip_settings', [])
def caps(v):
    x = C['variants'].get(v, {})
    return x.get('cap', C['default_cap']), x.get('time_limit_s', C['default_time_limit_s'])
RUN2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run2.py')
jobs = [(f, v, ch, C['variants'].get(v, {}).get('episodes', ep)) for f, v in L for ch, ep in (('never', 1), ('only', 2), ('always', 2))]   # episodes from caps (30 Nov 2026), as the families' batch_settings.py
def lim(): resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
def go(j):
    f, v, ch, ep = j; d = os.path.join(root, f, kind, v); cap, tl = caps(v)
    base = dict(family=f, variant=v, setting=ch, cap=cap)
    if skipped(v, ch): return dict(base, skipped='skip_settings in caps.json')
    if not os.path.isdir(d): return dict(base, error='missing')
    try:
        r = subprocess.run([sys.executable, RUN2, d, v + '.soar', '--seeds', '1-3', '--episodes', str(ep), '--cap', str(cap), '--chunk', ch],
                           capture_output=True, text=True, timeout=tl, preexec_fn=lim)
        seeds = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
        return dict(base, seeds=seeds, rc=r.returncode, stderr=r.stderr[-300:])
    except subprocess.TimeoutExpired: return dict(base, error=f'timeout ({tl} s)')
with cf.ThreadPoolExecutor(int(os.environ.get('J', 2))) as ex, open(outp, 'w') as o:
    for res in ex.map(go, jobs): o.write(json.dumps(res) + '\n'); o.flush()
