"""
Follow-up to Step 22: what distinguishes the 24 T_i-recognising D6-orbits
of the 9720-class from the 12 centre-only ones? D6 (order 12, sig
{1:1,2:7,3:2,6:2}) matches S2 x S3 exactly -- the stabiliser of a 2+3
partition of the 5 carriers. Identify which 2+3 partition each orbit's
stabiliser corresponds to, and cross-tabulate against the diagonal tag.
"""
import pickle
from itertools import combinations, permutations
from collections import Counter

with open('/home/claude/k5_9720_orbits.pkl','rb') as f:
    orbits = pickle.load(f)

K=5
def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
def parts(v): return [(v>>(3*(K-1-i)))&7 for i in range(K)]

def permute_mode(v,perm):
    p=parts(v); newp=[0]*K
    for i in range(K): newp[perm[i]]=p[i]
    out=0
    for i in range(K): out|=newp[i]<<(3*(K-1-i))
    return out
def permute_context(L,perm): return frozenset(permute_mode(v,perm) for v in L)
S5 = list(permutations(range(K)))

Tsingle=[]
for cand in combinations(range(8),4):
    S=set(cand)
    if 0 in S and all(beta1(x,y)==0 for x in S for y in S) and all((x^y) in S for x in S for y in S):
        Tsingle.append(frozenset(S))
def diag_mode(b): return sum(b<<(3*(K-1-i)) for i in range(K))
def diagonal(L):
    return frozenset(b for b in range(8) if diag_mode(b) in L)
def tag_of(D):
    if len(D)==8: return "full"
    if D in Tsingle: return f"T{Tsingle.index(D)}"
    if len(D)==0: return "empty"
    return f"OTHER(|D|={len(D)})"

d6_orbits = [o for o in orbits if len(o)==10]
print(f"D6-orbits: {len(d6_orbits)}")

results = []
for orb in d6_orbits:
    seed = next(iter(orb))
    stab_perms = [p for p in S5 if permute_context(seed,p)==seed]
    # identify the 2-subset moved independently of the 3-subset:
    # find orbits of {0..4} under the stabiliser action
    parent = list(range(5))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for p in stab_perms:
        for i in range(5):
            j = p[i]
            pi,pj = find(i), find(j)
            if pi!=pj: parent[pi]=pj
    part_map = {}
    for i in range(5): part_map.setdefault(find(i), []).append(i)
    partition = tuple(sorted(tuple(sorted(v)) for v in part_map.values()))
    D = diagonal(seed)
    tag = tag_of(D)
    results.append((partition, tag))

print("\ncross-tabulation: partition-of-{0..4} vs diagonal tag")
by_partition = {}
for partition, tag in results:
    by_partition.setdefault(partition, Counter())[tag]+=1
for partition, counter in sorted(by_partition.items()):
    print(f"  partition {partition}: {dict(counter)}")

print("\noverall tag counts:", dict(Counter(tag for _,tag in results)))
print("distinct partitions seen:", len(by_partition))
