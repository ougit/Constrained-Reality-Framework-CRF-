"""
zc188_wc_residual.py — GAP-ZC187-01: what is the residual f_eng - f_wc?

The wrapped-Cauchy reference is now correct (DER-ZC187-01). The small
leftover f_eng - f_wc is the genuinely engine-specific object. This probe
asks WHICH FRAME explains it — and the arc's lesson (right/wrong is the
frame, not the number) is the whole point: three frames predict opposite
N-behaviour, and a pre-committed N-scan decides between them BEFORE any
mechanism story is told.

FRAMES (stated before running; each makes an N-prediction):
  A (finite-N bias): wrapped Cauchy is the N->inf OA limit; at finite N
     the order parameter and the shape carry O(1/N) corrections. The
     engine sits inside wc because it is under-resolved.
     PREDICTION A: |f_eng - f_wc| shrinks ~1/N, -> 0 as N grows.
  B (dynamical off-family): firing + per-sweep KL recompute push the
     distribution off pure wc by an intensive amount.
     PREDICTION B: residual is N-flat (intensive) and firing-rate
     dependent; killing firing moves it.
  C (measurement-edge): at r->1 the window f-statistic saturates (f->1)
     and the residual is a boundary/discretisation effect of the fixed
     window near full alignment, not a distributional statement.
     PREDICTION C: residual concentrates at the highest r only, is
     window-dependent in a specific way (scales with the vM/wc gap
     derivative at the window edge), and is present with firing OFF.

PRE-SCOPE (from the Q4 grid, 2 seeds/cell, NOT yet a verdict):
  r=0.95 residual ~ -0.045 flat across all N and g (8 cells); mid-levels
  scatter and flip sign with g -> under-resolved. This probe RE-RUNS with
  enough seeds to read the shape, then applies the gate.

DESIGN:
  Canonical arm, count law. N in {100,200,400,800,1600}, g=32,
  8 fresh seeds/cell (seeds 36001+, PWA-30, disjoint from 33/34/35k).
  N=1600 uses memory-safe endgame-only recording (PM-ZC186-02 lesson:
  no per-sweep arrays kept; only the (r, f_w) trace).
  Plus a firing-OFF arm at N=400 (8 seeds) to separate B from C.
  Windows w in {pi/8 (primary), pi/12, pi/6} to test C's window-scaling.

PRE-COMMITTED GATES (read once after the full grid):
  G-N (frame A vs {B,C}): fit |resid(r=0.95)| vs 1/N (8-seed means, 5 Ns).
    FRAME-A if slope>0 and intercept (N->inf) within +-0.010 of zero
      (residual vanishes at large N).
    NOT-A if the 5-N means are flat: max-min < 0.015 AND no monotone
      trend (Spearman |rho|<0.6 vs N).
  G-fire (frame B vs C, at N=400, r=0.95): compare firing-off residual
    R_off to canonical R_can.
    FRAME-C-SUPPORTED if |R_off - R_can| < 0.3*|R_can| (residual
      survives without firing -> not a firing effect).
    FRAME-B-SUPPORTED if |R_off| < 0.5*|R_can| (residual needs firing).
  G-window (frame C signature, r=0.95): does |resid| scale with the
    analytic (f_vM - f_wc) window-derivative? report corr across the 3
    windows; C predicts corr>0.8 (edge effect tracks the family gap's
    window sensitivity), B/A predict no such scaling.
  Verdicts are diagnostic (OBS-tier); the winning frame names the next
  derivation. E4: no promotion past OBS on this alone. DEF-RN06.
  DEF-ZC175-01 r0 recorded. Instrument audited (canonical arm = V21.5).
"""
import numpy as np, json, time
from scipy.special import i0, i1
from scipy.integrate import quad
from scipy.stats import spearmanr

EPS=1e-8; LN2=np.log(2); EPS0=abs(0.7007-LN2); D0=0.9403; KAPPA=0.15
LEVELS=np.array([0.50,0.575,0.65,0.725,0.80,0.875,0.95]); HALF=0.0375

def f_vonmises(r,w):
    if r<1e-6: return w/np.pi
    if r>0.999: return 1.0
    lo,hi=1e-6,700.0
    for _ in range(80):
        m=0.5*(lo+hi)
        if i1(m)/i0(m)<r: lo=m
        else: hi=m
    kap=0.5*(lo+hi)
    val,_=quad(lambda t:np.exp(kap*(np.cos(t)-1)),0,w)
    den,_=quad(lambda t:np.exp(kap*(np.cos(t)-1)),0,np.pi)
    return val/den

def f_wc(r,w): return (2/np.pi)*np.arctan(np.tan(w/2)*(1+r)/(1-r))

def run(N,k,gain,seed,budget=2500,fire=True,windows=(np.pi/8,np.pi/12,np.pi/6)):
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi
    r0=float(abs(np.mean(np.exp(1j*Phi))))
    lt=np.zeros(N); rows=np.arange(N)[:,None]; hi=0
    per={(wi,li):[] for wi in range(len(windows)) for li in range(7)}
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        dPhi=Phi[idx]-Phi[:,None]
        mass=1.0+KAPPA*lt
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(dPhi),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,8)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        if fire:
            klm=Knb.mean(axis=1)
            tension=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
            firemask=tension>(1-np.exp(-klm/D0))*np.sqrt(mass)
            for i in np.where(firemask)[0]:
                tgt=P[idx[i]].mean(axis=0)
                P[i]=np.maximum(rng.dirichlet((tgt+EPS0)/EPS0),EPS); lt[i]+=1
        z=np.mean(np.exp(1j*Phi)); r=abs(z); psi=np.angle(z)
        th=np.angle(np.exp(1j*(Phi-psi)))
        for li,L in enumerate(LEVELS):
            if abs(r-L)<=HALF:
                for wi,w in enumerate(windows):
                    per[(wi,li)].append(float(np.mean(np.abs(th)<=w)) - f_wc(r,w))
        hi=hi+1 if r>0.98 else 0
        if hi>=25: break
    # residual vs wc, per window per level
    out=np.full((len(windows),7),np.nan)
    for wi in range(len(windows)):
        for li in range(7):
            if per[(wi,li)]: out[wi,li]=np.mean(per[(wi,li)])
    return r0, out

if __name__=="__main__":
    W=(np.pi/8,np.pi/12,np.pi/6)
    t0=time.time(); result={}
    # ---- main N-scan, g=32, canonical (fire on) ----
    for N in (100,200,400,800,1600):
        cells=[]
        for seed in range(36001+N, 36001+N+8):
            r0,out=run(N,20,32,seed)
            cells.append(out)
        m=np.nanmean(np.array(cells),axis=0)     # (win,level)
        result[f"N{N}_g32_fire"]=m.tolist()
        print(f"N={N:4d} fire  r=0.95 resid(wc): w8={m[0,6]:+.4f} "
              f"w12={m[1,6]:+.4f} w6={m[2,6]:+.4f}  peak_mid(w8,r.875)={m[0,5]:+.4f}  [{time.time()-t0:.0f}s]")
    # ---- firing-off arm, N=400 ----
    cells=[]
    for seed in range(36001+400, 36001+400+8):
        r0,out=run(400,20,32,seed,fire=False)
        cells.append(out)
    moff=np.nanmean(np.array(cells),axis=0)
    result["N400_g32_nofire"]=moff.tolist()
    print(f"N= 400 NOFIRE r=0.95 resid(wc): w8={moff[0,6]:+.4f} "
          f"w12={moff[1,6]:+.4f} w6={moff[2,6]:+.4f}  [{time.time()-t0:.0f}s]")
    json.dump(result, open("zc188_wc_residual_raw.json","w"), indent=1)
    print("saved. Verdicts read once, separately.")
