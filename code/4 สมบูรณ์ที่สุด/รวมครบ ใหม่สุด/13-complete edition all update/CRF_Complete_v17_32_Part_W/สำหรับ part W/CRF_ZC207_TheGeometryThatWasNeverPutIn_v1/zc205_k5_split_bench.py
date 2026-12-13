"""
Benchmark per-context cost of b=1 classification + pair-content profile at
K=5, using the cached 75735 lags, before committing to a full multi-call run.
"""
import pickle, time
from itertools import combinations

with open('/home/claude/k5_lags_final.pkl','rb') as f:
    lags = pickle.load(f)
print(f"loaded {len(lags)} lags")

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2
K=5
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
def support(v): return tuple(1 if (v>>(3*(K-1-i)))&7 else 0 for i in range(K))
bip=[]
for r in range(1,K):
    for S in combinations(range(K),r):
        Sc=tuple(i for i in range(K) if i not in S)
        if S<Sc: bip.append((set(S),set(Sc)))
print(f"bipartitions to check per context: {len(bip)}")
pairs=list(combinations(range(K),2))
print(f"pairs to check per context: {len(pairs)}")

t0=time.time()
sample=lags[:200]
results=[]
for rows in sample:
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
    nblocks=len({find(i) for i in range(K)})
    prof=None
    if nblocks==1:
        prof=[]
        for (i,j) in pairs:
            vals=set((parts(v)[i],parts(v)[j]) for v in L)
            prof.append(len(vals))
    results.append((nblocks,prof))
elapsed=time.time()-t0
print(f"\n{len(sample)} contexts processed in {elapsed:.2f}s -> {len(sample)/elapsed:.1f} contexts/sec")
total_est = len(lags)/(len(sample)/elapsed)
print(f"estimated total time for all {len(lags)}: {total_est:.0f}s = {total_est/60:.1f} min")
b1count = sum(1 for nb,p in results if nb==1)
print(f"b=1 in sample: {b1count}/{len(sample)}")
