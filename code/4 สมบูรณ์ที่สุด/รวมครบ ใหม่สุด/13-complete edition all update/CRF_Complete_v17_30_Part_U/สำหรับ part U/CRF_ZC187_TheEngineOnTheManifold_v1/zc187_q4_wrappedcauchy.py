"""
zc187_q4_wrappedcauchy.py — GAP-ZC186-01, the mean-field derivation
(second attempt, new frame after PM-ZC187-03).

DERIVATION (causes-first, stated in full before any run):
  Mean-field of the canonical phase law with omega == 0 (six engines,
  machine-verified, NOT-ZC168-01): every node obeys
      dtheta/dt = -a(t) sin(theta),  a(t) = c_eff * r(t) > 0.
  Exact solution by separation: tan(theta/2) -> e^{-A(t)} tan(theta0/2),
  A(t) = int a dt. A UNIFORM initial phase gives tan(theta0/2) ~ standard
  Cauchy; scaling preserves Cauchy; hence theta(t) is WRAPPED CAUCHY for
  all t, with scale s = e^{-A} and order parameter r = (1-s)/(1+s)
  exactly (wrapped-Cauchy identity r = rho). The wrapped-Cauchy family
  IS the Ott-Antonsen manifold (Poisson kernel); von Mises is a
  DIFFERENT family (noisy stationary Kuramoto). Uniform IC sits ON the
  OA manifold (rho=0) and the mean-field flow never leaves it.
  Aligned fraction, ZERO free parameters:
      f_wc(r, w) = (2/pi) * arctan( tan(w/2) * (1+r)/(1-r) ).
  Predicted residual against the von Mises reference used in ZC186/187:
      Rs_wc(r) = f_wc(r, w=pi/8) - f_vM(r, w=pi/8).
  This also predicts: (i) N-free and g-free collapse of the residual
  (g only reparametrises the clock A(t)); (ii) the excess kurtosis of
  theta at each r (numeric moment of wrapped Cauchy); (iii) why a
  Gaussian near-synced IC shows no leptokurtosis (it is off the family).

PRE-COMMITTED GATES (before any computation below ran):
  G1 shape (canonical arm, measured Rs from zc187_confirm_raw.json,
     fresh-seed family 34001-8):
     DER-CONFIRM-STRONG: corr(Rs_wc, Rs_meas) > 0.9 AND median
       |pred-meas| < 0.03 over the 7 levels AND peak within +-1 bin.
     DER-CONFIRM: corr > 0.8 AND median |pred-meas| < 0.05, peak +-1.
     KILL: corr < 0.3.
  G2 kurtosis (at r = 0.875 +- 0.02, canonical arm, fresh seeds below):
     CONFIRM if |kurt_pred - kurt_meas| / kurt_pred < 0.5.
  G3 universality/intensivity (the user-requested test; wc predicts
     exact collapse): grid N in {100,200,400,800} x g in {8,32},
     canonical arm, FRESH seeds 35001..35008 (never used).
     COLLAPSE-CONFIRM if per-level std of Rs across the 8 grid cells
     < 0.30 * (grid-mean peak residual) at every level with data.
  All verdicts read once after the full grid. DEF-ZC175-01 r0 recorded.
  DEF-RN06: nothing matched to corpus constants.
  Self-check (PWA-24, before reading anything): sampled wrapped Cauchy
  must satisfy r = rho to <1e-2 and f_wc formula to <1e-2.
"""
import numpy as np, json, time
from scipy.special import i0, i1
from scipy.integrate import quad
from scipy.stats import kurtosis

EPS=1e-8; LN2=np.log(2); EPS0=abs(0.7007-LN2); D0=0.9403; KAPPA=0.15
W=np.pi/8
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

def f_wc(r,w):
    return (2/np.pi)*np.arctan(np.tan(w/2)*(1+r)/(1-r))

def wc_kurtosis(r, n=400000):
    """Excess kurtosis of wrapped-Cauchy theta at concentration rho=r."""
    rng=np.random.default_rng(7)
    s=(1-r)/(1+r)
    u=s*rng.standard_cauchy(n)
    th=2*np.arctan(u)
    return float(kurtosis(th)), th

def run_canonical(N,k,gain,seed,budget=2500):
    rng=np.random.default_rng(seed)
    P=rng.random((N,8)); P/=P.sum(axis=1,keepdims=True)
    Phi=rng.random(N)*2*np.pi
    r0=float(abs(np.mean(np.exp(1j*Phi))))
    lt=np.zeros(N); rows=np.arange(N)[:,None]; hi=0
    per={i:[] for i in range(7)}; kurt_peak=[]
    for s in range(budget):
        lP=np.log(P+EPS); H=(P*lP).sum(axis=1)
        KL=np.maximum(H[:,None]-P@lP.T,0); np.fill_diagonal(KL,0)
        Ki=KL.copy(); np.fill_diagonal(Ki,np.inf)
        idx=np.argpartition(Ki,k,axis=1)[:,:k]; Knb=KL[rows,idx]
        dPhi=Phi[idx]-Phi[:,None]
        mass=1.0+KAPPA*lt
        Phi=(Phi+gain*0.05*np.mean(Knb*np.sin(dPhi),axis=1))%(2*np.pi)
        P+=EPS0*rng.normal(size=(N,8)); P=np.maximum(P,EPS); P/=P.sum(axis=1,keepdims=True)
        klm=Knb.mean(axis=1)
        tension=np.mean(Knb*np.sqrt(mass[idx]),axis=1)
        fire=tension>(1-np.exp(-klm/D0))*np.sqrt(mass)
        for i in np.where(fire)[0]:
            tgt=P[idx[i]].mean(axis=0)
            P[i]=np.maximum(rng.dirichlet((tgt+EPS0)/EPS0),EPS); lt[i]+=1
        z=np.mean(np.exp(1j*Phi)); r=abs(z); psi=np.angle(z)
        th=np.angle(np.exp(1j*(Phi-psi)))
        for i,L in enumerate(LEVELS):
            if abs(r-L)<=HALF:
                per[i].append(float(np.mean(np.abs(th)<=W))-f_vonmises(r,W))
        if abs(r-0.875)<=0.02: kurt_peak.append(kurtosis(th))
        hi=hi+1 if r>0.98 else 0
        if hi>=25: break
    Rs=np.array([np.mean(per[i]) if per[i] else np.nan for i in range(7)])
    return r0, Rs, (np.median(kurt_peak) if kurt_peak else np.nan)

if __name__=="__main__":
    # ---------- SELF-CHECK (PWA-24) ----------
    for r in (0.5,0.875,0.95):
        kpred,th=wc_kurtosis(r)
        r_emp=abs(np.mean(np.exp(1j*th)))
        f_emp=np.mean(np.abs(th)<=W)
        assert abs(r_emp-r)<1e-2, f"wc identity fail at r={r}: {r_emp}"
        assert abs(f_emp-f_wc(r,W))<1e-2, f"f_wc formula fail at r={r}"
    print("SELF-CHECK PASS: wrapped-Cauchy r=rho identity and f_wc formula.")

    # ---------- G1: shape vs already-measured canonical Rs ----------
    meas=json.load(open("zc187_confirm_raw.json"))["canonical"]["Rs"]
    meas=np.array(meas)
    pred=np.array([f_wc(L,W)-f_vonmises(L,W) for L in LEVELS])
    corr=float(np.corrcoef(pred,meas)[0,1])
    med=float(np.median(np.abs(pred-meas)))
    pk_p,pk_m=int(np.argmax(pred)),int(np.argmax(meas))
    print("\nlevel : "+"  ".join(f"{L:.3f}" for L in LEVELS))
    print("Rs_meas: "+"  ".join(f"{x:+.3f}" for x in meas))
    print("Rs_wc  : "+"  ".join(f"{x:+.3f}" for x in pred))
    print(f"G1: corr={corr:.3f}  median|d|={med:.4f}  peak pred/meas bins {pk_p}/{pk_m}")

    # ---------- G2: kurtosis at r=0.875 ----------
    kpred,_=wc_kurtosis(0.875)

    # ---------- G3: universality grid, fresh seeds ----------
    t0=time.time(); grid={}
    for N in (100,200,400,800):
        for g in (8,32):
            cells=[]
            for seed in (35001+ (N//100)*10 + (0 if g==8 else 5) + j for j in range(2)):
                r0,Rs,km=run_canonical(N,20,g,seed)
                cells.append((Rs,km,r0))
            Rs_cell=np.nanmean(np.array([c[0] for c in cells]),axis=0)
            km_cell=np.nanmedian([c[1] for c in cells])
            grid[f"N{N}_g{g}"]=dict(Rs=list(map(float,Rs_cell)),
                                     kurt=float(km_cell) if not np.isnan(km_cell) else None)
            print(f"N={N:4d} g={g:2d}: Rs="+"/".join(f"{x:+.3f}" if not np.isnan(x) else "  nan" for x in Rs_cell)
                  +f"  kurt(0.875)={km_cell:5.2f}  [{time.time()-t0:.0f}s]")
    A=np.array([grid[k]["Rs"] for k in grid])
    spread=np.nanstd(A,axis=0); mean_peak=np.nanmax(np.nanmean(A,axis=0))
    kurts=[grid[k]["kurt"] for k in grid if grid[k]["kurt"] is not None]
    km_all=float(np.median(kurts))
    print(f"\nG2: kurt_pred(wc,0.875)={kpred:.2f}  kurt_meas(grid median)={km_all:.2f}  "
          f"rel|d|={abs(kpred-km_all)/kpred:.2f}")
    print(f"G3: per-level spread="+"/".join(f"{x:.3f}" for x in spread)
          +f"  threshold={0.30*mean_peak:.3f}")
    json.dump(dict(pred=list(map(float,pred)), meas=list(map(float,meas)),
                   corr=corr, med=med, kurt_pred=kpred, kurt_meas=km_all,
                   grid=grid, spread=list(map(float,spread)),
                   thresh=float(0.30*mean_peak)),
              open("zc187_q4_result.json","w"),indent=1)
    print("\nsaved. Verdicts read once, separately, against the header gates.")
