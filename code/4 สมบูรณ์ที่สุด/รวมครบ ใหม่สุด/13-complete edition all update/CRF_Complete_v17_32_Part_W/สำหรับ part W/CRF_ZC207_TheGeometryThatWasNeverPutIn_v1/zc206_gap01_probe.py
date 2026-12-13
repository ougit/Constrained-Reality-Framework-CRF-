"""
GAP-ZC206-01: does the 972-set's D4-stabilised class (S4-orbit stabiliser
order 8, six orbits of size 3 = 18 contexts) carry T_i-type diagonal
content the way the 162's six S4-fixed knots do (THM-ZC206-03)?

Diagonal D(L) = { b in {0..7} : the constant 4-tuple (b,b,b,b) is in L }.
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

# find S4 orbits, isolate stabiliser-order-8 (D4) class
remaining=set(set972)
d4_orbits=[]
while remaining:
    seed=next(iter(remaining))
    orb={permute_context(seed,p) for p in S4}
    stab_order = len(S4)//len(orb)
    if stab_order==8: d4_orbits.append(orb)
    remaining -= orb
print(f"D4-stabilised (order-8) orbits: {len(d4_orbits)}, sizes {[len(o) for o in d4_orbits]}")
d4_contexts = [L for orb in d4_orbits for L in orb]
print(f"total D4-class contexts: {len(d4_contexts)}")

# ---- T0,T1,T2: single-carrier maximal commuting contexts ----
Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
print(f"\nT_i single-carrier contexts: {len(Tsingle)}")
for i,T in enumerate(Tsingle): print(f"  T{i} = {sorted(T)}")

# ---- diagonal read ----
def diag_mode(b): return (b<<9)|(b<<6)|(b<<3)|b
def diagonal(L):
    return frozenset(b for b in range(8) if diag_mode(b) in L)

print("\n=== diagonal content of the 18 D4-class contexts ===")
from collections import Counter
size_counts = Counter()
matches = Counter()
for L in d4_contexts:
    D = diagonal(L)
    size_counts[len(D)] += 1
    if D in Tsingle:
        idx = Tsingle.index(D)
        matches[f"T{idx}"] += 1
    else:
        matches[f"other(|D|={len(D)})"] += 1

print(f"|D| size distribution: {dict(sorted(size_counts.items()))}")
print(f"diagonal identity distribution: {dict(matches)}")

print("\nfull listing:")
for idx,L in enumerate(d4_contexts):
    D = diagonal(L)
    tag = f"T{Tsingle.index(D)}" if D in Tsingle else "NOT a T_i"
    print(f"  context {idx}: |D|={len(D)}  D={sorted(D)}  -> {tag}")
