"""
Resumable K=5 Lagrangian enumeration. Checkpoints (pivot_idx, mask_offset,
lags, checks) to disk every ~200000 checks and whenever the time budget is
about to expire, so it can be re-invoked across many tool calls until done.
"""
from itertools import combinations
import time, pickle, os, sys

STATE_FILE = '/home/claude/k5_state.pkl'
TIME_BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 250

def beta1(a,b):
    return (bin(a).count('1')*bin(b).count('1')-bin(a&b).count('1'))%2

K=5
n=2*K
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
cols=list(range(n))
pivot_list = list(combinations(cols,K))

if os.path.exists(STATE_FILE):
    with open(STATE_FILE,'rb') as f:
        state = pickle.load(f)
    pivot_idx = state['pivot_idx']
    mask_offset = state['mask_offset']
    lags = state['lags']
    checks = state['checks']
    print(f"RESUMING from pivot {pivot_idx}/{len(pivot_list)}, mask_offset={mask_offset}, "
          f"lags so far={len(lags)}, checks so far={checks:,}")
else:
    pivot_idx = 0
    mask_offset = 0
    lags = []
    checks = 0
    print("STARTING FRESH")

t0 = time.time()
done = False

while pivot_idx < len(pivot_list):
    piv = pivot_list[pivot_idx]
    free=[c for c in cols if c not in piv]
    freepos=[]
    for r,p in enumerate(piv):
        for c in free:
            if c>p: freepos.append((r,c))
    nmask = 1<<len(freepos)
    for mask in range(mask_offset, nmask):
        rows=[0]*K
        for r,p in enumerate(piv): rows[r]|=1<<(n-1-p)
        for bi,(r,c) in enumerate(freepos):
            if mask>>bi&1: rows[r]|=1<<(n-1-c)
        if all(qbeta(rows[i],rows[j])==0 for i in range(K) for j in range(i+1,K)):
            lags.append(tuple(rows))
        checks+=1
        if checks % 500000 == 0 and (time.time()-t0) > TIME_BUDGET:
            with open(STATE_FILE,'wb') as f:
                pickle.dump({'pivot_idx':pivot_idx,'mask_offset':mask+1,'lags':lags,'checks':checks}, f)
            elapsed=time.time()-t0
            print(f"CHECKPOINT: pivot {pivot_idx}/{len(pivot_list)} mask {mask+1}/{nmask} "
                  f"checks={checks:,} lags={len(lags)} elapsed_this_call={elapsed:.1f}s")
            sys.exit(0)
    pivot_idx += 1
    mask_offset = 0
    with open(STATE_FILE,'wb') as f:
        pickle.dump({'pivot_idx':pivot_idx,'mask_offset':0,'lags':lags,'checks':checks}, f)

# fully done
elapsed=time.time()-t0
print(f"ALL DONE: total checks={checks:,} total lags={len(lags)} (this call took {elapsed:.1f}s)")
with open('/home/claude/k5_lags_final.pkl','wb') as f:
    pickle.dump(lags, f)
with open(STATE_FILE,'wb') as f:
    pickle.dump({'pivot_idx':pivot_idx,'mask_offset':0,'lags':lags,'checks':checks,'FINISHED':True}, f)
