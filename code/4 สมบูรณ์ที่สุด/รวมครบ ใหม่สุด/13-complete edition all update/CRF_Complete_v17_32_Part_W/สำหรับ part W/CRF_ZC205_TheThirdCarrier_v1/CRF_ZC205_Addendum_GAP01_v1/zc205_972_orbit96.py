"""
Orbit decomposition of the 972-set under the COMBINED group
G = S4 (carrier permutation) x Diag(Z2 x B3) (same local-axis automorphism
applied identically to all 4 carriers), order 24*96 = 2304.

This directly extends FIND-ZC205-02/03 (which only used S4, order 24) to
the full local symmetry now identified in KC-ZC205-03a's closure.

Diagonal application is the natural choice: it's exactly the operation
already validated for the 2-carrier (ZC203) case (same phi on both slots
of beta_pair), extended to all 4 carriers of beta_k4 = sum_i beta1(part_i).
Commutes with S4 by construction (verified below), so G is a direct product.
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
print(f"local group |Z2 x B3| = {len(autos)}")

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
set972=[L for L in b1_contexts if content_profile(L)==(32,32,64,64,64,64)]
set162=[L for L in b1_contexts if content_profile(L)==(32,32,32,32,32,32)]
print(f"972-set: {len(set972)}   162-set: {len(set162)}")

# --- transformations ---
def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)

def diag_mode(v, phi):
    out=0
    for i in range(K):
        b=(v>>(3*(K-1-i)))&7
        out|=phi[b]<<(3*(K-1-i))
    return out
def diag_context(L, phi): return frozenset(diag_mode(v,phi) for v in L)

S4=list(permutations(range(K)))

# sanity: commute?
sampleL = set972[0]
for perm in S4[:3]:
    for phi_perm in autos[:3]:
        phi={i:phi_perm[i] for i in range(8)}
        a = diag_context(permute_context(sampleL,perm),phi)
        b = permute_context(diag_context(sampleL,phi),perm)
        assert a==b, "S4 and Diag(Z2xB3) do not commute!"
print("S4 and Diag(Z2xB3) actions commute (sampled): OK")

# build full 2304-element transform list as functions (perm, phi)
phis = [{i:p[i] for i in range(8)} for p in autos]
def apply_group(L, perm, phi):
    return diag_context(permute_context(L,perm), phi)

def orbit_of(L):
    orb=set()
    for perm in S4:
        Lp = permute_context(L,perm)
        for phi in phis:
            orb.add(diag_context(Lp,phi))
    return orb

def orbits_of(elements):
    remaining=set(elements)
    orbits=[]
    while remaining:
        seed=next(iter(remaining))
        orb=orbit_of(seed)
        orbits.append(orb)
        remaining-=orb
    return orbits

print("\ncomputing 972-set orbits under G = S4 x Diag(Z2xB3), order 2304 ...")
orb972 = orbits_of(set972)
sizes972 = sorted(len(o) for o in orb972)
print(f"number of orbits: {len(orb972)}")
print(f"orbit sizes: {sizes972}")
print(f"sum: {sum(sizes972)}  matches 972: {sum(sizes972)==972}")
from collections import Counter
stab972 = Counter(2304//s for s in sizes972)
print(f"stabilizer orders (2304/orbit_size) -> count: {dict(sorted(stab972.items()))}")

print("\n" + "="*70)
print("972-set orbit under Diag(Z2xB3) ALONE (order 96, no S4 permutation)")
print("="*70)
def orbit_of_diag_only(L):
    orb=set()
    for phi in phis:
        orb.add(diag_context(L,phi))
    return orb
def orbits_of_diag_only(elements):
    remaining=set(elements)
    orbits=[]
    while remaining:
        seed=next(iter(remaining))
        orb=orbit_of_diag_only(seed)
        orbits.append(orb)
        remaining-=orb
    return orbits

orb972_diag = orbits_of_diag_only(set972)
sizes972_diag = sorted(len(o) for o in orb972_diag)
print(f"number of orbits: {len(orb972_diag)}")
print(f"orbit sizes: {sizes972_diag}")
print(f"sum: {sum(sizes972_diag)}  matches 972: {sum(sizes972_diag)==972}")
from collections import Counter
stab972_diag = Counter(96//s for s in sizes972_diag)
print(f"stabilizer orders (96/orbit_size) -> count: {dict(sorted(stab972_diag.items()))}")

print("\n162-set orbit under Diag(Z2xB3) ALONE (order 96):")
orb162_diag = orbits_of_diag_only(set162)
sizes162_diag = sorted(len(o) for o in orb162_diag)
print(f"number of orbits: {len(orb162_diag)}")
print(f"orbit sizes: {sizes162_diag}")
print(f"sum: {sum(sizes162_diag)}  matches 162: {sum(sizes162_diag)==162}")
stab162_diag = Counter(96//s for s in sizes162_diag)
print(f"stabilizer orders (96/orbit_size) -> count: {dict(sorted(stab162_diag.items()))}")
