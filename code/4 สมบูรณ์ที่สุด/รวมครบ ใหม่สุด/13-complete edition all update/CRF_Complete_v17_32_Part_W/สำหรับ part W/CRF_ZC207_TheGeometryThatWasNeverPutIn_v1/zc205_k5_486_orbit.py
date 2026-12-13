"""
Step 20: S5-orbit decomposition of the K=5, 486-element "all-split" class
(the direct analogue of ZC205's 162-class at K=4).
"""
import pickle
from itertools import combinations, permutations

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
def span_modes(rows):
    gens=[qmode[r] for r in rows]+psc
    S={0}
    for g in gens: S|={s^g for s in S}
    return S

print("materialising contexts (span_modes)...")
contexts_486 = [frozenset(span_modes(rows)) for rows in rows_486]
sizes = {len(c) for c in contexts_486}
print(f"context sizes: {sizes}")

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)

S5 = list(permutations(range(K)))
print(f"|S5| = {len(S5)}")

ctx_set = set(contexts_486)
remaining = set(contexts_486)
orbits = []
while remaining:
    seed = next(iter(remaining))
    orb = {permute_context(seed,p) for p in S5}
    orbits.append(orb)
    remaining -= orb

sizes_list = sorted(len(o) for o in orbits)
print(f"\nnumber of orbits: {len(orbits)}")
print(f"orbit sizes: {sizes_list}")
print(f"sum: {sum(sizes_list)}  matches 486: {sum(sizes_list)==486}")
from collections import Counter
stab_counts = Counter(120//s for s in sizes_list)
print(f"stabiliser orders (120/size) -> count: {dict(sorted(stab_counts.items(), reverse=True))}")

# fixed points (orbit size 1, stabiliser = full S5, order 120)
fixed = [o for o in orbits if len(o)==1]
print(f"\nS5-fixed contexts (orbit size 1): {len(fixed)}")
for o in fixed:
    L = next(iter(o))
    print(f"  |L|={len(L)}")

print("\n=== identify stabiliser subgroup types ===")
def compose(p,q): return tuple(p[q[i]] for i in range(K))
def order_of(g):
    e=tuple(range(K)); cur=tuple(range(K)); n=0
    while True:
        cur=compose(cur,g); n+=1
        if cur==e: return n

for target_size in [5,10,20,30]:
    orb = [o for o in orbits if len(orb) if False][:0]  # placeholder, redo below

# redo cleanly: find one representative orbit per size, get its stabiliser perms
for target_size in [1,5,10,20,30]:
    rep_orb = next(o for o in orbits if len(o)==target_size)
    seed = next(iter(rep_orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    orders = sorted(order_of(p) for p in stab_perms)
    from collections import Counter
    print(f"orbit size {target_size} (stab order {len(stab_perms)}): element orders {dict(Counter(orders))}")
