"""
Diagonal-read the top (D4-stabiliser, order 8) orbits of the 29160-class,
and test FIND-ZC207-07/08's hub(3)+partner{0,4,5} rule.
"""
import pickle
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_29160_orbits.pkl','rb') as f:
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
splitsets=set()
for T1_ in Tsingle:
    for T2_ in Tsingle:
        splitsets.add(frozenset((a<<3)|b for a in T1_ for b in T2_))
nonsplit6 = [S for S in pair_mx if S not in splitsets]

top_orbits = [o for o in orbits if len(o)==15]
print(f"top (D4-stabiliser) orbits: {len(top_orbits)}")

def compose(p,q): return tuple(p[q[i]] for i in range(K))

tag_counts = Counter()
for orb in top_orbits:
    seed = next(iter(orb))
    D = diagonal(seed)
    tag = tag_of(D)
    tag_counts[tag]+=1
print(f"\ndiagonal tag distribution across 36 top orbits: {dict(tag_counts)}")

# now check the D4-fixed carrier's role, and hub/partner test on the moving 4-carrier D4 part
print("\n=== hub/partner test on the 4-carrier D4-part (excluding the D4-fixed carrier) ===")
for orb in top_orbits[:5]:
    seed = next(iter(orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    fixed_carrier = [i for i in range(5) if all(p[i]==i for p in stab_perms)]
    D = diagonal(seed)
    tag = tag_of(D)
    print(f"  fixed carrier: {fixed_carrier}  tag={tag}")

print("\n=== full hub/partner cross-tab for all 36 top orbits ===")
crosstab = {}
for orb in top_orbits:
    seed = next(iter(orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    fixed_carrier = [i for i in range(5) if all(p[i]==i for p in stab_perms)][0]
    moving = [i for i in range(5) if i != fixed_carrier]
    D = diagonal(seed)
    tag = tag_of(D)

    # pair-content test: try each pair among the moving 4 carriers, find nonsplit match
    best_matches = set()
    for i,j in combinations(moving,2):
        others = [c for c in range(5) if c not in (i,j)]
        local = [v for v in seed if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
        pairvals=set()
        for v in local:
            bi=(v>>(3*(K-1-i)))&7; bj=(v>>(3*(K-1-j)))&7
            pairvals.add((bi<<3)|bj)
        fs=frozenset(pairvals)
        matches = tuple(sorted(k for k,m in enumerate(nonsplit6) if fs<=m))
        if matches: best_matches.add(matches)

    key = (fixed_carrier, frozenset(best_matches))
    crosstab.setdefault((frozenset(best_matches),), Counter())[tag] += 1

for k,v in sorted(crosstab.items(), key=lambda x: str(x[0])):
    print(f"  matches={k}: {dict(v)}")
