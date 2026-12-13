#!/usr/bin/env python3
"""KILL CHECK: is f_Kc's split from the phase-cluster physics, or the 0.19
constant I inserted? Recover tau_from_Kc using the ACTUAL fitted Kc (no inserted
constant), same runs, 2 seeds. If f_Kc still splits >2x AND ratio still grows
with N -> two time-faces real. If it collapses into the phase cluster -> my
mapping artefact, first-round picture dies entirely.
"""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15; SYNC=0.90

def run(N,k,gain,seed,budget):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    kls=[]; lam=[]; tau=None; r_traj=[]; pv_traj=[]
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
        r=abs(np.mean(np.exp(1j*Phi))); r_traj.append(r)
        pv_traj.append(float(np.var(np.cos(Phi[idx]-Phi[rows]))))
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
        if tau is None and r>SYNC: tau=s+1
    K=0.05*gain*float(np.mean(kls[:200])); l2=float(np.mean(lam))
    return dict(tau=tau or budget, K=K, lam2=l2,
                r=np.array(r_traj), pv=np.array(pv_traj))

def fit_Kc_here(N,k,seed,budget):
    """actual Kuramoto fit r^2=1-Kc/K over a gain ladder -- the REAL Kc,
    no inserted constant."""
    gains=[1.0*1.4**i for i in range(10)]; pts=[]
    for g in gains:
        d=run(N,k,g,seed,budget)
        pts.append((d['K'], d['r'][-40:].mean()))
    sup=[(K,r) for K,r in pts if r>0.30 and K>0]
    if len(sup)<4: return None
    x=np.array([1/K for K,_ in sup]); y=np.array([r**2 for _,r in sup])
    A=np.vstack([x,np.ones_like(x)]).T
    coef,*_=np.linalg.lstsq(A,y,rcond=None)
    return -float(coef[0])   # Kc

print("KILL CHECK: f_Kc from ACTUAL fitted Kc (no inserted 0.19). gain=8, 2 seeds\n")
print(f"{'N':>4} {'seed':>5} | {'tau_meas':>8} {'phase(2046)':>11} {'f_Kc_raw':>9} | ratio")
print('-'*56)
BUD=1500
rows=[]
for N in (100,200,400):
    for sd in (12345,999):
        d=run(N,20,8,sd,BUD)
        Kc=fit_Kc_here(N,20,sd,300)  # Kc from standard budget-300 fit (169's)
        tau_meas=d['tau']; K=d['K']; l2=d['lam2']
        tau_2046=2.046/(K*l2)
        # f_Kc raw: tau = 1/(Kc*lam2), Kc the REAL fitted value, no 0.19
        tau_Kc_raw = 1.0/(Kc*l2) if Kc and Kc>0 else np.nan
        ratio=tau_Kc_raw/tau_meas if not np.isnan(tau_Kc_raw) else np.nan
        rows.append((N,sd,tau_meas,tau_2046,tau_Kc_raw,ratio,Kc))
        print(f"{N:>4} {sd:>5} | {tau_meas:>8.0f} {tau_2046:>11.0f} "
              f"{tau_Kc_raw:>9.0f} | {ratio:>5.2f}")
        sys.stdout.flush()

print("\nverdict:")
ratios=[r[5] for r in rows if not np.isnan(r[5])]
# does f_Kc still split from phase cluster?
splits=[]
for N,sd,tm,t46,tkc,rat,kc in rows:
    phase_cluster=np.mean([tm,t46])
    split = tkc/phase_cluster if phase_cluster>0 else np.nan
    splits.append((N,split))
    print(f"  N={N} s={sd}: f_Kc / phase-cluster = {split:.2f}x   (Kc_fit={kc:.5f})")
# ratio grows with N?
byN={}
for N,s in splits: byN.setdefault(N,[]).append(s)
means=[(N,np.mean(v)) for N,v in sorted(byN.items())]
print(f"\n  split ratio by N: " + ", ".join(f"N{N}:{m:.2f}x" for N,m in means))
grow = means[-1][1]>means[0][1]*1.2
allsplit = all(s>2.0 for _,s in splits)
if allsplit and grow:
    print("\n>>> CONFIRM-TWO-FACE: f_Kc still splits >2x with REAL Kc (no inserted")
    print("    constant), and the split grows with N. Two time-faces are real.")
elif np.mean([s for _,s in splits])<1.25:
    print("\n>>> KILL: with real Kc, f_Kc collapses into the phase cluster.")
    print("    The split was my 0.19 mapping artefact. No two-face. Picture dies.")
else:
    print(f"\n>>> AMBIGUOUS: split present ({np.mean([s for _,s in splits]):.2f}x avg)")
    print("    but N-growth unclear. Report, do not conclude.")
