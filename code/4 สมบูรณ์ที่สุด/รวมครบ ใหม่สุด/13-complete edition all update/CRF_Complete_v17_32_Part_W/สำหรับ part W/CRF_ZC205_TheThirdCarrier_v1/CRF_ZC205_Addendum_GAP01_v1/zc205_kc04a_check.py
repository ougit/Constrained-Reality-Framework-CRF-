"""
KC-ZC205-04a: does the 162-set's Diag(Z2xB3) 2-orbits-of-3 collapse
(FIND-ZC205-06) correspond to the earlier 3-orbits-of-2 hub/satellite
structure from FIND-ZC205-04 (nonsplit6's 1+3+2 stratification), or is
it a genuinely distinct structure?

Method: identify the 6 S4-fixed contexts explicitly, label each by
(a) which of the 2 size-3 Diag(Z2xB3)-orbits it falls in [FIND-ZC205-06]
(b) which extra ZC203 non-split object it pairs with beyond the hub
    [FIND-ZC205-04's satellite structure]
then cross-tabulate. Pre-registered kill: if the two 3-groupings and
3-pairings don't line up into a clean joint pattern, report the mismatch
honestly -- do not force a story.
"""
from itertools import combinations, permutations

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
pts=list(range(8))
autos=[]
for perm in permutations(pts):
    ok=True
    for a in pts:
        for b in pts:
            if beta1(perm[a],perm[b])!=beta1(a,b): ok=False; break
        if not ok: break
    if ok: autos.append(perm)

# ---- ZC203 census (raw) ----
D=6; M=1<<D
def split63(v): return (v>>3, v&7)
def beta_pair(u,v):
    ua,ub=split63(u); va,vb=split63(v)
    return (beta1(ua,va)+beta1(ub,vb))%2
def max_isotropic(form):
    res=set()
    def extend(basis,span):
        cands=[x for x in range(M) if x not in span and all(form(x,s)==0 for s in span)]
        if not cands: res.add(frozenset(span)); return
        for c in cands:
            if c < (max(basis) if basis else -1): continue
            newspan=set(span)|{s^c for s in span}
            extend(basis+[c],newspan)
    extend([],{0})
    mx=max(len(s) for s in res)
    return [s for s in res if len(s)==mx]
pair_mx = max_isotropic(beta_pair)
Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
splitsets=set()
for T1 in Tsingle:
    for T2 in Tsingle:
        splitsets.add(frozenset((a<<3)|b for a in T1 for b in T2))
nonsplit6=[S for S in pair_mx if S not in splitsets]

# ---- k=4 raw construction ----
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
set162=[L for L in b1_contexts if content_profile(L)==(32,32,32,32,32,32)]
def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S4=list(permutations(range(K)))
fixed6=[L for L in set162 if all(permute_context(L,perm)==L for perm in S4)]
print(f"fixed6 count: {len(fixed6)}")

def diag_mode(v, phi):
    out=0
    for i in range(K):
        b=(v>>(3*(K-1-i)))&7
        out|=phi[b]<<(3*(K-1-i))
    return out
def diag_context(L, phi): return frozenset(diag_mode(v,phi) for v in L)
phis=[{i:p[i] for i in range(8)} for p in autos]

def full_orbit(L):
    orb=set()
    for perm in S4:
        Lp=permute_context(L,perm)
        for phi in phis: orb.add(diag_context(Lp,phi))
    return orb

# (a) group fixed6 by combined-group orbit (should give 2 groups of 3)
remaining=set(fixed6)
diag_groups=[]
while remaining:
    seed=next(iter(remaining))
    orb=full_orbit(seed)
    members=[L for L in fixed6 if L in orb]
    diag_groups.append(members)
    remaining -= set(members)
print(f"\n(a) Diag(Z2xB3)xS4-orbit grouping of fixed6: {len(diag_groups)} groups, sizes {[len(g) for g in diag_groups]}")

# (b) group fixed6 by which extra nonsplit6 object it pairs with (beyond hub)
def satellite_index(L):
    hits=[]
    for nsidx,target in enumerate(nonsplit6):
        allin=True
        for (i,j) in pairs:
            others=[c for c in range(K) if c not in (i,j)]
            local=[v for v in L if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
            pairvals=set()
            for v in local:
                bi=(v>>(3*(K-1-i)))&7; bj=(v>>(3*(K-1-j)))&7
                pairvals.add((bi<<3)|bj)
            fs=frozenset(pairvals)
            if not (fs <= target): allin=False; break
        if allin: hits.append(nsidx)
    return hits

sat_map = {idx: satellite_index(L) for idx,L in enumerate(fixed6)}
print("\n(b) satellite-nonsplit6-index hits per fixed6 member:")
for idx,hits in sat_map.items():
    print(f"  fixed6[{idx}]: {hits}")

# cross-tabulate: which diag_group does each fixed6 index belong to?
print("\n=== cross-tabulation ===")
for gi,group in enumerate(diag_groups):
    idxs = [fixed6.index(L) for L in group]
    sat_sets = [tuple(sat_map[i]) for i in idxs]
    print(f"Diag-orbit group {gi} (fixed6 indices {idxs}): satellite hits = {sat_sets}")
