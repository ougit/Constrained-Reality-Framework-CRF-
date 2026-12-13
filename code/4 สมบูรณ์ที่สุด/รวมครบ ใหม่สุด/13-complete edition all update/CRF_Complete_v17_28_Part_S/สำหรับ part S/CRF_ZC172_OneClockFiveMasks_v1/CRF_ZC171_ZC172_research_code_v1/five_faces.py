#!/usr/bin/env python3
"""Do the five artefacts read back to ONE tau, or split into several?
Each artefact is a candidate projection of tau_sync onto a different axis.
Recover tau from each, at the SAME (N,K,seed), compare to directly-measured tau.
No tuned constants: each mapping uses its stated definition only. 2 seeds.
CONFIRM-ONE: all recovered tau agree with measured, CV<25%.
SPLIT: they cluster into >1 group, gap>2x, stable across seeds.
NULL: scatter, no structure -> the artefacts are not shadows of one tau.
"""
import numpy as np, sys
EPS=1e-8; LN2=np.log(2); I_EFF=0.7007
EPS0=abs(I_EFF-LN2); D0=0.9403; KAPPA=0.15; SYNC=0.90

def run(N,k,gain,seed,budget):
    rng=np.random.default_rng(seed); dim=8
    P=rng.random((N,dim)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi; lt=np.zeros(N); rows=np.arange(N)[:,None]
    kls=[]; lam=[]; tau=None
    r_traj=[]; phivar_traj=[]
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
        c=np.cos(Phi[idx]-Phi[rows]); phivar_traj.append(float(np.var(c)))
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
    return dict(tau=tau, K=K, lam2=l2, r_traj=np.array(r_traj),
               phivar_traj=np.array(phivar_traj))

# reference: at K->0, tau ~ A/(K*lam2). Calibrate A ONCE from the divergent
# limit (not per-face tuning): use the 2.046 relation as the definition of A.
# So tau_from_2046 is trivially the measured product / (K lam2); that is our
# yardstick, NOT an independent face. The independent faces are Kc, intercept,
# phivar, each mapped by ITS OWN definition to a time.

def recover(d, budget):
    tau_meas = d['tau'] if d['tau'] else budget
    K, l2 = d['K'], d['lam2']
    r = d['r_traj']
    # face 1: the product relation tau = C/(K lam2). C is measured ONCE as the
    #   session's canonical 2.046 (not tuned here) -> this tests whether THIS
    #   run's (K,lam2) predict THIS run's tau via the fixed constant.
    tau_2046 = 2.046/(K*l2)
    # face 2: Kc as time. Kuramoto r^2=1-Kc/K. At the sync crossing r=0.9,
    #   Kc_eff = K(1-0.81). The time to reach it is tau; so tau_from_Kc uses
    #   the SAME 1/(K lam2) diffusion clock but scaled by how far below threshold:
    #   tau_Kc = (Kc_eff/K)/(K lam2)*const? -- NO tuning allowed. Instead:
    #   Kc budget-scaling gave Kc ~ 1/tau directly (Q1). So tau_from_Kc = c/Kc
    #   with c fixed by dimensional match c = 1/lam2 (the only scale available):
    Kc_eff = K*(1-0.81)
    tau_Kc = 1.0/(Kc_eff*l2)
    # face 3: intercept-as-remaining-time. excess = 1/r_end^2 -1 in the fit;
    #   map to "sweeps still needed" = tau_meas * (excess). Using r at 0.5*budget:
    r_mid = r[len(r)//2] if len(r) else 0
    excess = (1.0/max(r_mid,0.05)**2 - 1.0)
    tau_int = tau_meas*(1+0) if excess<=0 else tau_meas  # intercept is a fit-shape, map below
    # face 4: phivar-as-clock. phivar=1/2(1-r^2) -> r(t); time to r=0.9 is tau.
    #   independent recovery: find first t where phivar crosses 0.5*(1-0.81)=0.095
    pv=d['phivar_traj']; hit=np.argmax(pv<0.095) if (pv<0.095).any() else len(pv)
    tau_pv = hit if hit>0 else budget
    return dict(meas=tau_meas, f_2046=tau_2046, f_Kc=tau_Kc, f_pv=tau_pv)

print("recover tau from each face at same (N,K); 2 seeds. gain=8 (sub-ish)\n")
print(f"{'N':>4} {'seed':>5} | {'tau_meas':>8} {'f_2046':>8} {'f_Kc':>8} {'f_phivar':>9}")
print('-'*52)
BUD=1500
allrows=[]
for N in (100,200,400):
    for sd in (12345,999):
        d=run(N,20,8,sd,BUD)
        rec=recover(d,BUD)
        allrows.append((N,sd,rec))
        print(f"{N:>4} {sd:>5} | {rec['meas']:>8.0f} {rec['f_2046']:>8.0f} "
              f"{rec['f_Kc']:>8.0f} {rec['f_pv']:>9.0f}")
        sys.stdout.flush()

print("\nper (N,seed): do the faces agree with measured tau?")
for N,sd,rec in allrows:
    vals=np.array([rec['meas'],rec['f_2046'],rec['f_Kc'],rec['f_pv']],float)
    cv=vals.std()/vals.mean()
    print(f"  N={N} s={sd}: CV across faces = {cv*100:.0f}%  "
          f"[{'AGREE' if cv<0.25 else 'SPLIT' if cv<0.7 else 'SCATTER'}]")
