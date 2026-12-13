"""
Step 19: same K=5 classification as before, but this time STORE the actual
lag-rows (not just counts) bucketed by KG2 profile, so downstream steps
(S5-orbit decomposition) have real contexts to work with. Uses the cached
75735 lags -- no re-enumeration of Step 14's RREF search.
"""
import pickle, time, os, sys
from itertools import combinations
from collections import Counter, defaultdict

STATE_FILE = '/home/claude/k5_bucket_state.pkl'
TIME_BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 250

with open('/home/claude/k5_lags_final.pkl','rb') as f:
    lags = pickle.load(f)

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
pairs=list(combinations(range(K),2))

if os.path.exists(STATE_FILE):
    with open(STATE_FILE,'rb') as f:
        state = pickle.load(f)
    idx = state['idx']
    buckets = defaultdict(list, state['buckets'])
    b1_total = state['b1_total']
    print(f"RESUMING from context {idx}/{len(lags)}, b1_total so far={b1_total}, "
          f"bucket sizes so far: {[(k,len(v)) for k,v in buckets.items()]}")
else:
    idx = 0
    buckets = defaultdict(list)
    b1_total = 0
    print("STARTING FRESH")

t0 = time.time()
n = len(lags)
while idx < n:
    rows = lags[idx]
    L = span_modes(rows)
    sup = {v: support(v) for v in L}
    sepsets = []
    for S, Sc in bip:
        a = sum(1 for v in L if all(sup[v][i] == 0 for i in Sc))
        b = sum(1 for v in L if all(sup[v][i] == 0 for i in S))
        if a * b == len(L): sepsets.append(S)
    parent = list(range(K))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for i in range(K):
        for j in range(i + 1, K):
            sep = any((i in S) != (j in S) for S in sepsets)
            if not sep:
                pi_, pj_ = find(i), find(j)
                if pi_ != pj_: parent[pi_] = pj_
    nblocks = len({find(i) for i in range(K)})
    if nblocks == 1:
        b1_total += 1
        prof = []
        for (i, j) in pairs:
            vals = set((parts(v)[i], parts(v)[j]) for v in L)
            prof.append(len(vals))
        key = tuple(sorted(prof))
        buckets[key].append(rows)   # store lag-rows only (cheap); context is
                                     # reconstructible via span_modes(rows)
    idx += 1
    if idx % 500 == 0 and (time.time() - t0) > TIME_BUDGET:
        with open(STATE_FILE, 'wb') as f:
            pickle.dump({'idx': idx, 'buckets': dict(buckets), 'b1_total': b1_total}, f)
        print(f"CHECKPOINT: idx={idx}/{n} b1_total={b1_total} elapsed_this_call={time.time()-t0:.1f}s")
        sys.exit(0)

elapsed = time.time() - t0
with open(STATE_FILE, 'wb') as f:
    pickle.dump({'idx': idx, 'buckets': dict(buckets), 'b1_total': b1_total, 'FINISHED': True}, f)
with open('/home/claude/k5_buckets_final.pkl','wb') as f:
    pickle.dump(dict(buckets), f)
print(f"ALL DONE: total lags={n}  b1_total={b1_total}  (this call took {elapsed:.1f}s)")
for key,v in sorted(buckets.items(), key=lambda x:-len(x[1])):
    print(f"  {key}: {len(v)}")
