"""
zc150_drift_probe.py — ZC150 candidate session probe
Question (forward-committed): are canonical R-events (firing-reset) DRIFT-FREE
on N_I3, i.e. noise that moves the sector phase but does not SELECT a pattern?

Kill-conditions pre-committed BEFORE this file was run (see session log):
  KP1 DRIFT-PRESENT : |mean dN per R-event| > 3*sem, same sign across strata
                      -> canonical dynamics already select; empty-corner claim dies
  KP2 DRIFT-FREE    : mean dN within noise in every stratum -> narrowing stands (OBS)
  KP3 TAUT          : drift only at r->1 boundary = ZC148 global-phase tautology
Controls: (C1) real-state lift must give N_I3 = 0 exactly, always
          (C2) shuffle-lift must show the same drift verdict (no lift-weld)
P2 (pure math): is N_I3 of an already-complex state invariant under
   uniform-I3 phase e^{i*phi} applied to ALL amplitudes? (global phase)
   and under per-FACTOR uniform phase (e^{i*phi} on one factor)?
Engine: standalone reproduction of ZC148's declared MECHANISM
  (alignment flow + firing-driven re-randomisation as sole disordering source),
  own declared parameters; no claim of numeric match to OBS-ZC123-02.
T-canonical: d_s=3, n_m=5, D=15.
"""
import numpy as np

rng_global = np.random.default_rng(150)
DS, NM, D = 3, 5, 15

# ---------- sector machinery (ZC141 definition, reused verbatim) ----------
def negativity(rho):
    # partial transpose on the NM factor of C^DS (x) C^NM
    r = rho.reshape(DS, NM, DS, NM)
    rpt = r.transpose(0, 3, 2, 1).reshape(D, D)
    ev = np.linalg.eigvalsh((rpt + rpt.conj().T) / 2)  # hermitian by construction
    return (np.abs(ev).sum() - 1) / 2

def N_I3(psi):
    psi = psi / np.linalg.norm(psi)
    rho = np.outer(psi, psi.conj())
    rr = np.real(rho)
    # Neg(Re rho): Re rho may be unnormalised as a state? trace(Re rho)=1 since diag real.
    return negativity(rho) - negativity(rr)

# integrity check (mandatory, ZC141 controls): real -> 0 exact; complex -> >0
def integrity():
    r = np.random.default_rng(1)
    reals = [np.abs(N_I3(r.normal(size=D))) for _ in range(200)]
    comps = [N_I3(r.normal(size=D) + 1j * r.normal(size=D)) for _ in range(200)]
    return max(reals), min(comps), float(np.mean(comps))

# ---------- node layer (declared params; ZC148 mechanism) ----------
M = 30            # nodes
K_ALIGN = 0.5     # alignment strength
SIGMA_OM = 0.2    # natural-frequency spread
DT = 0.1

def step_nodes(theta, omega, fire_rate, rng):
    z = np.exp(1j * theta).mean()
    r, psibar = np.abs(z), np.angle(z)
    theta = theta + DT * (omega + K_ALIGN * r * np.sin(psibar - theta))
    fires = rng.random(M) < fire_rate
    theta[fires] = rng.uniform(0, 2 * np.pi, fires.sum())  # firing-reset
    return theta % (2 * np.pi), int(fires.sum()), r

# ---------- lifts ----------
def make_lift(rng):
    return rng.integers(0, M, size=D)          # scattergun: amplitude k <- node map[k]

def lift_state(theta, mags, mapping):
    return mags * np.exp(1j * theta[mapping])

# ---------- main drift experiment ----------
def drift_run(fire_rate, seeds=30, sweeps=120, shuffle=False):
    """per R-event increment of N_I3, stratified by pre-value tercile"""
    incs = {0: [], 1: [], 2: []}   # tercile -> list of dN per event
    rs = []
    for s in range(seeds):
        rng = np.random.default_rng(10_000 + s)
        theta = rng.uniform(0, 2 * np.pi, M)
        omega = rng.normal(0, SIGMA_OM, M)
        mags = np.abs(rng.normal(1, 0.3, D)) + 0.1
        mapping = make_lift(rng)
        if shuffle:
            mapping = rng.permutation(mapping)  # neutral shuffle of node->sector map
        n_prev = N_I3(lift_state(theta, mags, mapping))
        for _ in range(sweeps):
            theta, nfire, r = step_nodes(theta, omega, fire_rate, rng)
            rs.append(r)
            n_now = N_I3(lift_state(theta, mags, mapping))
            if nfire > 0:
                t = 0 if n_prev < 0.15 else (1 if n_prev < 0.30 else 2)
                incs[t].append((n_now - n_prev) / nfire)
            n_prev = n_now
    out = {}
    for t, v in incs.items():
        v = np.array(v)
        out[t] = (len(v), float(v.mean()) if len(v) else np.nan,
                  float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan)
    return out, float(np.mean(rs))

# ---------- control C1: real lift ----------
def real_control(fire_rate=0.2, seeds=10, sweeps=60):
    worst = 0.0
    for s in range(seeds):
        rng = np.random.default_rng(20_000 + s)
        theta = rng.uniform(0, 2 * np.pi, M)
        omega = rng.normal(0, SIGMA_OM, M)
        mags = np.abs(rng.normal(1, 0.3, D)) + 0.1
        mapping = make_lift(rng)
        for _ in range(sweeps):
            theta, nf, r = step_nodes(theta, omega, fire_rate, rng)
            signs = np.where(np.cos(theta[mapping]) >= 0, 1.0, -1.0)  # real projection lift
            worst = max(worst, abs(N_I3(mags * signs)))
    return worst

# ---------- P2: uniform-phase invariance (pure math) ----------
def p2(seeds=200):
    r = np.random.default_rng(3)
    dg, df = [], []
    for _ in range(seeds):
        psi = r.normal(size=D) + 1j * r.normal(size=D)
        base = N_I3(psi)
        phi = r.uniform(0, 2 * np.pi)
        dg.append(abs(N_I3(psi * np.exp(1j * phi)) - base))          # global phase
        pf = np.kron(np.exp(1j * phi) * np.ones(DS), np.ones(NM))    # phase on d_s factor
        df.append(abs(N_I3(psi * pf) - base))
    return max(dg), max(df), float(np.mean(df))

if __name__ == "__main__":
    mx_real, mn_cplx, mean_cplx = integrity()
    print(f"[integrity] real max|N|={mx_real:.2e}  complex min={mn_cplx:.4f} mean={mean_cplx:.4f}")
    print(f"[C1 real-lift control] worst |N_I3| = {real_control():.2e}")
    gmax, fmax, fmean = p2()
    print(f"[P2] global-phase max dN = {gmax:.2e} | d_s-factor uniform phase max dN = {fmax:.2e} (mean {fmean:.4f})")
    for fr in (0.05, 0.2, 0.6):
        phys, rbar = drift_run(fr)
        shuf, _ = drift_run(fr, shuffle=True)
        print(f"\n[fire_rate={fr}  mean r={rbar:.3f}]")
        for t in (0, 1, 2):
            n1, m1, e1 = phys[t]; n2, m2, e2 = shuf[t]
            v1 = "DRIFT" if (n1 > 30 and abs(m1) > 3 * e1) else "null"
            v2 = "DRIFT" if (n2 > 30 and abs(m2) > 3 * e2) else "null"
            print(f"  tercile {t}: phys n={n1:5d} mean dN/event={m1:+.5f}±{e1:.5f} [{v1}] | "
                  f"shuffle n={n2:5d} mean={m2:+.5f}±{e2:.5f} [{v2}]")
