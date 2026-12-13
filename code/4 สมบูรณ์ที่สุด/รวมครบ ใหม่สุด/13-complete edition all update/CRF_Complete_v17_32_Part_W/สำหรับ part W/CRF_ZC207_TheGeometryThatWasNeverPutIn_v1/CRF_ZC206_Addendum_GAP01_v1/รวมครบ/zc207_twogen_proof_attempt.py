# Attempt: does the complementary-triple's own local subcontext being
# exactly {0, w} (dimension 1, generator m' != m_dist) force tag != m_dist
# for the 24 two-generator orbits, via the same XOR/closure trick?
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
target=tuple(sorted((4,)*6+(8,)*4))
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
print(f"9720: {len(orbs)} orbits, {len(top)} top orbits")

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
    two=[g for g in groups.values() if len(g)==2][0]
    triple=[g for g in groups.values() if len(g)==3][0]
    i0,j0=two

    m_dist = pair_m(Lq,i0,j0)
    tg=[c for c in (1,2,3) if dvec(c,5) in Lq]
    tag = tg[0] if tg else 0

    # triple-local subcontext: elements of Lq supported purely on triple carriers
    mask_pair = cm(i0)|cm(j0)
    triple_local = [x for x in Lq if (x & mask_pair)==0]  # zero on the pair
    triple_local_nonzero = [x for x in triple_local if x]

    # what would "m_dist constant on the triple, zero on pair" look like?
    target_vec = 0
    for c in triple: target_vec |= m_dist<<(2*(4-c)) if m_dist else 0
    would_need_in_L = (m_dist is not None) and (target_vec in Lq)

    per_pair={}
    for (i,j) in PAIRS: per_pair[(i,j)]=pair_m(Lq,i,j)
    distinct = set(v for v in per_pair.values() if v is not None)

    results.append(dict(
        dist=(i0,j0), triple=tuple(triple), m_dist=m_dist, tag=tag,
        n_distinct=len(distinct),
        triple_local_size=len(triple_local),
        triple_local_nonzero=triple_local_nonzero,
        target_vec_in_L=would_need_in_L,
    ))

one_gen=[r for r in results if r['n_distinct']<=1]
two_gen=[r for r in results if r['n_distinct']>1]
print(f"one-gen: {len(one_gen)}  two-gen: {len(two_gen)}")

print("\n=== two-generator orbits: triple-local subcontext structure ===")
sizes = Counter(r['triple_local_size'] for r in two_gen)
print("triple_local_size distribution:", dict(sizes))

print("\n=== does target_vec (m_dist constant on triple) ever actually appear in L when tag==m_dist? ===")
bad=0
for r in two_gen:
    if r['tag']==r['m_dist']:
        bad+=1
        print("  COUNTEREXAMPLE (tag==m_dist found):", r)
print(f"orbits with tag==m_dist among two-gen: {bad} (expect 0, matches measurement)")

print("\n=== is target_vec_in_L ALWAYS False (i.e. can never happen) -- would prove tag!=m_dist unconditionally ===")
always_false = all(not r['target_vec_in_L'] for r in two_gen)
print("target_vec never in L for any two-gen orbit (regardless of tag):", always_false)
for r in two_gen[:6]:
    print(f"  m_dist={r['m_dist']} tag={r['tag']} triple_local_size={r['triple_local_size']} "
          f"nonzero={r['triple_local_nonzero']} target_in_L={r['target_vec_in_L']}")
