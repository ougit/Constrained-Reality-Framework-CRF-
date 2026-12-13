"""
Diagonal Z2xB3 (order 96, same local automorphism on all 5 carriers)
combined with S5 (order 120) -> combined group order 11520, applied to
the K=5 486-class (the direct analogue of what was done at K=4 in
FIND-ZC205-06/zc205_972_orbit96.py, order 2304 there).
"""
import pickle, time
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_buckets_final.pkl','rb') as f:
    buckets = pickle.load(f)

K=5
target_key = tuple([32]*10)
rows_486 = buckets[target_key]
print(f"class size: {len(rows_486)} (expect 486)")

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]
rep=[0,1,2,4]
def q_to_mode(q):
    m=0
    for i in range(K):
        c=(q>>(2*(K-1-i)))&3
        m|=rep[c]<<(3*(K-1-i))
    return m
NQ=1<<(2*K); qmode=[q_to_mode(q) for q in range(NQ)]
psc=[7<<(3*(K-1-i)) for i in range(K)]

MODE_POOL = list(range(1<<(3*K)))
def intern(x): return MODE_POOL[x]

def span_modes(rows):
    gens=[intern(qmode[r]) for r in rows]+[intern(p) for p in psc]
    S={intern(0)}
    for g in gens: S |= {intern(s^g) for s in S}
    return S

print("materialising contexts...")
t0=time.time()
contexts_486 = [frozenset(span_modes(rows)) for rows in rows_486]
print(f"done ({time.time()-t0:.1f}s)")

# --- full local isometry group of beta1, order 96 ---
pts=list(range(8))
autos=[]
for perm in permutations(pts):
    ok=True
    for a in pts:
        for b in pts:
            if beta1(perm[a],perm[b])!=beta1(a,b): ok=False; break
        if not ok: break
    if ok: autos.append(perm)
print(f"|Z2 x B3| = {len(autos)}")

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return intern(out)
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)

def diag_mode(v, phi):
    out=0
    for i in range(K):
        b=(v>>(3*(K-1-i)))&7
        out |= phi[b]<<(3*(K-1-i))
    return intern(out)
def diag_context(L, phi): return frozenset(diag_mode(v,phi) for v in L)

S5 = list(permutations(range(K)))
phis = [{i:p[i] for i in range(8)} for p in autos]
print(f"combined group order: {len(S5)*len(phis)}")

def apply_g(L, perm, phi):
    return diag_context(permute_context(L,perm), phi)

def full_orbit(L):
    orb=set()
    for perm in S5:
        Lp = permute_context(L,perm)
        for phi in phis:
            orb.add(diag_context(Lp,phi))
    return orb

t0=time.time()
remaining = set(contexts_486)
orbits = []
while remaining:
    seed = next(iter(remaining))
    orb = full_orbit(seed)
    orbits.append(orb)
    remaining -= orb
    print(f"  orbit {len(orbits)}: size {len(orb)}, {len(remaining)} remaining, {time.time()-t0:.1f}s")
print(f"\norbit decomposition done in {time.time()-t0:.1f}s")

sizes_list = sorted(len(o) for o in orbits)
print(f"number of orbits: {len(orbits)}")
print(f"orbit sizes: {sizes_list}")
print(f"sum: {sum(sizes_list)}  matches 486: {sum(sizes_list)==486}")
GROUP_ORDER = len(S5)*len(phis)
stab_counts = Counter(GROUP_ORDER//s for s in sizes_list)
print(f"stabiliser orders -> orbit count: {dict(sorted(stab_counts.items(), reverse=True))}")

print("\n=== verify: is the size-6 orbit exactly the 6 original S5-fixed points? ===")
S5_only_orbits = []
remaining_s5 = set(contexts_486)
while remaining_s5:
    seed = next(iter(remaining_s5))
    orb = {permute_context(seed,p) for p in S5}
    S5_only_orbits.append(orb)
    remaining_s5 -= orb
s5_fixed = set()
for o in S5_only_orbits:
    if len(o)==1:
        s5_fixed |= o
print(f"original S5-fixed set size: {len(s5_fixed)}")

size6_orbit = next(o for o in orbits if len(o)==6)
print(f"combined-group size-6 orbit size: {len(size6_orbit)}")
print(f"EXACT MATCH (same 6 contexts): {size6_orbit == s5_fixed}")

if size6_orbit != s5_fixed:
    print(f"overlap: {len(size6_orbit & s5_fixed)} / 6")

print("\n=== full structural analysis of the order-1920 stabiliser ===")
seed6 = next(iter(size6_orbit))
stab = []
for perm in S5:
    Lp = permute_context(seed6, perm)
    for phi in phis:
        if diag_context(Lp, phi) == seed6:
            stab.append((perm, phi))
print(f"stabiliser order: {len(stab)} (expect 1920)")

perms_in_stab = set(p for p,ph in stab)
print(f"distinct S5-perms in stabiliser: {len(perms_in_stab)}")
print(f"is it the FULL S5 (120)? {len(perms_in_stab)==120}")

# phi-only stabiliser (perm = identity)
identity_perm = tuple(range(K))
phi_only_stab = [phi for phi in phis if diag_context(seed6, phi) == seed6]
print(f"\nphi-only stabiliser (perm=identity): {len(phi_only_stab)}")
perm_only_stab = [p for p in S5 if permute_context(seed6, p) == seed6]
print(f"perm-only stabiliser (phi=identity): {len(perm_only_stab)}")
print(f"product: {len(phi_only_stab)*len(perm_only_stab)} vs full stabiliser {len(stab)}")

# element-order signature of the phi-only part
def compose8(p,q): return tuple(p[q[i]] for i in range(8))
def order_of8(g):
    e=tuple(range(8)); cur=tuple(range(8)); n=0
    while True:
        cur=compose8(cur,g); n+=1
        if cur==e: return n
phi_orders = [order_of8(tuple(phi[i] for i in range(8))) for phi in phi_only_stab]
print(f"\nphi-only-stab element orders: {dict(Counter(phi_orders))}")

# does the phi-only-stab include the S3-axis-permutation subgroup (order 6)?
def bitperm3(x, sigma):
    out=0
    for i in range(3):
        if (x>>sigma[i])&1: out|=(1<<i)
    return out
s3_images = []
for sigma in permutations(range(3)):
    img = tuple(bitperm3(x,sigma) for x in range(8))
    s3_images.append(img)
phi_only_as_tuples = [tuple(phi[i] for i in range(8)) for phi in phi_only_stab]
s3_in_stab = [s for s in s3_images if s in phi_only_as_tuples]
print(f"\nS3 axis-permutation elements found in phi-only-stab: {len(s3_in_stab)} / 6")
