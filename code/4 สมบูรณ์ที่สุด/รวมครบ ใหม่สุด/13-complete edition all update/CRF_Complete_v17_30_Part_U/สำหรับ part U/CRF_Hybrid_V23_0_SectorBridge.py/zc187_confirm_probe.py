"""
zc187_confirm_probe.py — GAP-ZC186-01 step 2, pre-committed before running.

Calibrated definition (from calibration pass on seeds 33001-8, declared):
  aligned window w = pi/8; levels r = 0.50..0.95 (7 bins, +-0.0375);
  N=400, k=20, gain=32, count law, budget<=2500 with r>0.98x25 stop.
FRESH seeds 34001..34008 (PWA-30: calibration seeds never reused for
confirmation).

PRE-COMMITTED GATES (verdicts read once after the grid):

Q1' (confirmation, PER-SWEEP residual — no pooling): for each sweep,
  Rs = f_eng(snapshot) - f_vM(r_snapshot, w); average Rs within each level
  bin (per seed, then across seeds).
  CONFIRM: mean Rs > 0 at >= 6/7 levels AND peak level in {0.725..0.95}.
  KILL:    mean Rs <= 0 at >= 4 levels.

Q1'' (pooling-artifact check): pooled residual Rp (concatenate all thetas
  in bin, one f) vs per-sweep Rs at the peak level.
  GENUINE  : Rs_peak > 0.7 * Rp_peak   (the sharpening lives in single
             snapshots; kappa-mixture across the bin is not the cause)
  ARTIFACT : Rs_peak < 0.3 * Rp_peak   (the ZC186 shape is a binning
             mixture effect — reframes OBS-ZC186-02)
  else PARTIAL (both contribute).

Q2 (mechanism fork, per-sweep residual, same fresh seeds):
  fire_off      — Born resolution skipped (P noise kept)
  weight_freeze — phase law uses sweep-0 KL weights (P/firing untouched)
  RETAINS = Rs_max(variant) > 0.5 * Rs_max(canonical)
  KILLS   = Rs_max(variant) < 0.2 * Rs_max(canonical)
  else INCONCLUSIVE.
  Reading: fire_off KILLS -> resolution-mediated (via KL churn; Phi is
  never written by firing — OBS-ZC153-01 discipline). fire_off RETAINS ->
  the omega-free weighted phase law suffices (multiplicative-noise
  candidate). weight_freeze reads the weight-fluctuation channel.

DEF-ZC175-01: r0 recorded. DEF-RN06: no constant matching. E4: OBS cap.
Diagnostic arms are non-canonical probe-variants (ZC153 precedent);
their outputs attribute mechanism only.
"""
import numpy as np, json, time
from zc187_shape_probe import f_vonmises, LEVELS, HALF

EPS=1e-8; LN2=np.log(2); EPS0=abs(0.7007-LN2); D0=0.9403; KAPPA=0.15
W = np.pi/8

def run_theta(N,k,gain,seed,budget,variant='canonical'):
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi
    r0=float(abs(np.mean(np.exp(1j*Phi))))
    lt=np.zeros(N); rows=np.arange(N)[:,None]; hi=0; out=[]
    KLf=None; idxf=None
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]
        Knb=KL[rows,idx]
        if variant=='weight_freeze':
            if KLf is None:
                KLf=KL.copy(); idxf=idx.copy(); Knbf=KLf[rows,idxf]
            Knb_p, idx_p = Knbf, idxf
        else:
            Knb_p, idx_p = Knb, idx
        dPhi=Phi[idx_p]-Phi[:,None]
        mass=1.0+KAPPA*lt
        Phi=(Phi+gain*0.05*np.mean(Knb_p*np.sin(dPhi),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,8)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        if variant!='fire_off':
            klm=Knb.mean(axis=1)
            tension=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
            fire=tension>(1-np.exp(-klm/D0))*np.sqrt(mass)
            for i in np.where(fire)[0]:
                tgt=P[idx[i]].mean(axis=0)
                P[i]=np.maximum(rng.dirichlet((tgt+EPS0)/EPS0),EPS); lt[i]+=1
        z=np.mean(np.exp(1j*Phi)); r=abs(z); psi=np.angle(z)
        th=np.angle(np.exp(1j*(Phi-psi)))
        out.append((r, th))
        hi = hi+1 if r>0.98 else 0
        if hi>=25: break
    return r0, out

if __name__=="__main__":
    t0=time.time()
    fv = {i: f_vonmises(L, W) for i,L in enumerate(LEVELS)}
    verdict_data={}
    for variant in ("canonical","fire_off","weight_freeze"):
        Rs_seed=[]; pooled={i:[] for i in range(7)}; r0s=[]
        for seed in range(34001,34009):
            r0,tr=run_theta(400,20,32,seed,2500,variant)
            r0s.append(r0)
            per={i:[] for i in range(7)}
            for r,th in tr:
                for i,L in enumerate(LEVELS):
                    if abs(r-L)<=HALF:
                        fe=float(np.mean(np.abs(th)<=W))
                        per[i].append(fe - f_vonmises(r, W))   # exact-r vM
                        pooled[i].append(th)
            Rs_seed.append([np.mean(per[i]) if per[i] else np.nan for i in range(7)])
        Rs=np.nanmean(np.array(Rs_seed,dtype=float),axis=0)
        Rp=[]
        for i,L in enumerate(LEVELS):
            if pooled[i]:
                th=np.concatenate(pooled[i])
                Rp.append(float(np.mean(np.abs(th)<=W))-fv[i])
            else: Rp.append(np.nan)
        Rp=np.array(Rp)
        verdict_data[variant]=dict(Rs=list(map(float,Rs)), Rp=list(map(float,Rp)),
                                   r0=list(map(float,r0s)))
        print(f"{variant:13s}: Rs=" + "/".join(f"{x:+.3f}" for x in Rs) +
              f"  Rs_max={np.nanmax(Rs):+.3f}  Rp_max={np.nanmax(Rp):+.3f}  [{time.time()-t0:.0f}s]")
    json.dump(verdict_data, open("zc187_confirm_raw.json","w"), indent=1)
    print("saved. verdicts read once, separately.")
