"""
KC-ZC205-03a: attempt to map the 6 S4-fixed contexts (162-set, k=4) onto
ZC203's 6 non-split two-carrier maximal contexts.

Method: for each S4-fixed L (k=4) and each of the 6 carrier-pairs (i,j),
extract the LOCAL SUB-CONTEXT = { v in L : support(v) confined to {i,j} }.
This is a genuine sub-object of L (not a projection), so it is automatically
isotropic under beta_pair, and lives in the same F_2^6 pair-space as ZC203's
census. Compare directly against ZC203's 15 maximal pair-contexts (9 split +
6 non-split) for exact set equality (after mapping carrier blocks into the
pair-space integer format used by ZC203's probe: v_pair = (block_i<<3)|block_j).

PRE-COMMITTED (before running):
KM-A: local sub-context size must be checked -- if it's not size 8 for every
      (L,pair), it cannot equal a ZC203 maximal pair-context and the map is
      REFUSED at that pair.
KM-B: exact set equality required (not just size/type match) to claim Derived.
KM-C: if the map succeeds, check whether it is CONSTANT across the 6 pairs
      for a given L (same non-split object recurring) or varies (6 distinct
      objects per L, or some other pattern) -- report exactly what is found,
      no forcing into a clean story.
"""
from itertools import combinations
K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def support(v):
    return tuple(1 if (v>>(3*(K-1-i)))&7 else 0 for i in range(K))

# ---- rebuild ZC203's two-carrier census (verbatim logic from zc203_pair_census_probe.py) ----
def beta1(a,b,d):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
D=6; M=1<<D
def split63(v): return (v>>3, v&7)
def beta_pair(u,v):
    ua,ub=split63(u); va,vb=split63(v)
    return (beta1(ua,va,3)+beta1(ub,vb,3))%2
def radical(form):
    return [x for x in range(M) if all(form(x,y)==0 for y in range(M))]
def max_isotropic(form):
    rad=radical(form); res=set()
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
    if 0 in S and all(beta1(x,y,3)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
splitsets=set()
for T1 in Tsingle:
    for T2 in Tsingle:
        splitsets.add(frozenset((a<<3)|b for a in T1 for b in T2))
nonsplit6 = [S for S in pair_mx if S not in splitsets]
print(f"ZC203 pair census: total {len(pair_mx)}, split(product) {len(pair_mx)-len(nonsplit6)}, non-split {len(nonsplit6)}")
assert len(nonsplit6)==6

# ---- rebuild the 6 S4-fixed k=4 contexts (from zc205_orbit_probe.py, condensed) ----
def b1f(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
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
    if len({find(i) for i in range(K)})==1: b1_contexts.append(frozenset(L))

pairs=list(combinations(range(K),2))
def content_profile(L):
    prof=[]
    for (i,j) in pairs:
        vals=set((parts(v)[i],parts(v)[j]) for v in L)
        prof.append(len(vals))
    return tuple(sorted(prof))
set162=[L for L in b1_contexts if content_profile(L)==(32,32,32,32,32,32)]
print(f"162-class rebuilt: {len(set162)}")

from itertools import permutations
def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S4=list(permutations(range(K)))
fixed6 = [L for L in set162 if all(permute_context(L,perm)==L for perm in S4)]
print(f"S4-fixed contexts: {len(fixed6)}")

# ---- KM-A/B/C: local sub-context on each pair, compare to ZC203's 15 objects ----
print("\n=== local sub-contexts vs ZC203 pair census ===")
for idx,L in enumerate(fixed6):
    print(f"\nFixed context #{idx}  (|L|={len(L)}):")
    for (i,j) in pairs:
        others=[c for c in range(K) if c not in (i,j)]
        local=[v for v in L if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
        # map to pair-space integer: (block_i << 3) | block_j
        pairvals=set()
        for v in local:
            bi=(v>>(3*(K-1-i)))&7; bj=(v>>(3*(K-1-j)))&7
            pairvals.add((bi<<3)|bj)
        fs=frozenset(pairvals)
        match_split = fs in splitsets
        match_nonsplit = fs in set(nonsplit6)
        nonsplit_idx = nonsplit6.index(fs) if match_nonsplit else None
        print(f"  pair({i},{j}): local size {len(local)} pair-image size {len(fs)} "
              f"in ZC203-pair-census: {fs in pair_mx}  split:{match_split}  "
              f"nonsplit:{match_nonsplit}{f' (nonsplit6[{nonsplit_idx}])' if match_nonsplit else ''}")
