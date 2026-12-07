"""Check the library rules against the merged datamap (datamaps/library-datamap.json) and, with --update, add what is missing.
Each rule's state variable is bound to the datamap vertex of the operator substate whose folder holds the rule file (the
datamap root for files outside an operator folder); the rule's conditions and actions are followed through the datamap
from there. Missing attributes are added as new edges owned by the rule's project (the lowest project that needs them);
constant values missing from an enumeration are added to its choices.
Usage: python3 dmcheck.py LIBDIR [--update]     (then: python3 datamaps.py LIBDIR --assemble)"""
import os, sys, re, json, uuid, collections
from soarparse import strip_comments
from chunker import segment

LAYERS=['soar-base','agent-world','selection-world','object-world','thor-soar','thor-tasks']   # load order (v2.50: agent-world before selection-world)
NS=uuid.UUID('6f1c2a58-0000-4000-8000-5ca1ab1e0002')
REL={'<>','<','>','<=','>=','=','<=>','<<','>>'}
PREF={'+','-','!','~','@','>','<','=','&','$'}
TOK=re.compile(r'\|(?:[^|\\]|\\.)*\||<<|>>|<=>|<>|<=|>=|-\^|\^|\{|\}|\(|\)|[^\s(){}^]+')
ISVAR=lambda t: t.startswith('<') and t.endswith('>') and len(t)>2 and t not in REL

def clauses(text):
    """Yield (side, var, [(attr-path, [value tokens], negated)]) for every WME clause of a rule body."""
    body=strip_comments(text).replace('.<<','. <<').replace('>>.','>> .')
    i=body.find('{'); body=body[i+1:body.rfind('}')]
    lhs,_,rhs=body.partition('-->')
    for side,part in (('lhs',lhs),('rhs',rhs)):
        toks=TOK.findall(part)
        # skip the rule name and flags/doc on the LHS
        if side=='lhs':
            while toks and toks[0]!='(' and toks[0]!='-': toks.pop(0)
        k=0
        while k<len(toks):
            if toks[k]!='(': k+=1; continue
            j=k+1
            if j<len(toks) and toks[j] in('state','impasse'): j+=1
            if j<len(toks) and ISVAR(toks[j]):
                var=toks[j]; depth=1; m=j+1; items=[]; cur=None
                while m<len(toks) and depth>0:
                    t=toks[m]
                    if t=='(': depth+=1
                    elif t==')':
                        depth-=1
                        if depth==0: break
                    if depth==1 and t in('^','-^'):
                        if cur: items.append(cur)
                        paths,m=attr_paths(toks,m+1)
                        cur=[paths,[],t=='-^']; continue
                    if cur is not None: cur[1].append(t)
                    m+=1
                if cur: items.append(cur)
                yield side,var,toks[j-1]=='state',[(a,vals,neg) for ps,vals,neg in items for a in ps]
                k=j+1   # nested function calls are scanned by the outer loop but are not WME clauses (no leading variable)
            else: k=j

def attr_paths(toks,m):
    """Parse an attribute path starting at toks[m], allowing << a b >> alternatives and split dots; return (paths, next index)."""
    alts=[['']]; n=len(toks)
    while m<n:
        t=toks[m]
        if t=='{':
            k=m+1; inner=[]
            while k<n and toks[k]!='}': inner.append(toks[k]); k+=1
            if '<<' in inner: opts=inner[inner.index('<<')+1:inner.index('>>')]
            else:
                cs=[]; sk=False
                for x in inner:
                    if sk: sk=False; continue
                    if x in REL: sk=True; continue
                    if not ISVAR(x): cs.append(x)
                opts=cs[:1] or ['<var>']
            alts.append(opts); m=k+1
        elif t=='<<':
            k=m+1; opts=[]
            while k<n and toks[k]!='>>': opts.append(toks[k]); k+=1
            alts.append(opts); m=k+1
        elif t in('{','}','(',')','^','-^') or (t in REL): break
        else:
            parts=[p for p in t.split('.')]
            for i,p in enumerate(parts):
                if p: alts.append([p])
                if i<len(parts)-1: alts.append(['.'])
            m+=1
            if not t.endswith('.') and not (m<n and toks[m].startswith('.')) : break
            if m<n and toks[m].startswith('.'): continue
            continue
        if not (m<n and (toks[m].startswith('.') or (alts[-1]==['.']))):
            if alts[-1]!=['.']: break
    paths=['']
    for a in alts:
        paths=[p+x for p in paths for x in a]
    paths=[p.replace('..','.').strip('.') for p in paths]
    return [p for p in paths if p],m

def values(vals):
    """Value tokens -> (variables, constants) for the value of an attribute test or action."""
    vs=[]; cs=[]; skip=False; depth=0
    for t in vals:
        if t=='(': depth+=1; continue
        if t==')': depth-=1; continue
        if depth: continue          # function call on the RHS (computed value)
        if skip: skip=False; continue
        if t in('<<','>>','{','}'): continue
        if t in REL: skip=t not in('<<','>>'); continue
        if t in PREF or t in(',',): continue
        if ISVAR(t): vs.append(t)
        else: cs.append(t.strip('|'))
    return vs,cs

def rules(lib):
    for li,p in enumerate(LAYERS):
        base=os.path.join(lib,p)
        for dp,dn,fn in os.walk(base):
            if '/docs' in dp or '/legacy' in dp: continue
            for f in sorted(fn):
                if not f.endswith('.soar') or f.endswith('_source.soar'): continue
                rel=os.path.relpath(dp,base); rel='' if rel=='.' else rel
                for seg in segment(open(os.path.join(dp,f),errors='replace').read()):
                    if seg['kind']=='rule': yield li,p,rel,f,seg['text']

def ctype(cs):
    if all(re.fullmatch(r'-?\d+',c) for c in cs): return 'INTEGER'
    if all(re.fullmatch(r'-?\d+(\.\d*)?([eE]-?\d+)?|-?\.\d+',c) for c in cs): return 'FLOAT'
    return 'ENUMERATION'

def run(lib,update):
    path=os.path.join(lib,'datamaps','library-datamap.json'); d=json.load(open(path))
    V={v['id']:v for v in d['vertices']}; root=d['rootId']; sub=d['substates']
    R=list(rules(lib)); added=[]; enum_added=[]; rounds=0
    def state_vertex(p,rel):
        best=None
        for key,vid in sub.get(p,{}).items():
            if (rel==key or rel.startswith(key+'/')) and (best is None or len(key)>len(best[0])): best=(key,vid)
        return best[1] if best else root
    def nid(*a): return uuid.uuid5(NS,':'.join(map(str,a))).hex
    while True:
        rounds+=1; miss={}; badenum={}
        for li,p,rel,f,text in R:
            C=list(clauses(text)); heads={v for _,v,_,_ in C}
            B=collections.defaultdict(set)
            topnil=re.search(r'\^superstate\s+nil\b',strip_comments(text)) is not None
            for side,var,isstate,_ in C:
                if isstate: B[var].add(root if topnil else state_vertex(p,rel))
            changed=True
            while changed:
                changed=False
                for side,var,_,items in C:
                    if not B[var]: continue
                    for a,vals,neg in items:
                        if ISVAR(a) or a.startswith('<'): continue
                        steps=a.split('.'); cur=set(B[var])
                        for si,s in enumerate(steps):
                            if ISVAR(s) or s.startswith('<'): break
                            nxt=set();
                            for vid in cur:
                                for e in V[vid].get('outEdges',[]):
                                    if e['name']==s: nxt.add(e['toId'])
                            if not nxt:
                                vs,cs=values(vals) if si==len(steps)-1 else ([],[])
                                last=si==len(steps)-1
                                key=(frozenset(x for x in cur if V[x]['type']=='SOAR_ID'),s)
                                if key[0]:
                                    m=miss.setdefault(key,dict(layer=li,rules=set(),vars=set(),consts=set(),ident=not last))
                                    m['layer']=min(m['layer'],li); m['rules'].add(f'{p}/{rel}/{f}'.replace('//','/'))
                                    if last:
                                        for x in vs:
                                            if x in heads: m['ident']=True
                                            m['vars'].add((x,frozenset(B[x])))
                                        m['consts'].update(cs)
                                break
                            if si==len(steps)-1:
                                vs,cs=values(vals)
                                for x in vs:
                                    ids={t for t in nxt if V[t]['type']=='SOAR_ID'}
                                    tgt=ids if x in heads else nxt
                                    if tgt-B[x]: B[x]|=tgt; changed=True
                                if not neg:
                                    for t in nxt:
                                        if V[t]['type']=='ENUMERATION':
                                            for c in cs:
                                                if c not in V[t].get('choices',[]) and not any(V[u]['type']!='ENUMERATION' or c in V[u].get('choices',[]) for u in nxt):
                                                    badenum.setdefault(t,set()).add((c,f'{p}/{rel}/{f}'))
                            cur=nxt
        if not update or (not miss and not badenum): break
        for t,cs in badenum.items():
            V[t]['choices']=sorted(set(V[t]['choices'])|{c for c,_ in cs}); enum_added+= [(t,c,r) for c,r in cs]
        for (parents,name),m in sorted(miss.items(),key=lambda x:x[0][1]):
            targets=set(); rr=reach_root(V,root)
            if len(parents)>2: parents=frozenset([max(parents,key=lambda v:len(V[v].get('outEdges',[])))])
            for pv in parents:      # class sets: ^objects.<class> holds the same objects as ^objects.object
                if m['vars'] and not m['consts'] and any(e['name']=='object' for e in V[pv]['outEdges']) and where(V,root,pv).endswith('objects'):
                    targets|={e['toId'] for e in V[pv]['outEdges'] if e['name']=='object'}
                if pv not in rr:    # a substate attribute that the top state also has: same structure
                    targets|={e['toId'] for e in V[root]['outEdges'] if e['name']==name and (V[e['toId']]['type']=='SOAR_ID')==m['ident']}
            for x,bs in ([] if targets else m['vars']): targets|={b for b in bs if (V[b]['type']=='SOAR_ID')==m['ident']} if bs else set()
            if not targets:
                if m['ident'] or (m['vars'] and not m['consts']):
                    t=nid('id',name,*sorted(parents)); V.setdefault(t,dict(id=t,type='SOAR_ID',outEdges=[]))
                    if not m['ident']: V[t]=dict(id=t,type='STRING') if not V[t].get('outEdges') else V[t]
                    targets={t}
                else:
                    ty=ctype(sorted(m['consts'])); t=nid('c',name,ty,*sorted(parents))
                    V[t]=dict(id=t,type=ty,**({'choices':sorted(m['consts'])} if ty=='ENUMERATION' else {}))
                    targets={t}
            for pv in parents:
                for t in targets:
                    if not any(e['name']==name and e['toId']==t for e in V[pv]['outEdges']):
                        V[pv]['outEdges'].append(dict(name=name,toId=t,layer=m['layer'] if pv in rr else None))
                        added.append((pv,name,V[t]['type'],LAYERS[m['layer']],sorted(m['rules'])[:3]))
        if rounds>8: break
    return d,V,miss,badenum,added,enum_added,rounds

def reach_root(V,root,_c={}):
    s={root}; q=[root]
    while q:
        a=q.pop()
        for e in V[a].get('outEdges',[]):
            if e['toId'] not in s: s.add(e['toId']); q.append(e['toId'])
    return s

def where(V,root,vid):
    q=collections.deque([(root,'')]); seen={root}
    while q:
        v,p=q.popleft()
        if v==vid: return p or '<state>'
        for e in V[v].get('outEdges',[]):
            if e['toId'] not in seen: seen.add(e['toId']); q.append((e['toId'],p+'.'+e['name']))
    return '(substate '+vid[:8]+')'

if __name__=='__main__':
    lib=sys.argv[1]; up='--update' in sys.argv
    d,V,miss,badenum,added,enum_added,rounds=run(lib,up)
    root=d['rootId']
    if up:
        d['vertices']=list(V.values()); json.dump(d,open(os.path.join(lib,'datamaps','library-datamap.json'),'w'),indent=0)
        lines=[f'{where(V,root,p)} ^{n} ({ty}; {lay}) <- {", ".join(r)}' for p,n,ty,lay,r in added]
        lines+=[f'{where(V,root,t)} enumeration value {c} <- {r}' for t,c,r in enum_added]
        open(os.path.join(lib,'datamaps','datamap-added.txt'),'w').write(
            '# Datamap entries added by tools/dmcheck.py from the rules (attribute, type, owning project, first rules that use it).\n'+'\n'.join(sorted(lines))+'\n')
        print(f'{len(added)} edges and {len(enum_added)} enumeration values added in {rounds} rounds')
    else:
        for (ps,n),m in sorted(miss.items(),key=lambda x:x[0][1]):
            print(f"{', '.join(sorted(where(V,root,p) for p in ps))} ^{n}  [{LAYERS[m['layer']]}] {sorted(m['rules'])[:2]}")
        for t,cs in badenum.items(): print(where(V,root,t),'values',sorted(cs)[:3])
        print(len(miss),'missing attributes;',len(badenum),'enumerations missing values')
