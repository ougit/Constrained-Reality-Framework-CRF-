"""
zc188_estimator_nulls.py — the frame inversion: derive the NULL of the
measurement, not the deviation of the engine.

Both open residuals compare a fluctuating finite-N statistic against a
deterministic infinite-N theory. Both comparisons contain estimator
biases computable EXACTLY from the pure theory + the measurement
pipeline, with no engine dynamics at all. If the nulls reproduce the
residuals, the residuals are measurement artifacts and both gaps close
with the engine ON the manifold.

NULL 1 (wc-bow / GAP-ZC187-01): draw N iid angles from wrapped Cauchy
  along a synthetic OA trajectory rho(s); at each snapshot compute the
  SAME statistics the probe computes — psi from the sample, r from the
  sample, f = window fraction about the SAMPLE psi — then bin by
  measured r and form residual f - f_wc(r_meas), exactly mirroring the
  engine pipeline. Sources of bias mirrored: (a) conditioning on
  fluctuating r (selection/regression), (b) psi estimation error,
  (c) trajectory occupancy of the r-bins.
  GATE-N1 (pre-committed): NULL-EXPLAINS if the synthetic bow matches
  the 16-seed measured bow (-0.005/-0.006/-0.013/-0.017/-0.027/-0.016/
  -0.002) within 1 sem (~0.010) at >=6/7 levels. NULL-FAILS if synthetic
  |trough| < 30% of measured trough. Else PARTIAL.

NULL 2 (a(N,g) / GAP-ZC172-01): pure mean-field Kuramoto, omega==0,
  all-to-all, uniform weights — N particles, dtheta_i = g_eff * r *
  sin(psi - theta_i) per sweep, no KL, no P, no firing: O(N)/sweep, so
  N=3200 is cheap. Measure tau_sync(0.9) and form
  a_null(N) = tau*K' - [2y(0.9) - 2 ln r0], K' calibrated at N=400 the
  same way the engine arm was (bridge to its own N=400 mean; the TREND
  is the object, not the level).
  GATE-N2 (pre-committed): NULL-EXPLAINS if a_null(N) reproduces the
  engine's measured N-shape at g=32 (rise 400->800, then NON-continuation
  at 1600 per this session's 4-seed +1.91; and the registered
  +1.26/+2.00/+3.43 as the alternative shape) — specifically, report
  which of the two shapes the null tracks with 16 seeds/N up to N=3200.
  NULL-FAILS if a_null is flat/zero (no residual without engine physics).

E4: verdicts OBS-tier; closure proposals author-ratified only.
Seeds 41001+ fresh (PWA-30). No engine runs in either null.
"""
import numpy as np, json, time

# ---------------- NULL 1 ----------------
def wc_sample(rho, N, rng):
    s=(1-rho)/(1+rho)
    u=s*rng.standard_cauchy(N)
    return 2*np.arctan(u)

def f_wc(r,w): return (2/np.pi)*np.arctan(np.tan(w/2)*(1+r)/(1-r))

def null1(N=400, W=np.pi/8, n_traj=64, lam=0.05, seed0=41001):
    LEVELS=np.array([0.50,0.575,0.65,0.725,0.80,0.875,0.95]); HALF=0.0375
    per={i:[] for i in range(7)}
    for t in range(n_traj):
        rng=np.random.default_rng(seed0+t)
        # OA trajectory: drho/ds = lam * rho(1-rho^2)/... use the exact
        # mean-field flow of dtheta=-c rho sin theta: rho=tanh(A/2),
        # dA/ds = c*rho -> drho/ds = (1-rho^2)/2 * c * rho. Start near
        # the engine's typical r0 ~ 1/sqrt(N) scale.
        rho=0.05
        for s in range(4000):
            rho=min(rho+lam*rho*(1-rho**2)/2, 0.999)
            th=wc_sample(rho,N,rng)
            z=np.mean(np.exp(1j*th)); r=abs(z); psi=np.angle(z)
            ths=np.angle(np.exp(1j*(th-psi)))          # sample-psi frame
            f=float(np.mean(np.abs(ths)<=W))
            for li,L in enumerate(LEVELS):
                if abs(r-L)<=HALF: per[li].append(f-f_wc(r,W))
            if rho>0.995: break
    return np.array([np.mean(per[i]) if per[i] else np.nan for i in range(7)]), \
           np.array([len(per[i]) for i in range(7)])

# ---------------- NULL 2 ----------------
def y(r): return 0.5*np.log((1+r)/(1-r))

def kuramoto_tau(N, g_eff, seed, budget=8000, target=0.9):
    rng=np.random.default_rng(seed)
    th=rng.random(N)*2*np.pi
    r0=float(abs(np.mean(np.exp(1j*th))))
    for s in range(budget):
        z=np.mean(np.exp(1j*th)); r=abs(z); psi=np.angle(z)
        th=th+g_eff*r*np.sin(psi-th)
        if r>=target: return s, r0
    return None, r0

def null2(g_eff=0.08, seeds=16, seed0=41501):
    out={}
    for N in (400,800,1600,3200):
        taus=[]; r0s=[]
        for i in range(seeds):
            t,r0=kuramoto_tau(N,g_eff,seed0+N+i)
            if t is not None: taus.append(t); r0s.append(r0)
        out[N]=(taus,r0s)
    # calibrate K' so N=400 a-mean = engine's +1.26 (bridge convention)
    t400=np.mean(out[400][0]); st400=np.mean([2*y(0.9)-2*np.log(x) for x in out[400][1]])
    Kp=(1.26+st400)/t400
    res={}
    for N,(taus,r0s) in out.items():
        a=[t*Kp-(2*y(0.9)-2*np.log(r0)) for t,r0 in zip(taus,r0s)]
        res[N]=(float(np.mean(a)),float(np.std(a)),len(a))
    return res, Kp

if __name__=="__main__":
    t0=time.time()
    print("=== NULL 1: pure-wc sampling through the probe pipeline ===")
    bow,counts=null1()
    meas=np.array([-0.005,-0.006,-0.013,-0.017,-0.027,-0.016,-0.002])
    print("levels : 0.50  0.575  0.65  0.725  0.80  0.875  0.95")
    print("null1  : "+"  ".join(f"{x:+.3f}" for x in bow))
    print("engine : "+"  ".join(f"{x:+.3f}" for x in meas)+"  (16-seed, sem~0.010)")
    print("counts :", counts.tolist(), f" [{time.time()-t0:.0f}s]")
    json.dump(dict(null1=bow.tolist(), meas=meas.tolist()), open("zc188_null1.json","w"))

    print("\n=== NULL 2: finite-N mean-field Kuramoto a(N) ===")
    res,Kp=null2()
    print(f"K'={Kp:.5f} (bridged to engine +1.26 at N=400)")
    for N in (400,800,1600,3200):
        m,sd,n=res[N]
        print(f"N={N:4d}: a_null={m:+.3f} sd={sd:.3f} n={n}")
    print("engine g32 : +1.26 (400) / +2.32 (800) / +1.91 (1600, 4 seeds)")
    print("registered : +1.26 / +2.00 / +3.43")
    json.dump({str(k):v for k,v in res.items()}, open("zc188_null2.json","w"))
    print(f"[{time.time()-t0:.0f}s] verdicts read once, separately.")
