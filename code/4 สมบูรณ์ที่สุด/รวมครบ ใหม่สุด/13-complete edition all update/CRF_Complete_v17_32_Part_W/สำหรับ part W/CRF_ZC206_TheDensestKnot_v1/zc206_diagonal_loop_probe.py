from itertools import combinations, permutations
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
n=2*K; lags=[]
for piv in combinations(range(n),4):
    free=[c for c in range(n) if c not in piv]
    fp=[(r,c) for r,p in enumerate(piv) for c in free if c>p]
    for mask in range(1<<len(fp)):
        rows=[0]*4
        for r,p in enumerate(piv): rows[r]|=1<<(n-1-p)
        for bi,(r,c) in enumerate(fp):
            if mask>>bi&1: rows[r]|=1<<(n-1-c)
        if all(qbeta(rows[i],rows[j])==0 for i in range(4) for j in range(i+1,4)):
            lags.append(tuple(rows))
psc=[7<<(3*(K-1-i)) for i in range(K)]
def span(rows):
    S={0}
    for g in [qmode[r] for r in rows]+psc: S|={s^g for s in S}
    return S
def onlyon(v,keep): return all(((v>>(3*(K-1-i)))&7)==0 for i in range(K) if i not in keep)
bips=[]
for r in range(1,K):
    for S in combinations(range(K),r):
        Sc=tuple(i for i in range(K) if i not in S)
        if S<Sc: bips.append((set(S),set(Sc)))
b1cls=[]
for rows in lags:
    L=span(rows); nsep=0
    for S,Sc in bips:
        a=sum(1 for v in L if onlyon(v,S)); b=sum(1 for v in L if onlyon(v,Sc))
        if a*b==len(L): nsep+=1
    if nsep==0: b1cls.append(frozenset(L))
c162=[L for L in b1cls
      if tuple(sorted(sum(1 for v in L if onlyon(v,{i,j})) for i,j in combinations(range(K),2)))
         ==(8,8,8,8,8,8)]
print(f"162 class: {len(c162)}")
def permc(v,p):
    out=0
    for i in range(K):
        out|=((v>>(3*(K-1-i)))&7)<<(3*(K-1-p[i]))
    return out
singles=[L for L in c162 if all(frozenset(permc(v,p) for v in L)==L for p in permutations(range(K)))]
print(f"S4-fixed (singleton orbits): {len(singles)} (expect 6)")

print("\n=== KO2: diagonal restriction of each singleton ===")
FULL=7
for idx,L in enumerate(singles):
    D=sorted(b for b in range(8) if (b<<9|b<<6|b<<3|b) in L)
    print(f"  singleton {idx+1}: diagonal D = {D}  |D|={len(D)}  middle-level(|D|=4): {len(D)==4}")
# compare against ZC200 size-2 orbits
o2=[{frozenset([0,1,2,4]),frozenset([3,5,6,7])},{frozenset([0,3,5,6]),frozenset([1,2,4,7])}]
print("\n  ZC200 size-2 orbit members:", [[sorted(x) for x in o] for o in o2])
hits=0
for L in singles:
    D=frozenset(b for b in range(8) if (b<<9|b<<6|b<<3|b) in L)
    if any(D in o for o in o2): hits+=1
print(f"  singletons whose diagonal lies in a ZC200 size-2 orbit: {hits}/6")
print(f"  KO2 link survives: {hits==6}")

print("\n=== the 3+3 substructure inside the 6 singletons (new) ===")
full=[];half=[]
for L in singles:
    D=frozenset(b for b in range(8) if (b<<9|b<<6|b<<3|b) in L)
    (full if len(D)==8 else half).append((L,D))
print(f"  |D|=8 : {len(full)}    |D|=4 : {len(half)}")
print(f"  the three |D|=4 diagonals: {[sorted(D) for _,D in half]}")
# are those three D's a single orbit under S_3 axis permutations?
def pax(x,p):
    o=0
    for i in range(3):
        if x>>i&1: o|=1<<p[i]
    return o
from itertools import permutations as PM
Ds=[D for _,D in half]
orb={frozenset(pax(x,p) for x in Ds[0]) for p in PM(range(3))}
print(f"  S_3-orbit of the first: {[sorted(x) for x in orb]}")
print(f"  all three are one S_3 orbit: {set(map(frozenset,Ds))==orb}")
# each contains centre {0,7}?
print(f"  every |D|=4 diagonal contains 0 and 7 (centre): "
      f"{all(0 in D and 7 in D for D in Ds)}")
# is each D a subGROUP (closed under xor)?
print(f"  each |D|=4 diagonal closed under XOR (a subgroup): "
      f"{all(all((x^y) in D for x in D for y in D) for D in Ds)}")
print(f"  => the three are the three T_i-like 2-dim subspaces containing the centre")
