"""
ZC205 probe: the THIRD carrier. Continues ZC202 (the sensor) and ZC203
(one=atom, two=9 split + 6 non-split).

Three carriers -> three bipartitions A|BC, B|AC, C|AB.
For each maximal order-independent context, record which cuts it splits across.

PRE-COMMITTED KILLS (read once, after):
KM1 enumerate which split-PATTERNS occur over the 3 cuts. The pattern
    "splits across exactly two cuts" is the one a monogamy-type constraint
    would forbid. If it OCCURS, no such constraint exists -> ending (b).
KM2 the all-three-split class must equal the fully-product contexts
    (T_i (x) T_j (x) T_k). If the count is not 3^3=27, the split test is wrong.
KM3 if every pattern occurs with no forbidden one, report NO structure.
KM4 counts must sum to the total number of maximal contexts (consistency).
Exact integers. No RNG.
"""
from itertools import combinations
def b1(a,b,d=3): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
def A_(v): return (v>>6)&7
def B_(v): return (v>>3)&7
def C_(v): return v&7
def beta3(u,v): return (b1(A_(u),A_(v))+b1(B_(u),B_(v))+b1(C_(u),C_(v)))%2

N=512
rad=[v for v in range(N) if all(beta3(v,w)==0 for w in range(N))]
print(f"modes {N}, radical size {len(rad)} = {[bin(r) for r in rad]}")
radset=set(rad)
# quotient
reps=[];seen=set()
for v in range(N):
    cs=frozenset(v^r for r in rad)
    if cs not in seen: seen.add(cs); reps.append(min(cs))
reps.sort(); qi={v:i for i,v in enumerate(reps)}
nq=len(reps); print(f"quotient size {nq}")
def canon(v):
    for r in rad:
        if (v^r) in qi: return qi[v^r]
def qadd(i,j): return canon(reps[i]^reps[j])
def qb(i,j): return beta3(reps[i],reps[j])
nzq=[i for i in range(nq) if i!=0]

# enumerate Lagrangians (dim-3 isotropic subspaces) of the quotient
lags=set()
for a in nzq:
    for b in nzq:
        if b<=a or qb(a,b): continue
        ab=qadd(a,b)
        for c in nzq:
            if c in (a,b,ab) or qb(a,c) or qb(b,c): continue
            S={0,a,b,ab,c,qadd(a,c),qadd(b,c),qadd(ab,c)}
            if len(S)==8 and all(qb(x,y)==0 for x in S for y in S):
                lags.add(frozenset(S))
print(f"maximal contexts (Lagrangians of the quotient): {len(lags)}")

def lift(L):
    out=set()
    for i in L:
        for r in rad: out.add(reps[i]^r)
    return frozenset(out)

# cut masks: V_S = modes supported only on the copies in S
def supp_only(v, keep):
    if 'A' not in keep and A_(v): return False
    if 'B' not in keep and B_(v): return False
    if 'C' not in keep and C_(v): return False
    return True
cuts=[('A','BC'),('B','AC'),('C','AB')]
def splits(Lf, X, Y):
    px=[v for v in Lf if supp_only(v,X)]
    py=[v for v in Lf if supp_only(v,Y)]
    return len(px)*len(py)==len(Lf)

# fully product contexts
T=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(b1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        T.append(frozenset(S))
prod3=set()
for X in T:
    for Y in T:
        for Z in T:
            prod3.add(frozenset((x<<6)|(y<<3)|z for x in X for y in Y for z in Z))

from collections import Counter
pat=Counter(); examples={}
fullprod=0
for L in lags:
    Lf=lift(L)
    p=tuple(1 if splits(Lf,X,Y) else 0 for X,Y in cuts)
    pat[p]+=1
    if Lf in prod3: fullprod+=1
    examples.setdefault(p,Lf)
print("\n=== KM1: which split patterns occur? (A|BC, B|AC, C|AB) ===")
for p in sorted(pat, reverse=True):
    tag={(1,1,1):'fully separable',(0,0,0):'entangled across every cut (GHZ-type)'}.get(p,
         'one cut separable' if sum(p)==1 else 'TWO cuts separable')
    print(f"  {p} : {pat[p]:>4}   {tag}")
print(f"\n  patterns with exactly two 1s present? "
      f"{any(sum(p)==2 for p in pat)}   <- KM1")
print(f"  KM2: all-three-split count {pat.get((1,1,1),0)} ; "
      f"fully-product contexts {fullprod} ; equal: {pat.get((1,1,1),0)==fullprod}")
print(f"  KM4: total {sum(pat.values())} == {len(lags)} : {sum(pat.values())==len(lags)}")
