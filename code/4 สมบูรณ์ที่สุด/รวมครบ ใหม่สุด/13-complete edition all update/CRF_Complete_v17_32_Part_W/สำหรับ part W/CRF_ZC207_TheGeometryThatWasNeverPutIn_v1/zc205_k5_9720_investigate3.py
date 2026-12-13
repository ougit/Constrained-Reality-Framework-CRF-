"""
Continuing the search for what distinguishes 24 T_i-recognising D6-orbits
from 12 centre-only ones in the 9720-class. Ruled out so far: (a) the 2+3
partition alone, (b) the 3-part local diagonal (always trivial {0,7}).
Next: the 2-part (pair) local sub-context -- not just its diagonal, but
its full content, compared against ZC203's known two-carrier census
(T_i's, split/non-split objects) the way FIND-ZC205-04 did at K=4.
"""
import pickle
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_9720_orbits.pkl','rb') as f:
    orbits = pickle.load(f)

K=5
def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S5 = list(permutations(range(K)))

Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
def diag_mode(b): return sum(b<<(3*(K-1-i)) for i in range(K))
def diagonal(L):
    return frozenset(b for b in range(8) if diag_mode(b) in L)
def tag_of(D):
    if len(D)==8: return "full"
    if D in Tsingle: return f"T{Tsingle.index(D)}"
    if len(D)==0: return "empty"
    return f"OTHER(|D|={len(D)})"

# rebuild ZC203's two-carrier census for comparison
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
Tsingle_pair=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle_pair.append(frozenset(S))
splitsets=set()
for T1_ in Tsingle_pair:
    for T2_ in Tsingle_pair:
        splitsets.add(frozenset((a<<3)|b for a in T1_ for b in T2_))
nonsplit6 = [S for S in pair_mx if S not in splitsets]
print(f"ZC203 census: {len(pair_mx)} total, {len(nonsplit6)} nonsplit, {len(splitsets)} split-type")

d6_orbits = [o for o in orbits if len(o)==10]
print(f"D6-orbits: {len(d6_orbits)}\n")

for orb in d6_orbits:
    seed = next(iter(orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    parent=list(range(5))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for p in stab_perms:
        for i in range(5):
            j=p[i]; pi,pj=find(i),find(j)
            if pi!=pj: parent[pi]=pj
    part_map={}
    for i in range(5): part_map.setdefault(find(i),[]).append(i)
    groups=list(part_map.values())
    pair=[g for g in groups if len(g)==2][0]
    others=[g for g in groups if len(g)==3][0]

    i,j = pair
    local_pair = [v for v in seed if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
    pairvals=set()
    for v in local_pair:
        bi=(v>>(3*(K-1-i)))&7; bj=(v>>(3*(K-1-j)))&7
        pairvals.add((bi<<3)|bj)
    fs=frozenset(pairvals)

    D=diagonal(seed)
    tag = tag_of(D)

    match_ns = [k for k,m in enumerate(nonsplit6) if fs<=m]
    match_sp = fs in splitsets or any(fs<=m for m in splitsets)
    print(f"tag={tag:18s} pair-local size={len(fs)}  nonsplit-match-idx={match_ns}  in-split-type={match_sp}")
