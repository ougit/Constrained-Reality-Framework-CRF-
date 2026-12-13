#!/usr/bin/env python3
"""the 'last resistance' -- author's naked-eye OBS across 168-170: a quantity
falling, then bouncing once, then falling long. Physics (critical slowing, tied
to tau/budget) or artefact (instrument dying near its edge, tied to the grid)?

Test: tau*K*lambda_2 vs N at several budgets, examined in tau/budget units,
2 independent seeds. A bounce fixed in tau/budget = physics. A bounce that
drifts with budget or vanishes across seeds = artefact/noise.
"""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15; SYNC=0.90

def run(N,k,gain,seed,budget):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    kls=[]; lam=[]; tau=None
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        if s in (50,150,250):
            W=np.zeros((N,N)); W[rows,idx]=Knb; W=0.5*(W+W.T)
            deg=W.sum(axis=1); dm=np.where(deg>0,1/np.sqrt(deg),0)
            L=np.eye(N)-(dm[:,None]*W*dm[None,:])
            lam.append(float(np.sort(np.linalg.eigvalsh(L))[1]))
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(Phi[idx]-Phi[:,None]),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,dim)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        mass=1.0+lt*KAPPA; klm=Knb.mean(axis=1)
        tn=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tn>(1-np.exp(-klm/D0))*np.sqrt(mass)
        if fire.any():
            tgt=P[idx[fire]].mean(axis=1)
            P[fire]=np.maximum(np.array([rng.dirichlet(a) for a in (tgt+EPS0)/EPS0]),EPS)
            lt[fire]+=1
        kls.append(klm.mean())
        if tau is None and abs(np.mean(np.exp(1j*Phi)))>SYNC: tau=s+1
    return tau, float(np.mean(kls[:200])), float(np.mean(lam))

k=20; Ns=[75,100,150,200,300,400]; gain=16
print("product tau*K*lam2 vs N, fine N-grid, gain=16, 2 seeds")
print(f"{'N':>4} | " + " ".join(f"s{sd}      " for sd in (12345,999)) + "| tau/bud")
print('-'*52)
BUD=1200
prods={sd:[] for sd in (12345,999)}; taus=[]
for N in Ns:
    row=[]
    for sd in (12345,999):
        t,mk,l2=run(N,k,gain,sd,BUD)
        if t is None: t=BUD
        p=t*(0.05*gain*mk)*l2
        prods[sd].append(p); row.append(p)
        if sd==12345: taus.append(t)
    print(f"{N:>4} | " + " ".join(f"{v:7.4f}" for v in row) + f"| {taus[-1]/BUD:.3f}")
    sys.stdout.flush()

# find non-monotone points (bounce) per seed
def bounces(v):
    b=[]
    for i in range(1,len(v)-1):
        if v[i]>v[i-1] and v[i]>v[i+1]: b.append((Ns[i],'bump'))
        if v[i]<v[i-1] and v[i]<v[i+1]: b.append((Ns[i],'dip'))
    return b
print("\nnon-monotone points:")
for sd in (12345,999):
    print(f"  seed {sd}: {bounces(prods[sd])}")
b1=set(x[0] for x in bounces(prods[12345]))
b2=set(x[0] for x in bounces(prods[999]))
shared=b1&b2
print(f"\nshared across BOTH seeds: {sorted(shared) if shared else 'NONE'}")
if not shared:
    print(">>> KILL/NULL: no bounce survives 2 seeds. It was seed noise.")
else:
    print(f">>> bounce at N={sorted(shared)} in both seeds -- check tau/budget stability next.")
