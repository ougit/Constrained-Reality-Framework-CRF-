"""
KC-ZC206-01a: does T_i-recognition (diagonal is either full |D|=8, or one of
T0/T1/T2 with |D|=4) hold across ALL stabiliser classes of the 972-set
(orders 8,4,2,1 under S4), or is it specific to the D4 (order-8) class?

Pre-registered kill: report the diagonal-type breakdown per stabiliser
class exactly as found. If any orbit's diagonal is |D| not in {8,4}, or
|D|=4 but NOT one of T0/T1/T2, that is a genuine "other" case and must be
reported as such, not smoothed into the T_i story.
"""
from itertools import combinations, permutations

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2

K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v):
    pu,pv=parts(u),parts(v)
    return sum(beta1(pu[i],pv[i]) for i in range(K))%2
rep=[0,1,2,4]
def q_to_mode(q):
    m=0
    for i in range(K):
        c=(q>>(2*(K-1-i)))&3
        m|=rep[c]<<(3*(K-1-i))
    return m
NQ=1<<(2*K); qmode=[q_to_mode(q) for q in range(NQ)]
def qbeta(x,y): return beta(qmode[x],qmode[y])
n=2*K; lags=[]
cols=list(range(n))
for piv in combinations(cols,4):
    free=[c for c in cols if c not in piv]
    freepos=[]
    for r,p in enumerate(piv):
        for c in free:
            if c>p: freepos.append((r,c))
    for mask in range(1<<len(freepos)):
        rows=[0]*4
        for r,p in enumerate(piv): rows[r]|=1<<(n-1-p)
        for bi,(r,c) in enumerate(freepos):
            if mask>>bi&1: rows[r]|=1<<(n-1-c)
        if all(qbeta(rows[i],rows[j])==0 for i in range(4) for j in range(i+1,4)):
            lags.append(tuple(rows))
psc=[7<<(3*(K-1-i)) for i in range(K)]
def span_modes(rows):
    gens=[qmode[r] for r in rows]+psc
    S={0}
    for g in gens: S|={s^g for s in S}
    return S
def support(v): return tuple(1 if (v>>(3*(K-1-i)))&7 else 0 for i in range(K))
bip=[]
for r in range(1,K):
    for S in combinations(range(K),r):
        Sc=tuple(i for i in range(K) if i not in S)
        if S<Sc: bip.append((set(S),set(Sc)))
b1_contexts=[]
for rows in lags:
    L=span_modes(rows)
    sup={v:support(v) for v in L}
    sepsets=[]
    for S,Sc in bip:
        a=sum(1 for v in L if all(sup[v][i]==0 for i in Sc))
        b=sum(1 for v in L if all(sup[v][i]==0 for i in S))
        if a*b==len(L): sepsets.append(S)
    parent=list(range(K))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for i in range(K):
        for j in range(i+1,K):
            sep=any((i in S)!=(j in S) for S in sepsets)
            if not sep:
                pi_,pj_=find(i),find(j)
                if pi_!=pj_: parent[pi_]=pj_
    if len({find(i) for i in range(K)})==1: b1_contexts.append(frozenset(L))
pairs=list(combinations(range(K),2))
def content_profile(L):
    prof=[]
    for (i,j) in pairs:
        vals=set((parts(v)[i],parts(v)[j]) for v in L)
        prof.append(len(vals))
    return tuple(sorted(prof))
set972=[L for L in b1_contexts if content_profile(L)==(32,32,64,64,64,64)]
print(f"972-set: {len(set972)}")

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S4=list(permutations(range(K)))

Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))

def diag_mode(b): return (b<<9)|(b<<6)|(b<<3)|b
def diagonal(L):
    return frozenset(b for b in range(8) if diag_mode(b) in L)

# enumerate all S4 orbits with stabiliser order, and diagonal-type per orbit
remaining=set(set972)
orbits=[]
while remaining:
    seed=next(iter(remaining))
    orb={permute_context(seed,p) for p in S4}
    stab_order = len(S4)//len(orb)
    orbits.append((stab_order, orb))
    remaining -= orb
print(f"total orbits: {len(orbits)}")

from collections import Counter, defaultdict
by_stab = defaultdict(list)
for stab_order, orb in orbits:
    reps = list(orb)
    Ds = {diagonal(L) for L in reps}
    # sanity: diagonal must be constant across the orbit
    const = (len(Ds)==1)
    D = next(iter(Ds))
    if len(D)==8:
        tag="full"
    elif D in Tsingle:
        tag=f"T{Tsingle.index(D)}"
    elif len(D)==0:
        tag="empty"
    else:
        tag=f"OTHER(|D|={len(D)},D={sorted(D)})"
    by_stab[stab_order].append((len(orb), const, tag))

print("\n=== diagonal-type breakdown per stabiliser-order class ===")
for stab_order in sorted(by_stab, reverse=True):
    entries = by_stab[stab_order]
    n_orbits = len(entries)
    total_contexts = sum(e[0] for e in entries)
    all_const = all(e[1] for e in entries)
    tag_counts = Counter(e[2] for e in entries)
    print(f"\nstabiliser order {stab_order}: {n_orbits} orbits, {total_contexts} contexts, "
          f"diagonal constant on every orbit: {all_const}")
    print(f"  diagonal-tag distribution (by orbit count): {dict(tag_counts)}")
    # also weighted by context count
    tag_context_counts = Counter()
    for size,const,tag in entries: tag_context_counts[tag]+=size
    print(f"  diagonal-tag distribution (by context count): {dict(tag_context_counts)}")
