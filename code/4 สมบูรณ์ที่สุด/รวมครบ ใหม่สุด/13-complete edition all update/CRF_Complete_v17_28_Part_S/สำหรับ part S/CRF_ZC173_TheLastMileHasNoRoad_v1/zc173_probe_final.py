"""ZC173 on the TRUE arc wrapper (zc170_tau.py, verbatim dynamics).
Additions are measurement-only: crossing times at cuts {0.2,0.3,0.4}+0.9,
full normalised-Laplacian spectrum stored at the same sampling sweeps
{50,150,250} (KL-weighted graph, exactly as the arc), lam_eff per the
declared Q3 rule (m-set = {i>=2: lam_i<2*lam2}, harmonic mean).
Early break only when ALL recorded quantities are complete (identical
results to full-budget run). Grid per pre-commit: gains {8,16,24,32},
N {100,200,400}, seeds {12345,999,777}, budget 1200."""
import numpy as np, json, sys, time

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SYNC = 0.90
CUTS = (0.2, 0.3, 0.4)
WINDOW_FACTOR = 2.0

def run(N, k, gain, seed, budget):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []
    lam_acc, spec_acc = [], []
    cross = {lvl: None for lvl in list(CUTS) + [SYNC]}
    rows = np.arange(N)[:, None]
    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]
        if s in (50, 150, 250):
            W = np.zeros((N, N)); W[rows, idx] = Knb
            W = 0.5 * (W + W.T)
            deg = W.sum(axis=1)
            dm = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
            L = np.eye(N) - (dm[:, None] * W * dm[None, :])
            lam = np.sort(np.linalg.eigvalsh(L))
            lam_acc.append(float(lam[1])); spec_acc.append(lam)
        Phi = (Phi + gain * 0.05 * np.mean(
            Knb * np.sin(Phi[idx] - Phi[:, None]), axis=1)) % (2 * np.pi)
        P += EPS0 * rng.normal(size=(N, dim))
        P = np.maximum(P, EPS); P /= P.sum(axis=1, keepdims=True)
        mass = 1.0 + lt * KAPPA
        klm = Knb.mean(axis=1)
        tension = np.mean(Knb * np.sqrt(mass[idx]), axis=1)
        fire = tension > (1 - np.exp(-klm / D0)) * np.sqrt(mass)
        if fire.any():
            tgt = P[idx[fire]].mean(axis=1)
            newP = np.array([rng.dirichlet(a) for a in (tgt + EPS0) / EPS0])
            P[fire] = np.maximum(newP, EPS); lt[fire] += 1
        kls.append(klm.mean())
        r = abs(np.mean(np.exp(1j * Phi)))
        for lvl in cross:
            if cross[lvl] is None and r > lvl:
                cross[lvl] = s + 1
        if cross[SYNC] is not None and s >= 250 and len(kls) >= 200:
            break
    K = 0.05 * gain * float(np.mean(kls[:200]))
    lam2 = float(np.mean(lam_acc))
    spec = np.mean(np.stack(spec_acc), axis=0); spec.sort()
    l2 = spec[1]; tail = spec[1:]
    mset = tail[(tail < WINDOW_FACTOR * l2) & (tail > 1e-12)]
    lam_eff = float(len(mset) / np.sum(1.0 / mset)) if len(mset) else lam2
    return {"N": N, "gain": gain, "seed": seed, "K": K, "lam2": lam2,
            "m_count": int(len(mset)), "lam_eff": lam_eff,
            "t02": cross[0.2], "t03": cross[0.3], "t04": cross[0.4],
            "t09": cross[SYNC]}

if __name__ == "__main__":
    gains = [int(g) for g in sys.argv[1:]]
    res, t0 = [], time.time()
    for g in gains:
        for N in (100, 200, 400):
            for sd in (12345, 999, 777):
                row = run(N, 20, g, sd, 1200)
                res.append(row)
                print(f"g={g:2d} N={N:4d} s={sd:5d} K={row['K']:.5f} "
                      f"l2={row['lam2']:.4f} m={row['m_count']} "
                      f"leff={row['lam_eff']:.4f} t02={row['t02']} "
                      f"t03={row['t03']} t04={row['t04']} t09={row['t09']} "
                      f"[{time.time()-t0:.0f}s]", flush=True)
    fn = f"/home/claude/zc173_true_g{'_'.join(map(str,gains))}.json"
    json.dump(res, open(fn, "w"), indent=1)
    print("WROTE", fn)
