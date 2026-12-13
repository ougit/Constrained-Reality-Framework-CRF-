"""
k=4 carriers. PRE-COMMITTED KILLS:
KQ1 total maximal contexts must equal prod_{i=1..4}(2^i+1) = 2295.
KQ2 fully separable must equal 3^4 = 81.
KQ3 PREDICTION (registered before running): if a context's finest product
    partition has b blocks, the number of separable bipartitions must be
    2^(b-1)-1. So the observed values must lie in {0,1,3,7} and NEVER in
    {2,4,5,6}. If any forbidden value occurs, the law is REFUSED.
KQ4 class counts predicted from composition:
    1|1|1|1 = 3^4 = 81
    2|1|1   = C(4,2)*6*3^2 = 324
    2|2     = 3*6*6 = 108
    3|1     = 4*54*3 = 648
    4       = 2295 - 1161 = 1134
    Any mismatch refuses the compositional reading.
Exact integers. No RNG.
"""
from itertools import combinations
def b1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
K=4
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v):
    pu,pv=parts(u),parts(v)
    return sum(b1(pu[i],pv[i]) for i in range(K))%2

# quotient: per copy, blades mod {0,7} -> reps {0,1,2,4} coded 0,1,2,3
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
def qxor(x,y):
    # xor in the quotient = xor of codes componentwise? verify via modes
    m=qmode[x]^qmode[y]
    out=0
    for i in range(K):
        blade=(m>>(3*(K-1-i)))&7
        out|=code[blade]<<(2*(K-1-i))
    return out
print(f"quotient size {NQ} (expect 2^8=256): {NQ==256}")

# enumerate dim-4 isotropic subspaces via RREF over F_2^8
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
print(f"KQ1: maximal contexts found {len(lags)}  expect 2295 : {len(lags)==2295}")

# lift to mode space and classify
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
print(f"bipartitions: {len(bip)} (expect 7)")

from collections import Counter
sepcount=Counter(); blocks=Counter()
for rows in lags:
    L=span_modes(rows)
    sup={v:support(v) for v in L}
    nsep=0; sepsets=[]
    for S,Sc in bip:
        a=sum(1 for v in L if all(sup[v][i]==0 for i in Sc))
        b=sum(1 for v in L if all(sup[v][i]==0 for i in S))
        if a*b==len(L): nsep+=1; sepsets.append(S)
    sepcount[nsep]+=1
    # finest partition: union-find on carriers linked when NOT separable alone
    parent=list(range(K))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for S,Sc in bip:
        a=sum(1 for v in L if all(sup[v][i]==0 for i in Sc))
        b=sum(1 for v in L if all(sup[v][i]==0 for i in S))
        if a*b!=len(L):
            pass
    # blocks = finest partition into separable factors: merge i,j if no
    # separable bipartition separates them
    sepby={}
    for S in sepsets: sepby[frozenset(S)]=1
    for i in range(K):
        for j in range(i+1,K):
            sep=any((i in S)!=(j in S) for S in sepsets)
            if not sep:
                pi,pj=find(i),find(j)
                if pi!=pj: parent[pi]=pj
    blocks[len({find(i) for i in range(K)})]+=1
print(f"\nKQ3: observed #separable bipartitions -> {dict(sorted(sepcount.items()))}")
print(f"  forbidden values {{2,4,5,6}} present? "
      f"{any(v in sepcount for v in (2,4,5,6))}")
print(f"  all observed in {{0,1,3,7}} = 2^(b-1)-1 : "
      f"{set(sepcount)<= {0,1,3,7}}")
print(f"\nblock counts b -> {dict(sorted(blocks.items()))}")
print(f"KQ2: fully separable (b=4) = {blocks.get(4,0)}  expect 81 : {blocks.get(4,0)==81}")
print("\nKQ4 predicted vs observed by block count:")
pred={4:81,3:324,2:108+648,1:1134}
print(f"  b=4 (1|1|1|1): {blocks.get(4,0)} vs 81")
print(f"  b=3 (2|1|1)  : {blocks.get(3,0)} vs 324")
print(f"  b=2 (2|2 or 3|1): {blocks.get(2,0)} vs {108+648}")
print(f"  b=1 (4-way)  : {blocks.get(1,0)} vs 1134")
print(f"  total {sum(blocks.values())}")
