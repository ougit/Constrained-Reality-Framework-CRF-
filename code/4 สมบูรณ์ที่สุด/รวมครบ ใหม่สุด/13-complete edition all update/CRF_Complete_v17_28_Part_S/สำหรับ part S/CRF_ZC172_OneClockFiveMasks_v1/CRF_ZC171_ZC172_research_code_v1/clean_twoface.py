#!/usr/bin/env python3
"""The author's question: the 0.19 was inserted with no intent to make two-face,
so why did it produce a STRUCTURED split (ratio growing with N) instead of noise?
A constant multiplier scales uniformly -> constant ratio. A ratio that CHANGES
with N means something N-dependent lives in Kc that the multiplier merely exposed.

Test it WITHOUT any of my mappings: measure two clocks DIRECTLY on the same run.
  t_phase = first sweep r crosses 0.9        (phase-face)
  t_count = first sweep cumulative R-events per node crosses a fixed level
            (count-face -- a DIFFERENT clock, ZC144's three-time-faces)
If t_count/t_phase grows with N, stable across seeds -> two faces are REAL,
measured directly, no inserted constant. The 0.19 accidentally pointed at it.
If the ratio is flat/noise -> one face; the split was the multiplier alone.
"""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15

def run(N,k,gain,seed,budget,count_level=3.0):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    t_phase=None; t_count=None
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
        r=abs(np.mean(np.exp(1j*Phi)))
        if t_phase is None and r>0.9: t_phase=s+1
        # count-face: mean cumulative R-events per node crosses count_level
        if t_count is None and lt.mean()>=count_level: t_count=s+1
    return (t_phase or budget, t_count or budget)

print("two clocks measured DIRECTLY, no mapping, no inserted constant. gain=8\n")
print(f"{'N':>4} {'seed':>5} | {'t_phase':>8} {'t_count':>8} | ratio count/phase")
print('-'*50)
BUD=2000
byN={}
for N in (100,200,400):
    for sd in (12345,999,777):
        tp,tc=run(N,20,8,sd,BUD)
        rat=tc/tp
        byN.setdefault(N,[]).append(rat)
        print(f"{N:>4} {sd:>5} | {tp:>8.0f} {tc:>8.0f} | {rat:>6.2f}")
        sys.stdout.flush()

print("\nratio count/phase by N (mean over 3 seeds):")
means=[]
for N in sorted(byN):
    m=np.mean(byN[N]); sd=np.std(byN[N])
    means.append((N,m))
    print(f"  N={N}: {m:.3f} +- {sd:.3f}")
r0=means[0][1]; r1=means[-1][1]
print(f"\n  ratio trend: N100={r0:.2f} -> N400={r1:.2f}  ({r1/r0:.2f}x change)")
if r1>r0*1.25 and all(np.std(byN[N])/np.mean(byN[N])<0.4 for N in byN):
    print("\n>>> CONFIRM-TWO-FACE-CLEAN: count-face and phase-face diverge with N,")
    print("    measured directly. Two time-faces are REAL (COR-ZC144-01). The 0.19")
    print("    accidentally exposed a true N-dependent gap between clocks.")
elif abs(r1-r0)<0.2*r0:
    print("\n>>> KILL-CLEAN: ratio flat in N. One face. The split was the multiplier.")
else:
    print("\n>>> AMBIGUOUS: trend present but noisy. Report, do not conclude.")
