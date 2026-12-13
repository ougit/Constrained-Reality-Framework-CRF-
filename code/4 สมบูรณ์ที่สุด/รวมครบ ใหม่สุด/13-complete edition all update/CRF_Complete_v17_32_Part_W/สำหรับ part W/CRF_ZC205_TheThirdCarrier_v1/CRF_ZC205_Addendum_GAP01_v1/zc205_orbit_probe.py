"""
Extend zc205_build_b1.py: compute S_4 orbit decomposition of the 162-set
(the fully-non-split KG2 profile class within the k=4 b=1 class), plus
stabilizer sizes via orbit-stabilizer theorem. Also do the same for the
972-set for comparison/context.

PRE-COMMITTED KILLS (registered before running):
KO1 the S_4 action (permuting the 4 carrier blocks in the mode integer)
    must map b=1 contexts to b=1 contexts, and must preserve the KG2
    profile class (162-set to 162-set, 972-set to 972-set). If not,
    the permutation action is wrong -> abort.
KO2 orbit sizes must divide |S_4|=24 (orbit-stabilizer). If not, bug.
KO3 sum of orbit sizes must equal the class size (162 or 972). If not, bug.
KO4 report exact stabilizer-size multiset; do not assume regularity.
"""
from itertools import combinations, permutations
def b1f(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v):
    pu,pv=parts(u),parts(v)
    return sum(b1f(pu[i],pv[i]) for i in range(K))%2

rep=[0,1,2,4]; code={0:0,1:1,2:2,4:3,7:0,6:1,5:2,3:3}
def q_to_mode(q):
    m=0
    for i in range(K):
        c=(q>>(2*(K-1-i)))&3
        m|=rep[c]<<(3*(K-1-i))
    return m
NQ=1<<(2*K)
qmode=[q_to_mode(q) for q in range(NQ)]
def qbeta(x,y): return beta(qmode[x],qmode[y])

n=2*K
lags=[]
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
    for g in gens:
        S|={s^g for s in S}
    return S
def support(v):
    return tuple(1 if (v>>(3*(K-1-i)))&7 else 0 for i in range(K))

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
                pi,pj=find(i),find(j)
                if pi!=pj: parent[pi]=pj
    nblocks=len({find(i) for i in range(K)})
    if nblocks==1:
        b1_contexts.append(frozenset(L))

pairs=list(combinations(range(K),2))
def content_profile(L):
    prof=[]
    for (i,j) in pairs:
        vals=set((parts(v)[i],parts(v)[j]) for v in L)
        prof.append(len(vals))
    return tuple(sorted(prof))

set972=[]
set162=[]
for L in b1_contexts:
    p=content_profile(L)
    if p==(32,32,64,64,64,64): set972.append(L)
    elif p==(32,32,32,32,32,32): set162.append(L)
print(f"972-class: {len(set972)}  162-class: {len(set162)}")

# permutation action: permute the K blocks of 3 bits in a mode integer
def permute_mode(v, perm):
    p = parts(v)  # p[i] is block at carrier i
    newp = [0]*K
    for i in range(K):
        newp[perm[i]] = p[i]
    out=0
    for i in range(K):
        out |= newp[i] << (3*(K-1-i))
    return out

def permute_context(L, perm):
    return frozenset(permute_mode(v,perm) for v in L)

S4 = list(permutations(range(K)))
print(f"|S4| = {len(S4)}")

# KO1: check action maps 162-class to itself and 972-class to itself
set162_set = set(set162)
set972_set = set(set972)
b1_set = set(b1_contexts)
ok162=True; ok972=True; okb1=True
for L in set162:
    for perm in S4:
        Lp = permute_context(L,perm)
        if Lp not in b1_set: okb1=False
        if Lp not in set162_set: ok162=False
for L in set972:
    for perm in S4[:5]:  # sample check for speed
        Lp = permute_context(L,perm)
        if Lp not in set972_set: ok972=False
print(f"KO1: S4 preserves b=1 class: {okb1}, preserves 162-class: {ok162}, preserves 972-class (sampled): {ok972}")

# orbit decomposition of the 162-set
def orbits_of(elements_set):
    remaining = set(elements_set)
    orbits=[]
    while remaining:
        seed = next(iter(remaining))
        orb = set()
        for perm in S4:
            orb.add(permute_context(seed,perm))
        orbits.append(orb)
        remaining -= orb
    return orbits

orb162 = orbits_of(set162_set)
sizes162 = sorted(len(o) for o in orb162)
print(f"\n162-set orbit decomposition under S4:")
print(f"  number of orbits: {len(orb162)}")
print(f"  orbit sizes: {sizes162}")
print(f"  sum: {sum(sizes162)}  matches 162: {sum(sizes162)==162}")
from collections import Counter
stab162 = Counter(24//s for s in sizes162)
print(f"  stabilizer sizes (24/orbit_size) -> count: {dict(stab162)}")
print(f"  KO2 all orbit sizes divide 24: {all(24 % s == 0 for s in sizes162)}")

orb972 = orbits_of(set972_set)
sizes972 = sorted(len(o) for o in orb972)
print(f"\n972-set orbit decomposition under S4:")
print(f"  number of orbits: {len(orb972)}")
print(f"  orbit sizes: {sizes972}")
print(f"  sum: {sum(sizes972)}  matches 972: {sum(sizes972)==972}")
stab972 = Counter(24//s for s in sizes972)
print(f"  stabilizer sizes (24/orbit_size) -> count: {dict(stab972)}")
print(f"  KO2 all orbit sizes divide 24: {all(24 % s == 0 for s in sizes972)}")

print("\n=== characterizing the 6 S4-fixed contexts in the 162-set ===")
fixed = [o for o in orb162 if len(o)==1]
for o in fixed:
    L = next(iter(o))
    print(f"  |L|={len(L)}  sample modes (first 8, sorted): {sorted(L)[:8]}")

print("\n=== stabilizer subgroup type for one size-4 orbit (order-6 stabilizer) ===")
o4 = [o for o in orb162 if len(o)==4][0]
seed = next(iter(o4))
stab_perms = [perm for perm in S4 if permute_context(seed,perm)==seed]
print(f"  stabilizer permutations ({len(stab_perms)}): {stab_perms}")

print("\n=== stabilizer subgroup type for one size-6 orbit (order-4 stabilizer) ===")
o6 = [o for o in orb162 if len(o)==6][0]
seed = next(iter(o6))
stab_perms = [perm for perm in S4 if permute_context(seed,perm)==seed]
print(f"  stabilizer permutations ({len(stab_perms)}): {stab_perms}")

print("\n=== stabilizer subgroup type for one size-12 orbit (order-2 stabilizer) ===")
o12 = [o for o in orb162 if len(o)==12][0]
seed = next(iter(o12))
stab_perms = [perm for perm in S4 if permute_context(seed,perm)==seed]
print(f"  stabilizer permutations ({len(stab_perms)}): {stab_perms}")
