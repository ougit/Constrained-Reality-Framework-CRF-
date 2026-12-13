"""
zc187_q3_derivation.py — GAP-ZC186-01, Q3 causes-first derivation of the
DETERMINISTIC half of the leptokurtic residual.

CLAIM UNDER TEST (form-before-value): in the fully deterministic arm
(frozen sweep-0 weights, no firing, no stochastic Phi input), the phase
field near sync is a scale mixture across the contraction rates of the
frozen weighted graph, and a scale mixture is leptokurtic relative to the
single-scale von Mises at matched r. If so, Rs(r) is PREDICTABLE from the
spectrum alone, with no fit.

DERIVATION (stated before running):
  Linearised deterministic flow: theta_dot = -c * L_w theta, with
    L_w  = D - W_sym, W_sym = 0.5*(A+A^T), A_ij = (gain*0.05/k) * Knb0_ij
    (the exact coefficient multiplying sin(dPhi) ~ dPhi in the phase law,
     symmetrised because only the symmetric part drives the quadratic
     Lyapunov/relaxation to leading order).
  Modal solution: theta_i(t) = sum_m a_m v_{m,i} exp(-c lambda_m t),
    lambda_m eigenvalues of L_w, v_m orthonormal eigenvectors, a_m set by
    the isotropic initial condition E[a_m a_n] = sigma0^2 delta_mn.
  At fixed t the ensemble of node phases has, per mode, variance
    s_m(t)^2 = sigma0^2 exp(-2 c lambda_m t); the node-phase distribution
    is the sum over modes weighted by v_{m,i}^2 -> a GAUSSIAN SCALE MIXTURE
    with mixing over {s_m}. Its order parameter and aligned fraction:
      r(t)   = E_i[ cos theta_i ]  ~  sum_m p_m exp(-s_m^2/2)        (small-angle)
      f_w(t) = E_i[ 1(|theta_i|<=w) ] ~ sum_m p_m erf(w/(sqrt2 s_m))
    with p_m = mean_i v_{m,i}^2 = 1/N (orthonormal) -> equal weights,
    but the s_m spectrum is HETEROGENEOUS (that is the whole point).
  PREDICTION: parametrise by t, get (r(t), f_w(t)); compare f_w at each r
    to the von Mises f_vM(r,w). Rs_pred(r) = f_mix(r) - f_vM(r).
  A single-scale field (all lambda equal) gives f_mix = f_vM exactly
    (Rs=0); the spread of lambda_m is what forces Rs>0. NO FIT: c cancels
    in the (r,f) parametrisation; sigma0 cancels at t=0 normalisation;
    only the SHAPE of the lambda-spectrum enters.

PRE-COMMITTED GATE (before computing):
  DER-CONFIRM if corr(Rs_pred, Rs_meas) > 0.8 across the 7 levels AND the
    predicted peak level is within +-1 bin of the measured peak (r=0.875).
  KILL if corr < 0.3 or predicted peak > 2 bins off.
  else PARTIAL.
Measured target = deterministic-arm Rs (zc187_both_variant.json equivalent),
recomputed here on the SAME frozen-graph seeds for a clean spectrum match.
DEF-RN06: no spectral quantity matched to a corpus constant.
"""
import numpy as np, json
from scipy.special import erf, i0, i1
from scipy.integrate import quad

EPS=1e-8; LN2=np.log(2); EPS0=abs(0.7007-LN2)
GAIN=32; K=20; N=400; W=np.pi/8
LEVELS=np.array([0.50,0.575,0.65,0.725,0.80,0.875,0.95]); HALF=0.0375

def f_vonmises(r,w):
    if r<1e-6: return w/np.pi
    if r>0.999: return 1.0
    lo,hi=1e-6,700.0
    for _ in range(80):
        mid=0.5*(lo+hi)
        if i1(mid)/i0(mid)<r: lo=mid
        else: hi=mid
    kap=0.5*(lo+hi)
    val,_=quad(lambda t:np.exp(kap*(np.cos(t)-1)),0,w)
    den,_=quad(lambda t:np.exp(kap*(np.cos(t)-1)),0,np.pi)
    return val/den

def frozen_spectrum(seed):
    """L_w eigenvalues from the sweep-0 frozen weighted kNN graph."""
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    _=rng.random(N)*2*np.pi  # Phi draw (consume stream identically)
    rows=np.arange(N)[:,None]
    lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
    KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
    Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
    idx=np.argpartition(Ki,K,axis=1)[:,:K]
    Knb=KL[rows,idx]
    # build weighted adjacency exactly as the phase law weights neighbours:
    # Phi_i += gain*0.05*mean_nb(Knb*sin(dPhi)); linearised coeff on theta_j
    #   is (gain*0.05/K)*Knb_ij ; symmetrise for the relaxation operator
    A=np.zeros((N,N))
    coeff=GAIN*0.05/K
    for i in range(N):
        A[i, idx[i]] += coeff*Knb[i]
    Wsym=0.5*(A+A.T)
    L=np.diag(Wsym.sum(axis=1))-Wsym
    lam=np.linalg.eigvalsh(L)
    lam=np.clip(lam,0,None)
    return lam

def mix_curve(lam, n_t=4000):
    """Deterministic scale-mixture (r,f_w) parametrised by t. Equal modal
    weights p_m=1/N; s_m^2(t)=exp(-2 lam_m t) (sigma0=1, absorbed)."""
    lam=lam[lam>1e-9]                      # drop the zero mode (global phase)
    M=len(lam)
    # choose t-grid so r sweeps ~0.4..0.995
    ts=np.linspace(0.0, 6.0/ (np.median(lam)+1e-9), n_t)
    rs=[]; fs=[]
    for t in ts:
        s2=np.exp(-2*lam*t)               # per-mode variance (arb units)
        # small-angle order parameter of a zero-mean gaussian scale mixture:
        # r = mean_m exp(-s2_m/2)  (each mode contributes cos ~ exp(-var/2))
        r=np.mean(np.exp(-s2/2))
        # aligned fraction: mixture of gaussians width s_m
        s=np.sqrt(np.maximum(s2,1e-12))
        f=np.mean(erf(W/(np.sqrt(2)*s)))
        rs.append(r); fs.append(f)
    rs=np.array(rs); fs=np.array(fs)
    o=np.argsort(rs)
    return rs[o], fs[o]

def measured_det_Rs(seed):
    """Deterministic arm per-sweep residual on the SAME seed."""
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi
    rows=np.arange(N)[:,None]
    lP=np.log(P+EPS); Hh=(P*lP).sum(axis=1)
    KL=np.maximum(Hh[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
    Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
    idx=np.argpartition(Ki,K,axis=1)[:,:K]; Knb=KL[rows,idx]
    per={i:[] for i in range(7)}; hi=0
    for s in range(2500):
        dPhi=Phi[idx]-Phi[:,None]
        Phi=(Phi+GAIN*0.05*np.mean(Knb*np.sin(dPhi),axis=1))%(2*np.pi)
        z=np.mean(np.exp(1j*Phi)); r=abs(z); psi=np.angle(z)
        th=np.angle(np.exp(1j*(Phi-psi)))
        for i,L in enumerate(LEVELS):
            if abs(r-L)<=HALF:
                per[i].append(float(np.mean(np.abs(th)<=W))-f_vonmises(r,W))
        hi=hi+1 if r>0.98 else 0
        if hi>=25: break
    return np.array([np.mean(per[i]) if per[i] else np.nan for i in range(7)])

if __name__=="__main__":
    seeds=list(range(34001,34009))
    # measured deterministic Rs (mean over seeds)
    meas=np.nanmean(np.array([measured_det_Rs(s) for s in seeds]),axis=0)
    # predicted Rs from spectrum (mean curve over seeds, sampled at levels)
    preds=[]
    for s in seeds:
        lam=frozen_spectrum(s)
        rr,ff=mix_curve(lam)
        fpred=np.interp(LEVELS, rr, ff)
        fvm=np.array([f_vonmises(L,W) for L in LEVELS])
        preds.append(fpred-fvm)
    pred=np.nanmean(np.array(preds),axis=0)

    good=~(np.isnan(meas)|np.isnan(pred))
    corr=float(np.corrcoef(pred[good],meas[good])[0,1])
    peak_pred=int(np.nanargmax(pred)); peak_meas=int(np.nanargmax(meas))
    print("level : "+"  ".join(f"{L:.3f}" for L in LEVELS))
    print("Rs_meas: "+"  ".join(f"{x:+.3f}" for x in meas))
    print("Rs_pred: "+"  ".join(f"{x:+.3f}" for x in pred))
    print(f"\ncorr(pred,meas) = {corr:.3f}")
    print(f"peak_pred level = {LEVELS[peak_pred]:.3f} (bin {peak_pred}); "
          f"peak_meas level = {LEVELS[peak_meas]:.3f} (bin {peak_meas})")
    verdict = ("DER-CONFIRM" if corr>0.8 and abs(peak_pred-peak_meas)<=1
               else "KILL" if corr<0.3 or abs(peak_pred-peak_meas)>2
               else "PARTIAL")
    print(f"VERDICT (pre-committed gate): {verdict}")
    json.dump(dict(levels=LEVELS.tolist(), Rs_meas=meas.tolist(),
                   Rs_pred=pred.tolist(), corr=corr,
                   peak_pred=int(peak_pred), peak_meas=int(peak_meas),
                   verdict=verdict),
              open("zc187_q3_result.json","w"),indent=1)
