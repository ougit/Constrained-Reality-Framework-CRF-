"""ZC174 probe — zc170_tau.py dynamics verbatim; measurement additions:
full r(t) trace, crossings at {0.1..0.7,0.9,0.95}. One grid, all tests."""
import numpy as np, json, sys, time

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
LEVELS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.9, 0.95)

def run(N, k, gain, seed, budget):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []; lam_acc = []
    cross = {lvl: None for lvl in LEVELS}
    rtrace = []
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
            lam_acc.append(float(np.sort(np.linalg.eigvalsh(L))[1]))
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
        rtrace.append(float(r))
        for lvl in cross:
            if cross[lvl] is None and r > lvl:
                cross[lvl] = s + 1
        if cross[0.95] is not None and s >= 250 and len(kls) >= 200:
            break
    return {"N": N, "gain": gain, "seed": seed,
            "K": 0.05 * gain * float(np.mean(kls[:200])),
            "lam2": float(np.mean(lam_acc)),
            "cross": {str(l): cross[l] for l in LEVELS},
            "rtrace": rtrace}

if __name__ == "__main__":
    gains = [int(g) for g in sys.argv[1:]]
    res, t0 = [], time.time()
    for g in gains:
        for N in (100, 200, 400):
            for sd in (12345, 999, 777):
                row = run(N, 20, g, sd, 1200)
                c = row["cross"]
                print(f"g={g:2d} N={N:4d} s={sd:5d} K={row['K']:.5f} "
                      f"t01={c['0.1']} t03={c['0.3']} t07={c['0.7']} "
                      f"t09={c['0.9']} t095={c['0.95']} "
                      f"[{time.time()-t0:.0f}s]", flush=True)
                res.append(row)
    fn = f"/home/claude/zc174_g{'_'.join(map(str,gains))}.json"
    json.dump(res, open(fn, "w"), indent=0)
    print("WROTE", fn)
