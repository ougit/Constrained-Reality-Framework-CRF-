"""
CLAIM B under the CORRECT group: the order-96 beta1-isometry applied DIAGONALLY
to both carrier slots. Does ZC203's 6 non-split census stratify 1+3+2?
"""
from itertools import permutations, combinations
def b1(a,b): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
# order-96 group of beta1
G=[phi for phi in permutations(range(8)) if all(b1(phi[a],phi[b])==b1(a,b) for a in range(8) for b in range(a+1,8))]
print(f"order-96 group: {len(G)}")

# k=2 non-split contexts (ZC203's 6)
K=2
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
def beta(u,v): return sum(b1(parts(u)[i],parts(v)[i]) for i in range(K))%2
N=64
rad=[v for v in range(N) if all(beta(v,w)==0 for w in range(N))]
reps=[];seen=set()
for v in range(N):
    cs=frozenset(v^r for r in rad)
    if cs not in seen: seen.add(cs); reps.append(min(cs))
reps.sort(); qi={v:i for i,v in enumerate(reps)}
def canon(v):
    for r in rad:
        if (v^r) in qi: return qi[v^r]
nz=[i for i in range(len(reps)) if i]
def qb(i,j): return beta(reps[i],reps[j])
def qadd(i,j): return canon(reps[i]^reps[j])
lags=set()
def dfs(b,s):
    if len(b)==K: lags.add(frozenset(s)); return
    st=b[-1] if b else 0
    for x in nz:
        if x in s or x<=st or any(qb(x,t) for t in s): continue
        dfs(b+[x], s|{qadd(x,t) for t in s}|{x})
dfs([],{0})
def lift(L):
    o=set()
    for i in L:
        for r in rad: o.add(reps[i]^r)
    return o
def onlyon(v,k): return all(((v>>(3*(K-1-i)))&7)==0 for i in range(K) if i not in k)
def sep(L):
    m=lift(L); return sum(1 for v in m if onlyon(v,{0}))*sum(1 for v in m if onlyon(v,{1}))==len(m)
NS=[frozenset(L) for L in lags if not sep(L)]
print(f"ZC203 non-split: {len(NS)}")

# diagonal action of phi on a mode (b_A, b_B) -> (phi(b_A), phi(b_B))
def act_mode(phi,v):
    a,b=(v>>3)&7, v&7
    return (phi[a]<<3)|phi[b]
def act_ctx(phi,L):
    return frozenset(canon(act_mode(phi,v)) for v in lift(L))
NSset=set(NS)
# confirm group preserves the set
ok=all({act_ctx(phi,L) for L in NS}==NSset for phi in G[:20])
print(f"group preserves the 6 (sampled): {ok}")
# orbits
seen=set(); orb=[]
for L in NS:
    if L in seen: continue
    O={act_ctx(phi,L) for phi in G}&NSset
    orb.append(len(O)); seen|=O
print(f"orbit sizes under order-96 diagonal: {sorted(orb)}")
print(f"CLAIM B (1+3+2): {sorted(orb)==[1,2,3]}")
