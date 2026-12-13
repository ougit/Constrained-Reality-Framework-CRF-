"""
Step 25 (memory-fixed): same as before, but interns mode-integers through a
shared lookup table so identical values across contexts reuse ONE Python
int object instead of ~30M separate allocations (this is what OOM-killed
the previous attempt: 29160 contexts x 1024 elements each, non-interned).
"""
import pickle, time, sys
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_buckets_final.pkl','rb') as f:
    buckets = pickle.load(f)

K=5
target_key = tuple([32,32]+[64]*8)
rows_29160 = buckets[target_key]
print(f"class size: {len(rows_29160)} (expect 29160)")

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

# --- interning pool: all mode-integers live in [0, 2^15), pre-allocate once ---
MODE_POOL = list(range(1<<(3*K)))
def intern(x): return MODE_POOL[x]

def span_modes(rows):
    gens=[intern(qmode[r]) for r in rows]+[intern(p) for p in psc]
    S={intern(0)}
    for g in gens:
        S |= {intern(s^g) for s in S}
    return S

t0=time.time()
print("materialising contexts (interned)...")
contexts = [frozenset(span_modes(rows)) for rows in rows_29160]
print(f"done ({time.time()-t0:.1f}s)")
print(f"approx unique int objects in pool: {len(MODE_POOL)} (vs {29160*1024:,} naive)")

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return intern(out)
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S5 = list(permutations(range(K)))

t0=time.time()
remaining = set(contexts)
orbits = []
while remaining:
    seed = next(iter(remaining))
    orb = {permute_context(seed,p) for p in S5}
    orbits.append(orb)
    remaining -= orb
    if len(orbits) % 200 == 0:
        print(f"  ...{len(orbits)} orbits so far, {len(remaining)} contexts remaining, {time.time()-t0:.1f}s")
print(f"orbit decomposition done in {time.time()-t0:.1f}s")

sizes_list = sorted(len(o) for o in orbits)
print(f"\nnumber of orbits: {len(orbits)}")
print(f"orbit size distribution: {dict(sorted(Counter(sizes_list).items()))}")
print(f"sum: {sum(sizes_list)}  matches 29160: {sum(sizes_list)==29160}")
stab_counts = Counter(120//s for s in sizes_list)
print(f"stabiliser orders -> orbit count: {dict(sorted(stab_counts.items(), reverse=True))}")

with open('/home/claude/k5_29160_orbits.pkl','wb') as f:
    pickle.dump(orbits, f)

print("\n=== identify top stabiliser type (order 8, 36 orbits) ===")
def compose(p,q): return tuple(p[q[i]] for i in range(K))
def order_of(g):
    e=tuple(range(K)); cur=tuple(range(K)); n=0
    while True:
        cur=compose(cur,g); n+=1
        if cur==e: return n

top_orbits = [o for o in orbits if len(o)==15]
rep_orb = top_orbits[0]
seed = next(iter(rep_orb))
stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
orders = sorted(order_of(p) for p in stab_perms)
print(f"stab order {len(stab_perms)}: element orders {dict(Counter(orders))}")
print(f"stab perms: {stab_perms}")
