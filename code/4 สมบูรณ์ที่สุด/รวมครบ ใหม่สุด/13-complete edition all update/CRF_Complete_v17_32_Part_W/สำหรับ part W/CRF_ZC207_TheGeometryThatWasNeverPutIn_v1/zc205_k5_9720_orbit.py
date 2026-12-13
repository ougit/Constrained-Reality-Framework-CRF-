"""
Step 22: S5-orbit decomposition of the K=5, 9720-element "4-split/6-nonsplit"
class, plus diagonal-read of its most-symmetric orbits.
"""
import pickle, time
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_buckets_final.pkl','rb') as f:
    buckets = pickle.load(f)

K=5
target_key = tuple([32]*4+[64]*6)
rows_9720 = buckets[target_key]
print(f"class size: {len(rows_9720)} (expect 9720)")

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

t0=time.time()
print("materialising contexts (span_modes)...")
contexts_9720 = [frozenset(span_modes(rows)) for rows in rows_9720]
sizes = {len(c) for c in contexts_9720}
print(f"context sizes: {sizes}  ({time.time()-t0:.1f}s)")

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)

S5 = list(permutations(range(K)))

t0=time.time()
remaining = set(contexts_9720)
orbits = []
while remaining:
    seed = next(iter(remaining))
    orb = {permute_context(seed,p) for p in S5}
    orbits.append(orb)
    remaining -= orb
print(f"orbit decomposition done in {time.time()-t0:.1f}s")

sizes_list = sorted(len(o) for o in orbits)
print(f"\nnumber of orbits: {len(orbits)}")
print(f"orbit sizes distribution: {dict(sorted(Counter(sizes_list).items()))}")
print(f"sum: {sum(sizes_list)}  matches 9720: {sum(sizes_list)==9720}")
stab_counts = Counter(120//s for s in sizes_list)
print(f"stabiliser orders (120/size) -> count: {dict(sorted(stab_counts.items(), reverse=True))}")

fixed = [o for o in orbits if len(o)==1]
print(f"\nS5-fixed contexts (orbit size 1): {len(fixed)}")

with open('/home/claude/k5_9720_orbits.pkl','wb') as f:
    pickle.dump(orbits, f)

print("\n=== identify stabiliser subgroup types ===")
def compose(p,q): return tuple(p[q[i]] for i in range(K))
def order_of(g):
    e=tuple(range(K)); cur=tuple(range(K)); n=0
    while True:
        cur=compose(cur,g); n+=1
        if cur==e: return n

for target_size in sorted(set(sizes_list)):
    rep_orb = next(o for o in orbits if len(o)==target_size)
    seed = next(iter(rep_orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    orders = sorted(order_of(p) for p in stab_perms)
    print(f"orbit size {target_size} (stab order {len(stab_perms)}): element orders {dict(Counter(orders))}")

print("\n=== diagonal-read the most-symmetric (D6-stabiliser, order-12) orbits ===")
Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))

def diag_mode(b): return sum(b<<(3*(K-1-i)) for i in range(K))
def diagonal(L):
    return frozenset(b for b in range(8) if diag_mode(b) in L)

d6_orbits = [o for o in orbits if len(o)==10]
print(f"D6-stabiliser orbits: {len(d6_orbits)} (expect 36, size 10 each = 360 contexts)")
tag_counts = Counter()
nonconst = 0
for oi, orb in enumerate(d6_orbits):
    reps = list(orb)
    Ds = {diagonal(L) for L in reps}
    const = len(Ds)==1
    if not const:
        nonconst += 1
        continue
    D = next(iter(Ds))
    if len(D)==8: tag="full"
    elif D in Tsingle: tag=f"T{Tsingle.index(D)}"
    elif len(D)==0: tag="empty"
    else: tag=f"OTHER(|D|={len(D)})"
    tag_counts[tag]+=1
print(f"non-constant-diagonal orbits: {nonconst}")
print(f"tag distribution across 36 D6-orbits: {dict(tag_counts)}")
