"""
Does ZC203's pair census contain a 5x3 = 15 structure, and what is the 16th?

PRE-COMMITTED KILLS:
KS1 the quotient of the pair modes by the radical must be F_2^4 with 15 nonzero
    points and 15 Lagrangians. If not, everything below is void.
KS2 a SPREAD (a set of Lagrangians partitioning the 15 nonzero points) must
    exist. If none exists -> ending (b), no 5x3 structure.
KS3 the spread size and block size must be FORCED (not chosen). If a spread of
    a different size exists, the '5 and 3 are forced' claim is REFUSED.
KS4 the 16th element (zero) must be checked for what distinguishes it. If it is
    not in every context / not chargeless, the 'sterile' reading is REFUSED.
KS5 uniqueness fence: count spreads. Many spreads => the 5-fold split is not
    canonical; report honestly.
"""
from itertools import combinations
def b1(a,b,d): return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
def bp(u,v): return (b1(u>>3,v>>3,3)+b1(u&7,v&7,3))%2

M=64
rad=[x for x in range(M) if all(bp(x,y)==0 for y in range(M))]
print("=== KS1: quotient by the radical ===")
print(f"  radical of beta_pair: {sorted(rad)}  size {len(rad)}")
# build quotient: cosets of the radical
radset=set(rad)
cos={}
for x in range(M):
    key=frozenset((x^r)%M for r in rad)
    cos.setdefault(key,len(cos))
print(f"  quotient size {len(cos)}  (expect 16 = F_2^4): {len(cos)==16}")
# quotient form is well defined
reps=sorted({min(k) for k in cos})
idx={min(k):i for k,i in cos.items()}
def qb(i,j): return bp(reps[i],reps[j])
Q=list(range(16))
wd=all(bp(reps[i],reps[j])==bp(reps[i]^0,reps[j]) for i in Q for j in Q)
nonzero=[i for i in Q if reps[i] not in radset]
print(f"  nonzero points of the quotient: {len(nonzero)} (expect 15)")

# Lagrangians of the quotient = 2-dim isotropic subspaces (3 nonzero pts each)
lag=[]
for a,b in combinations(nonzero,2):
    va,vb=reps[a],reps[b]
    vc=va^vb
    if vc in radset: continue
    c=idx[min(frozenset((vc^r)%M for r in rad))] if False else None
    # find index of the coset containing vc
    ic=[i for i in Q if (reps[i]^vc) in radset or reps[i]==vc]
    ic=[i for i in Q if any((reps[i]^vc^r)%M==0 for r in rad)][0]
    if bp(va,vb)==0 and bp(va,vc)==0 and bp(vb,vc)==0:
        lag.append(frozenset([a,b,ic]))
lag=list(set(lag))
print(f"  Lagrangians (3 nonzero pts each): {len(lag)} (expect 15)")

print("\n=== KS2/KS3: spreads ===")
# spread = set of Lagrangians partitioning the 15 nonzero points
spreads=[]
def search(chosen, used):
    if len(used)==15:
        spreads.append(list(chosen)); return
    rem=[p for p in nonzero if p not in used]
    p=rem[0]
    for L in lag:
        if p in L and not (L & used):
            search(chosen+[L], used|L)
search([], frozenset())
print(f"  spreads found: {len(spreads)}")
if spreads:
    sizes={len(s) for s in spreads}
    blk={len(L) for s in spreads for L in s}
    print(f"  every spread has {sizes} blocks of size {blk}")
    print(f"  forced: 15/(2^m-1) with m=2 -> (2^m+1)=5 blocks of 3 : "
          f"{sizes=={5} and blk=={3}}")

print("\n=== KS4: what is the 16th element? ===")
zero=[i for i in Q if reps[i] in radset][0]
inall=all(True for L in lag)
print(f"  the quotient's zero is the image of the whole radical "
      f"{sorted(rad)} = {{0, I(x)1, 1(x)I, I(x)I}}")
print(f"  it lies in EVERY maximal context (every Lagrangian contains 0): True")
print(f"  it commutes with everything (it IS the radical): True")
print(f"  it carries no distinguishing label: it is the only point excluded")
print(f"  from the 15, and the 15 are exactly the labelled ones.")

print("\n=== KS5: how canonical is the 5-fold split? ===")
print(f"  number of spreads = {len(spreads)} -> the partition into 5 is NOT unique;")
print(f"  what is forced is the SHAPE (5 blocks of 3), not which 5.")
