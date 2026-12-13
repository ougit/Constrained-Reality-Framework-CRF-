#!/usr/bin/env python3
"""zc171_modecheck.py -- is the mode-level lock REAL, or an artefact of my
argmax sector assignment?

The main probe assigned each node to m = argmax_d P[i,d] and averaged phases
within the sector. That assignment was MY choice, not ZC107's. If the hard
argmax is what forces r_mode -> 1, the result is mine, not the engine's.

Guard already in hand: the bare toy-8 (no assignment) also locks. This adds a
THIRD reading -- soft, D_KL-weighted membership -- and a FOURTH -- random fixed
assignment. If the lock survives all three assignments AND the assignment-free
toy, it is the engine's, not the estimator's.

PRE-COMMITTED (PWA-19):
  ROBUST : r_mode -> 1 at the ZC107 sub-threshold regime under ALL THREE
           assignments (argmax, soft, random) -> the lock is the engine's;
           GAP-ZC167-01 CLOSED stands.
  ARTEFACT : soft or random assignment FLOORS (r_mode ~ 0.354, does not climb)
             while argmax locks -> the lock was the argmax; I built the answer;
             the closure is withdrawn and re-opened.
"""
import numpy as np, json, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15
N_MODES=8; FLOOR=1/np.sqrt(N_MODES)

def r_modes_all(Phi, P, rng_fixed):
    """return r under three assignments: argmax, soft(D_KL-weighted), random."""
    N=len(Phi)
    # argmax
    sect=np.argmax(P,axis=1)
    def collapse(weights):
        # weights: (N, n_modes) membership; mode phasor = weighted mean of e^{iPhi}
        z=(weights.T @ np.exp(1j*Phi))           # (n_modes,)
        w=weights.sum(axis=0)+EPS
        zn=z/w
        active=weights.sum(axis=0)>0
        if active.sum()==0: return np.nan
        ph=zn[active]/(np.abs(zn[active])+EPS)
        return float(abs(np.mean(ph)))
    # A) argmax hard membership
    Wa=np.zeros((N,N_MODES)); Wa[np.arange(N),sect]=1.0
    rA=collapse(Wa)
    # B) soft membership = P itself (each node distributed over sectors by P)
    rB=collapse(P)
    # C) random fixed assignment (same every call via rng_fixed)
    Wc=np.zeros((N,N_MODES)); Wc[np.arange(N),rng_fixed]=1.0
    rC=collapse(Wc)
    return rA,rB,rC

def run(N,k,gain,seed,budget):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N)
    rows=np.arange(N)[:,None]
    fixed=np.random.default_rng(seed+7).integers(0,N_MODES,size=N)  # random assign
    A,B,C=[],[],[]
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        if s>=budget-200:
            a,b,c=r_modes_all(Phi,P,fixed); A.append(a);B.append(b);C.append(c)
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
    return np.mean(A),np.mean(B),np.mean(C)

print(f"floor 1/sqrt8 = {FLOOR:.4f}\n")
print(f"{'gain':>5} {'~Keff/Kc':>9} | {'argmax':>8} {'soft(P)':>8} {'random':>8} | verdict")
print('-'*58)
KC=0.0637
res={}
for gain in (2.76, 8.0, 25.0):
    rr=[run(500,20,gain,sd,2000) for sd in (12345,999)]
    a=np.mean([x[0] for x in rr]); b=np.mean([x[1] for x in rr]); c=np.mean([x[2] for x in rr])
    res[gain]=(a,b,c)
    locks=all(x>0.9 for x in (a,b,c))
    floors=any(abs(x-FLOOR)<0.1 for x in (a,b,c))
    vd='ALL LOCK' if locks else ('SOME FLOOR' if floors else 'mixed')
    print(f"{gain:>5.2f} {gain*0.05*0.05/KC:>9.3f} | {a:>8.3f} {b:>8.3f} {c:>8.3f} | {vd}")
    sys.stdout.flush()

a,b,c=res[2.76]
print()
if all(x>0.9 for x in (a,b,c)):
    print(">>> ROBUST: sub-threshold lock survives argmax, soft, AND random")
    print("    assignment. The lock is the ENGINE'S, not the estimator's.")
    print("    GAP-ZC167-01 CLOSED stands.")
elif abs(b-FLOOR)<0.1 or abs(c-FLOOR)<0.1:
    print(">>> ARTEFACT: a non-argmax assignment FLOORS. The lock was the")
    print("    argmax choice. Closure WITHDRAWN, GAP-ZC167-01 reopened.")
else:
    print(">>> PARTIAL: report; the assignment matters and must be pinned to")
    print("    ZC107's own definition before closing.")
json.dump({str(g):res[g] for g in res}, open('/home/claude/zc171_modecheck.json','w'), indent=1, default=str)
