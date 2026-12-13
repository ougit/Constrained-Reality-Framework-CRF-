# Full check: does EVERY 29160 top orbit have exactly the "two disjoint
# pairs sharing the same m, third carrier fixed" structure -- and does
# the KD9 single-carrier contradiction (the SAME argument FIND-ZC207-17
# already proved for 9720's 12 one-generator orbits) apply directly?
import pickle
from itertools import combinations, permutations
from collections import Counter
K=5
def cm(i): return 3<<(2*(K-1-i))
def qspan(rows):
    S=[0]
    for g in rows: S+=[s^g for s in S]
    return S
def dvec(c,Kx):
    d=0
    for i in range(Kx): d|=c<<(2*(Kx-1-i))
    return d
PAIRS=list(combinations(range(5),2)); BIP=[]
for r in range(1,5):
    for S in combinations(range(5),r):
        Sc=tuple(i for i in range(5) if i not in S)
        if S<Sc: BIP.append((S,Sc))
def rref(rows,n):
    rs=[r for r in rows if r]; out,piv=[],[]
    for c in range(n-1,-1,-1):
        bit=1<<c; p=None
        for r in rs:
            if r&bit and all(not(r&(1<<q)) for q in piv): p=r;break
        if p is None: continue
        out.append(p); piv.append(c)
        rs=[r^p if (r&bit) and r is not p else r for r in rs]; rs=[r for r in rs if r]
    for i in range(len(out)):
        for j in range(len(out)):
            if i!=j and (out[j]>>piv[i])&1: out[j]^=out[i]
    return tuple(sorted(out,reverse=True))
def permq(x,p):
    o=0
    for i in range(5): o|=((x>>(2*(4-i)))&3)<<(2*(4-p[i]))
    return o
S5=list(permutations(range(5)))
lags=pickle.load(open('k5_lags_final.pkl','rb'))
target=tuple(sorted((4,)*8+(8,)*2))
items=[]
for rows in lags:
    Lq=set(qspan(rows))
    def cnt(cols,L=Lq):
        m=0
        for i in cols: m|=cm(i)
        return sum(1 for x in L if (x&~m)==0)
    sep=[S for S,Sc in BIP if cnt(S)*cnt(Sc)==len(Lq)]
    par=list(range(5))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for i in range(5):
        for j in range(i+1,5):
            if not any((i in S)!=(j in S) for S in sep):
                a,b=find(i),find(j)
                if a!=b: par[a]=b
    if len({find(i) for i in range(5)})!=1: continue
    pf=tuple(sorted(cnt((i,j))*4 for i,j in PAIRS))
    if pf==target: items.append((rref(list(rows),10),frozenset(Lq)))

idx={r:i for i,(r,_) in enumerate(items)}
seen,orbs=set(),[]
for i,(r,_) in enumerate(items):
    if i in seen: continue
    o=set()
    for p in S5:
        c=rref([permq(x,p) for x in r],10)
        j=idx.get(c)
        if j is not None: o.add(j)
    seen|=o; orbs.append(sorted(o))
tops=min(len(o) for o in orbs); top=[o for o in orbs if len(o)==tops]
print(f"29160: {len(orbs)} orbits, {len(top)} top orbits")

def pair_m(Lq,i,j):
    m_=cm(i)|cm(j)
    sub=[x for x in Lq if (x&~m_)==0 and x]
    if len(sub)!=1: return None
    v=sub[0]
    va=(v>>(2*(4-i)))&3; vb=(v>>(2*(4-j)))&3
    return va if (va==vb and va) else None

results=[]
for o in top:
    r,Lq=items[o[0]]
    st=[p for p in S5 if rref([permq(x,p) for x in r],10)==r]
    par=list(range(5))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for p in st:
        for i in range(5):
            a,b=find(i),find(p[i])
            if a!=b: par[a]=b
    groups={}
    for i in range(5): groups.setdefault(find(i),[]).append(i)
    fixed = [g[0] for g in groups.values() if len(g)==1][0]

    per_pair={(i,j):pair_m(Lq,i,j) for i,j in PAIRS}
    generating_pairs = [(pq,mm) for pq,mm in per_pair.items() if mm is not None]

    tg=[c for c in (1,2,3) if dvec(c,5) in Lq]
    tag = tg[0] if tg else 0

    # check: exactly 2 generating pairs, disjoint, same m, both avoiding `fixed`
    ok_structure = False
    m_shared = None
    if len(generating_pairs)==2:
        (p1,m1),(p2,m2) = generating_pairs
        if m1==m2 and set(p1).isdisjoint(set(p2)) and fixed not in p1 and fixed not in p2:
            ok_structure = True
            m_shared = m1

    # single-carrier content check on the "fixed" carrier alone (KD9-style)
    mask_fixed = cm(fixed)
    single_carrier_elems = [x for x in Lq if (x & ~mask_fixed)==0 and x]

    results.append(dict(fixed=fixed, tag=tag, generating_pairs=generating_pairs,
                         ok_structure=ok_structure, m_shared=m_shared,
                         single_carrier_nonzero=single_carrier_elems))

n_ok = sum(1 for r in results if r['ok_structure'])
print(f"\norbits matching the '2 disjoint pairs, same m, avoiding fixed carrier' structure: {n_ok} / {len(results)}")

n_bad_tag = sum(1 for r in results if r['ok_structure'] and r['tag']==r['m_shared'])
print(f"orbits where tag == m_shared (would break the argument): {n_bad_tag}")

# does KD9 (trivial single-carrier content) hold, i.e. no nonzero element
# supported purely on the fixed carrier?
kd9_violations = sum(1 for r in results if r['single_carrier_nonzero'])
print(f"KD9 violations (nonzero content on the fixed carrier alone): {kd9_violations}")

print("\nsample of non-matching structures (if any):")
for r in results:
    if not r['ok_structure']:
        print(" ", r)
