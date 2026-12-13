"""
zc151_leaning_probe.py — ZC151 session probes (reuses zc150_drift_probe.py machinery)
KL1: relaxation clock — locked start, interpolated 1-1/e crossing, fire in
     {0, .01, .02, .03, .05, .08}; two-channel fit 1/tau = fr*M/C + b.
     Pre-committed: KL1-LINEAR (R^2 high, b ~ f=0 control) / KL1-PARTIAL
     (tau_events rising with fr = drift assist) / kill on strong nonlinearity.
KL2: structure sets the sea — ensembles {uniform, ZC150, concentrated},
     each vs OWN random-phase reference, fire {0.1, 0.4}; SEED-LEVEL errors
     (PM-ZC151-01). Pre-committed ordering: concentrated < ZC150 <= uniform.
Also: ZC150 seed-level re-check (PM-ZC151-01 repair record).
Scar embodied here: tau via interpolated threshold crossing ONLY — the
exponential fit on post-stationary samples is forbidden (PM-ZC151-02).
"""
import numpy as np
exec(open('zc150_drift_probe.py').read().split('if __name__')[0])
def make_lift_perm(rng): return rng.permutation(M)[:D]

def relax_mean(fr, seeds=60, sweeps=600):
    acc = np.zeros(sweeps)
    for s in range(seeds):
        rng = np.random.default_rng(60_000 + s)
        theta = np.zeros(M)                       # locked start (N_I3 = 0)
        omega = rng.normal(0, SIGMA_OM, M)
        mags = np.abs(rng.normal(1, 0.3, D)) + 0.1
        mp = make_lift_perm(rng)
        for t in range(sweeps):
            theta, nf, r = step_nodes(theta, omega, fr, rng)
            acc[t] += N_I3(lift_state(theta, mags, mp))
    return acc / seeds

def tau_interp(curve, tail=150):
    stat = curve[-tail:].mean()
    target = stat * (1 - 1/np.e)
    idx = int(np.argmax(curve >= target))
    if idx == 0:
        return np.nan, stat
    x0, x1 = curve[idx-1], curve[idx]
    return (idx - 1) + (target - x0) / (x1 - x0), stat

def stationary_seedmeans(fr, magfun, seeds=30, sweeps=160, burn=60, seed0=70_000):
    means = []
    for s in range(seeds):
        rng = np.random.default_rng(seed0 + s)
        theta = rng.uniform(0, 2*np.pi, M)
        omega = rng.normal(0, SIGMA_OM, M)
        mags = magfun(rng)
        mp = make_lift_perm(rng)
        v = []
        for t in range(sweeps):
            theta, nf, r = step_nodes(theta, omega, fr, rng)
            if t >= burn:
                v.append(N_I3(lift_state(theta, mags, mp)))
        means.append(np.mean(v))
    return np.array(means)

def ref_measure(magfun, n=2000, seed=777):
    rng = np.random.default_rng(seed)
    return np.array([N_I3(magfun(rng) * np.exp(1j * rng.uniform(0, 2*np.pi, D)))
                     for _ in range(n)])

ENSEMBLES = {
    "uniform":      lambda r: np.ones(D),
    "ZC150":        lambda r: np.abs(r.normal(1, 0.3, D)) + 0.1,
    "concentrated": lambda r: np.where(np.arange(D) == 0, 3.0, 0.3),
}

if __name__ == "__main__":
    print("== KL1: relaxation clock ==")
    rows = []
    for fr in (0.0, 0.01, 0.02, 0.03, 0.05, 0.08):
        tau, stat = tau_interp(relax_mean(fr))
        rows.append((fr, tau))
        ev = tau * fr * M if fr > 0 else float('nan')
        print(f"  fire={fr:.2f}: stat={stat:.4f} tau={tau:7.2f} tau_events={ev:6.1f}")
    frs = np.array([r[0] for r in rows[1:]]); inv = np.array([1/r[1] for r in rows[1:]])
    A = np.vstack([frs, np.ones_like(frs)]).T
    (slope, b), *_ = np.linalg.lstsq(A, inv, rcond=None)
    r2 = 1 - ((inv - A@[slope, b])**2).sum() / ((inv - inv.mean())**2).sum()
    print(f"  fit: slope={slope:.3f} intercept={b:.5f} R2={r2:.3f} C=M/slope={M/slope:.1f}")

    print("== KL2: structure sets the sea (seed-level) ==")
    for name, f in ENSEMBLES.items():
        ref = ref_measure(f)
        out = [f"{name}: ref={ref.mean():.4f}"]
        for fr in (0.1, 0.4):
            sm = stationary_seedmeans(fr, f)
            sem = np.sqrt(sm.var(ddof=1)/len(sm) + ref.var()/len(ref))
            out.append(f"f={fr}: d={sm.mean()-ref.mean():+.4f}±{sem:.4f}")
        print("  " + " | ".join(out))
