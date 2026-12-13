"""
KC-ZC205-04b: characterize the order-256 stabilizer of the two size-9
orbits in the 972-set under G = S4 x Diag(Z2xB3), order 2304 = 2^8 * 3^2.
256 = 2^8 exactly -- so this stabilizer, if genuine, IS a full Sylow-2
subgroup of G (index 9 = 3^2, the complementary factor).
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
print(f"972-set: {len(set972)}")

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
phis=[{i:p[i] for i in range(8)} for p in autos]

def apply_g(L, perm, phi):
    return diag_context(permute_context(L,perm), phi)

def full_orbit(L):
    orb=set()
    for perm in S4:
        Lp=permute_context(L,perm)
        for phi in phis: orb.add(diag_context(Lp,phi))
    return orb

# find a size-9 orbit
remaining=set(set972)
size9_orbits=[]
while remaining:
    seed=next(iter(remaining))
    orb=full_orbit(seed)
    if len(orb)==9: size9_orbits.append((seed,orb))
    remaining-=orb
print(f"size-9 orbits found: {len(size9_orbits)}")

seed,orb = size9_orbits[0]
print(f"orbit size: {len(orb)}")

# compute the FULL stabilizer of seed (all (perm,phi) with apply_g(seed,perm,phi)==seed)
stab = []
for perm in S4:
    for phi in phis:
        if apply_g(seed,perm,phi)==seed:
            stab.append((perm,phi))
print(f"stabilizer order: {len(stab)} (expect 256)")

# structure: how many distinct perms appear in the stabilizer? how many distinct phis?
perms_in_stab = set(p for p,ph in stab)
phis_in_stab_idx = set(autos.index(tuple(ph[i] for i in range(8))) for p,ph in stab)
print(f"distinct S4-perms appearing in stabilizer: {len(perms_in_stab)}")
print(f"distinct local-autos appearing in stabilizer: {len(phis_in_stab_idx)}")
print(f"perms: {sorted(perms_in_stab)}")

# is the stabilizer of the form {perms in some subgroup H<=S4} x {full local-96}? or smaller?
# check: for perm=identity, how many phi alone stabilize seed?
phi_only_stab = [phi for phi in phis if diag_context(seed,phi)==seed]
print(f"\nphi-only stabilizer (perm=identity): {len(phi_only_stab)}")
perm_only_stab = [perm for perm in S4 if permute_context(seed,perm)==seed]
print(f"perm-only stabilizer (phi=identity): {len(perm_only_stab)}")
print(f"product of these two: {len(phi_only_stab)*len(perm_only_stab)}  vs full stabilizer 256")

def compose(p,q): return tuple(p[q[i]] for i in range(4))
def order_of(g):
    e=(0,1,2,3); cur=(0,1,2,3); n=0
    while True:
        cur=compose(cur,g); n+=1
        if cur==e: return n
orders=[order_of(p) for p in perms_in_stab]
print('\nperm-subgroup (order8) element orders:', sorted(orders))
print('matches D4 signature {1,2,2,2,2,2,4,4}?', sorted(orders)==[1,2,2,2,2,2,4,4])

partition = {frozenset({0,1}), frozenset({2,3})}
matches_partition = all({frozenset({p[0],p[1]}), frozenset({p[2],p[3]})} == partition for p in perms_in_stab)
print('all 8 perms stabilize the {{0,1},{2,3}} partition:', matches_partition)

print('\nphi-only-stab size:', len(phi_only_stab))
def compose8(p,q): return tuple(p[q[i]] for i in range(8))
def order_of8(g):
    e=tuple(range(8)); cur=tuple(range(8)); n=0
    while True:
        cur=compose8(cur,g); n+=1
        if cur==e: return n
phi_orders=[]
for phi in phi_only_stab:
    g=tuple(phi[i] for i in range(8))
    phi_orders.append(order_of8(g))
from collections import Counter
print('phi-only-stab element order distribution:', dict(sorted(Counter(phi_orders).items())))
import itertools
abelian=True
for phi1,phi2 in itertools.islice(itertools.product(phi_only_stab,repeat=2), 500):
    g1=tuple(phi1[i] for i in range(8)); g2=tuple(phi2[i] for i in range(8))
    if compose8(g1,g2)!=compose8(g2,g1): abelian=False; break
print('phi-only-stab abelian (sampled 500 pairs):', abelian)

# does phi-only-stab contain the central radical-flip (0<->7)?
radical_flip = tuple(7-x if x in (0,7) else x for x in pts)
contains_central = radical_flip in [tuple(phi[i] for i in range(8)) for phi in phi_only_stab]
print('contains the central pseudoscalar-flip generator:', contains_central)
