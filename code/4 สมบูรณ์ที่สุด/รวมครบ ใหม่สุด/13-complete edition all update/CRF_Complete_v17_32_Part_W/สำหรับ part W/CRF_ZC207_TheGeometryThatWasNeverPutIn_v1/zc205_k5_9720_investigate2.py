"""
Follow-up test: does the LOCAL diagonal on just the 3-carrier part of each
D6-orbit's stabilised partition explain the T_i vs centre-only split, where
the full-5-carrier partition alone did not?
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

d6_orbits = [o for o in orbits if len(o)==10]

results=[]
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
    groups = list(part_map.values())
    triple = [g for g in groups if len(g)==3][0]
    pair = [g for g in groups if len(g)==2][0]

    # local sub-context on the 3-part: elements with zero support on the pair,
    # diagonal-read within that 3-part (constant b on all 3 triple-carriers)
    others = pair
    local3 = [v for v in seed if all(((v>>(3*(K-1-c)))&7)==0 for c in others)]
    D3 = frozenset(b for b in range(8)
                    if all(((diag_mode3(b,triple,K) if False else 0)) or True for _ in [0]))
    # build the constant-on-triple mode directly
    def const_triple_mode(b):
        m=0
        for c in triple: m |= b<<(3*(K-1-c))
        return m
    D3 = frozenset(b for b in range(8) if const_triple_mode(b) in set(local3))

    full_D = diagonal(seed)
    tag = tag_of(full_D)
    d3tag = tag_of(D3) if len(D3) in (0,4,8) else f"D3-other(|D3|={len(D3)})"
    results.append((tag, len(D3), d3tag))

print("cross-tab: full-diagonal tag  vs  3-part-local-diagonal size/tag")
for tag, d3size, d3tag in results:
    print(f"  full={tag:12s}  |D3|={d3size}  D3tag={d3tag}")

print()
from collections import Counter
combo_counts = Counter((tag, d3tag) for tag,_,d3tag in results)
print("combo counts:", dict(combo_counts))
