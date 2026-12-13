#!/usr/bin/env python3
"""Is ratio(count/phase)=0.19 == my multiplier 0.19 a coincidence or structure?
One trajectory per (N,seed) records BOTH clocks at ALL thresholds:
 t_count(level) for level in 1.5,3,6 ; t_phase(S) for SYNC in 0.8,0.9,0.95.
COINCIDENCE: ratio scales with count_level (my arbitrary 3.0 made 0.19).
STRUCTURE: ratio pins to 1-S^2 across levels (0.36/0.19/0.0975 pattern)."""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15

def run(N,k,gain,seed,budget):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    r_t=[]; lt_t=[]
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        r_t.append(abs(np.mean(np.exp(1j*Phi)))); lt_t.append(lt.mean())
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
    return np.array(r_t), np.array(lt_t)

def cross(v,th): 
    i=np.argmax(v>th); return (i+1) if v[i]>th or (v>th).any() and i>0 else (len(v))

N=200; BUD=900; gain=8
levels=[1.5,3.0,6.0]; syncs=[0.80,0.90,0.95]
acc={(L,S):[] for L in levels for S in syncs}
for sd in (12345,999):
    r,lt=run(N,20,gain,sd,BUD)
    for L in levels:
        tc=int(np.argmax(lt>=L))+1 if (lt>=L).any() else BUD
        for S in syncs:
            tp=int(np.argmax(r>S))+1 if (r>S).any() else BUD
            acc[(L,S)].append(tc/tp)
print(f"ratio t_count/t_phase (mean 2 seeds), N={N} gain={gain}\n")
print(f"{'level\\SYNC':>10} | " + " ".join(f"S={S} (1-S^2={1-S*S:.3f})" for S in syncs))
print('-'*66)
for L in levels:
    row=" ".join(f"{np.mean(acc[(L,S)]):.3f}            " for S in syncs)
    print(f"{L:>10} | {row}")
print("\nread: if each COLUMN is ~constant down the rows AND equals 1-S^2 -> STRUCTURE")
print("      if rows scale ~2x with level (1.5->3->6) -> my 3.0 made the 0.19: COINCIDENCE")
