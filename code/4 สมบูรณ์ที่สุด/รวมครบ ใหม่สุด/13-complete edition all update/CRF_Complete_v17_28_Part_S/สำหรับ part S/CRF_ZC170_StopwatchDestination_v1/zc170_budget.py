#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc170_budget.py -- is K_c's growth with N real, or an artefact of a fixed
sweep budget?

THE SUSPICION (mine, and it must be tested before any derivation):
ZC169 measured K_c at a FIXED budget of 300 sweeps. But time-to-sync grows
with N (measured: 160 -> 230 sweeps for N = 100 -> 800). A larger system given
the same clock will therefore FAIL to reach the sync criterion at a coupling
that is in fact sufficient -- and will be scored as "below threshold". K_c
would then appear to grow with N for purely instrumental reasons. This would
be the THIRD PWA-24 probe-malformed catch in this arc.

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM-ARTEFACT : with a long budget, K_c(N) flattens; the log-log slope
                     falls below +0.10
                     -> the N-dependence is not real; K_c is (near) constant;
                        OBS-ZC169-02's reading (3) must be corrected a THIRD
                        time.
  CONFIRM-PHYSICS  : K_c keeps growing (slope > +0.20) even at long budget
                     -> the N-dependence is real; proceed to the spectral-gap
                        derivation.
  AMBIGUOUS (0.10-0.20): report as such; derive nothing.

Method: same Kuramoto-form fit (r^2 = 1 - K_c/K) that ZC169 validated, but at
three budgets -- 300 (the ZC169 value), 900, and 1800 -- so the trend in
BUDGET is visible, not just the trend in N. If K_c falls as budget rises, the
budget was the binding constraint, not the coupling.

Also recorded: spectral gap lambda_2 of the k-NN DKL graph, and mean degree,
so that if the physics IS real the raw material for a derivation is already in
hand. Measured, not assumed.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SEEDS = [12345, 999]


def run_once(N, k, gain, seed, budget, want_spec=False):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []
    lam2 = None
    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        rows = np.arange(N)[:, None]
        Knb = KL[rows, idx]

        if want_spec and s == budget - 1:
            # symmetrised adjacency of the k-NN graph, weighted by KL
            W = np.zeros((N, N))
            W[rows, idx] = Knb
            W = 0.5 * (W + W.T)
            deg = W.sum(axis=1)
            with np.errstate(divide='ignore'):
                dm = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
            L = np.eye(N) - (dm[:, None] * W * dm[None, :])
            ev = np.linalg.eigvalsh(L)
            lam2 = float(np.sort(ev)[1])          # algebraic connectivity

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
    r = float(abs(np.mean(np.exp(1j * Phi))))
    return r, float(np.mean(kls[-40:])), lam2


def fit_Kc(N, k, gains, budget):
    pts = []
    for g in gains:
        rs, ms = [], []
        for sd in SEEDS:
            r, m, _ = run_once(N, k, g, sd, budget)
            rs.append(r); ms.append(m)
        pts.append({'K': 0.05 * g * float(np.mean(ms)),
                    'r': float(np.mean(rs))})
    sup = [p for p in pts if p['r'] > 0.30]
    if len(sup) < 4:
        return None
    x = np.array([1.0 / p['K'] for p in sup])
    y = np.array([p['r'] ** 2 for p in sup])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ssr = float(np.sum((y - pred) ** 2)); sst = float(np.sum((y - y.mean())**2))
    return {'Kc': float(-coef[0]), 'R2': 1 - ssr / sst if sst > 0 else np.nan,
            'intercept': float(coef[1])}


if __name__ == '__main__':
    k = 20
    gains = [1.0 * 1.4 ** i for i in range(11)]
    Ns = [100, 200, 400]
    out = {}
    print('K_c(N) at three sweep budgets. If the budget was the binding')
    print('constraint, K_c must FALL as the budget rises.\n')
    print(f"{'budget':>7} | " + ' | '.join(f'N={n:<4}' for n in Ns) + ' | slope')
    print('-' * 56)
    for budget in (300, 900, 1800):
        row, Kcs = [], []
        for N in Ns:
            f = fit_Kc(N, k, gains, budget)
            Kcs.append(f['Kc'] if f else np.nan)
            row.append(f'{f["Kc"]:.5f}' if f else '  --  ')
        Kv = np.array(Kcs); Nv = np.array(Ns, dtype=float)
        good = ~np.isnan(Kv)
        slope = float(np.polyfit(np.log(Nv[good]), np.log(Kv[good]), 1)[0]) \
            if good.sum() >= 2 else np.nan
        out[budget] = {'Kc': Kcs, 'slope': slope}
        print(f'{budget:>7} | ' + ' | '.join(f'{v:>6}' for v in row) +
              f' | {slope:+.3f}')
        sys.stdout.flush()

    s300 = out[300]['slope']; s1800 = out[1800]['slope']
    print()
    print(f'slope at budget  300 : {s300:+.3f}   (ZC169 measured +0.28)')
    print(f'slope at budget 1800 : {s1800:+.3f}')
    if s1800 < 0.10:
        v = ('CONFIRM-ARTEFACT: the N-growth was the sweep budget. '
             'K_c is (near) constant.')
    elif s1800 > 0.20:
        v = 'CONFIRM-PHYSICS: the N-growth survives a 6x budget. It is real.'
    else:
        v = 'AMBIGUOUS: report, derive nothing.'
    print(f'>>> {v}')

    # spectral gap, for the derivation if the physics is real
    print('\nspectral gap of the k-NN D_KL graph (normalised Laplacian):')
    for N in Ns:
        _, _, l2 = run_once(N, k, 1.0, 12345, 200, want_spec=True)
        print(f'  N={N:>4}, k={k}: lambda_2 = {l2:.5f}   '
              f'(k/N = {k/N:.4f})')
        out.setdefault('lam2', {})[N] = l2
        sys.stdout.flush()

    json.dump(out, open('/home/claude/zc170_budget.json', 'w'), indent=1,
              default=str)
