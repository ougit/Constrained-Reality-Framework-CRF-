"""
INDEPENDENT verification of the addendum's headline claim.
My own pre-registered KG1/KG2 from before the limit; no external result assumed.

KG1 single-carrier local content, on the b=1 class.
KG2 pair-content profile, on the b=1 class.
CLAIM UNDER TEST (external): k=4 b=1 class of 1134 splits 972 + 162 under KG2.
If my count differs -> the addendum is REFUSED.
"""
from itertools import combinations
def b1f(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v):
    pu,pv=parts(u),parts(v); return sum(b1f(pu[i],pv[i]) for i in range(K))%2
rep=[0,1,2,4]; code={0:0,1:1,2:2,4:3,7:0,6:1,5:2,3:3}
def q_to_mode(q):
    m=0
    for i in range(K):
        c=(q>>(2*(K-1-i)))&3; m|=rep[c]<<(3*(K-1-i))
    return m
NQ=1<<(2*K); qmode=[q_to_mode(q) for q in range(NQ)]
def qbeta(x,y): return beta(qmode[x],qmode[y])
n=2*K
lags=[]
for piv in combinations(range(n),4):
    free=[c for c in range(n) if c not in piv]
    freepos=[(r,c) for r,p in enumerate(piv) for c in free if c>p]
    for mask in range(1<<len(freepos)):
        rows=[0]*4
        for r,p in enumerate(piv): rows[r]|=1<<(n-1-p)
        for bi,(r,c) in enumerate(freepos):
            if mask>>bi&1: rows[r]|=1<<(n-1-c)
        if all(qbeta(rows[i],rows[j])==0 for i in range(4) for j in range(i+1,4)):
            lags.append(tuple(rows))
print(f"maximal contexts: {len(lags)} (expect 2295)")
psc=[7<<(3*(K-1-i)) for i in range(K)]
def span_modes(rows):
    S={0}
    for g in [qmode[r] for r in rows]+psc:
        S|={s^g for s in S}
    return S
bips=[]
for r in range(1,K):
    for S in combinations(range(K),r):
        Sc=tuple(i for i in range(K) if i not in S)
        if S<Sc: bips.append((set(S),set(Sc)))
def onlyon(v,keep):
    return all(((v>>(3*(K-1-i)))&7)==0 for i in range(K) if i not in keep)
from collections import Counter
b1class=[]
for rows in lags:
    L=span_modes(rows)
    nsep=0
    for S,Sc in bips:
        a=sum(1 for v in L if onlyon(v,S)); b=sum(1 for v in L if onlyon(v,Sc))
        if a*b==len(L): nsep+=1
    if nsep==0: b1class.append(L)
print(f"b=1 (fully entangled) class: {len(b1class)} (expect 1134)")
kg1=Counter(); kg2=Counter()
for L in b1class:
    kg1[tuple(sorted(sum(1 for v in L if onlyon(v,{i})) for i in range(K)))]+=1
    kg2[tuple(sorted(sum(1 for v in L if onlyon(v,{i,j})) for i,j in combinations(range(K),2)))]+=1
print(f"\nKG1 (single-carrier content) profiles: {dict(kg1)}")
print(f"KG2 (pair content) profiles: {dict(kg2)}")
print(f"\nCLAIM 972/162 -> observed split: {sorted(kg2.values(), reverse=True)}")

# --- extend: S_4 carrier-permutation orbits on the 162 and the 972
import itertools
def permute(v,p):
    out=0
    for i in range(K):
        blade=(v>>(3*(K-1-i)))&7
        out|=blade<<(3*(K-1-p[i]))
    return out
cls={ 'A972':[], 'B162':[] }
for L in b1class:
    prof=tuple(sorted(sum(1 for v in L if onlyon(v,{i,j})) for i,j in combinations(range(K),2)))
    (cls['A972'] if prof==(4,4,4,4,8,8) else cls['B162']).append(frozenset(L))
for name,lst in cls.items():
    S=set(lst); seen=set(); orbits=[]
    for L in lst:
        if L in seen: continue
        orb={frozenset(permute(v,p) for v in L) for p in itertools.permutations(range(K))}
        orb&=S
        orbits.append(len(orb)); seen|=orb
    from collections import Counter as C2
    print(f"\n{name}: size {len(lst)}, S4-orbits {len(orbits)}, sizes {dict(C2(orbits))}")
    print(f"  stabilizer orders = 24/size : {sorted({24//s for s in orbits})}")
    print(f"  orbit sizes sum to class : {sum(orbits)==len(lst)}")
