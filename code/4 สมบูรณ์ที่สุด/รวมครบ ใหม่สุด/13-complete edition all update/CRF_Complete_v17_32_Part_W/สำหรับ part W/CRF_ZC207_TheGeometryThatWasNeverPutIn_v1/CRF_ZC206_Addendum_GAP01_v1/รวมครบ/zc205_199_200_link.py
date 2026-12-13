"""
Connecting thread: ZC199 defines beta(A,B)=|A||B|-|A cap B| mod 2 on the
8 blades of Cl(3,0) (THM-ZC199-02), radical = centre = {empty, [3]} = {0,7}
in integer blade-encoding -- EXACTLY beta1 and its radical from today's
session. ZC200 then acts on the 70 middle-level (k=4-of-8) objects with
"the carrier's own symmetry group S_3 x <tau> x <sigma_2>, order 24" and
finds 9 orbits (sizes 2,2,6,6,6,12,12,12,12), closed via cell-vector+b
(THM-ZC200-02).

Today's session found the TRUE full isometry group of this SAME beta is
order 96 (Z2 x B3), not 24. Question: is ZC200's order-24 group actually
a subgroup of today's order-96 group (same underlying object, just not
exhaustively searched back then)? And if so, what happens to the 9-orbit
structure under the FULL group?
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
print(f"today's full isometry group order: {len(autos)}")

# tau = parity swap = multiply-by-pseudoscalar = XOR by 7 (grade complement)
tau = tuple(x^7 for x in pts)
print(f"tau (XOR-by-7, grade complement) is in the group: {tau in autos}")

# is tau literally the same as our previously-identified central radical-flip? yes by construction
def compose(p,q): return tuple(p[q[i]] for i in pts)
central = all(compose(tau,g)==compose(g,tau) for g in autos)
print(f"tau is central in the full 96-group: {central}")

# S3: bit-permutations of the 3 axes (already shown subgroup of the 96)
def bitperm3(x, sigma):
    out=0
    for i in range(3):
        if (x>>sigma[i])&1: out|=(1<<i)
    return out
S3_imgs = [tuple(bitperm3(x,s) for x in pts) for s in permutations(range(3))]
print(f"S3 (axis permutations) subgroup, all in the 96-group: {all(g in autos for g in S3_imgs)}")

# ---- build the 70 middle-level (4-of-8) objects ----
objs = [frozenset(c) for c in combinations(range(8),4)]
print(f"\nmiddle-level objects: {len(objs)}")

def apply_perm_to_set(S, perm): return frozenset(perm[x] for x in S)

def orbits_under(group_elems, universe):
    remaining=set(universe)
    orbits=[]
    while remaining:
        seed=next(iter(remaining))
        orb={apply_perm_to_set(seed,g) for g in group_elems}
        orbits.append(orb)
        remaining -= orb
    return orbits

# ZC200's group: generate S3 x <tau> x <sigma2> -- we don't have sigma2's
# exact definition on hand, so first just check S3 x <tau> (order 12) as a
# calibration point, then the FULL 96-group.
grp12 = set()
for s in S3_imgs:
    grp12.add(s)
    grp12.add(compose(tau,s))
print(f"\n|S3 x <tau>| = {len(grp12)} (expect 12)")
orb12 = orbits_under(grp12, objs)
print(f"orbits under S3 x <tau> alone (order 12): {len(orb12)}, sizes {sorted(len(o) for o in orb12)}")

print(f"\norbits under the FULL order-96 group:")
orb96 = orbits_under(autos, objs)
sizes96 = sorted(len(o) for o in orb96)
print(f"number of orbits: {len(orb96)}, sizes: {sizes96}")
print(f"sum: {sum(sizes96)} (expect 70)")
