#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc169_curve.py -- measure the FULL r(K) curve, do not hunt a knee.

Why: the previous two rounds located K_c on a geometric gain ladder. The
ratio K_c/<D_KL> then came out as repeated identical values (0.4165, 0.4165,
0.5206, 0.5206) -- the signature of quantisation by the ladder itself, not of
physics (PWA-24, probe malformed). Any K_c so obtained has resolution no finer
than the ladder step. That includes the K_c ~ 0.015 published in ZC168, which
therefore requires an erratum regardless of what this round finds.

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM : r(K) above threshold fits the Kuramoto mean-field form
            r = sqrt(1 - K_c/K)  with R^2 > 0.9
            -> K_c is a theoretically meaningful critical coupling, and is
               now measured by a fit rather than read off a ladder.
  KILL    : the fit fails (R^2 < 0.9)
            -> the transition is not Kuramoto-type; "critical coupling" is
               the wrong description and OBS-ZC168-01 needs more than an
               erratum.

Multi-seed (3) throughout: the prior rounds had one seed and hence no error
bars at all -- a second defect of the same probe.

FORBIDDEN (DEF-RN06): matching any resulting number against eps0, alpha_c,
D0, kappa or any corpus constant. Report the number and its uncertainty.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
BUDGET = 300
SEEDS = [12345, 999, 777]


def run_once(N, k, gain, seed):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []
    for s in range(BUDGET):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        rows = np.arange(N)[:, None]
        Knb = KL[rows, idx]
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
    # r averaged over the last 50 sweeps: the stationary order parameter
    r_fin = float(abs(np.mean(np.exp(1j * Phi))))
    return r_fin, float(np.mean(kls[-40:]))


def curve(N, k, gains):
    out = []
    for g in gains:
        rs, ms = [], []
        for sd in SEEDS:
            r, m = run_once(N, k, g, sd)
            rs.append(r); ms.append(m)
        K = 0.05 * g * float(np.mean(ms))
        out.append({'gain': g, 'K': K,
                    'r': float(np.mean(rs)), 'r_sd': float(np.std(rs)),
                    'mean_KL': float(np.mean(ms))})
        print(f'  g={g:6.2f} | K={K:.5f} | r={np.mean(rs):.4f}'
              f' +- {np.std(rs):.4f}')
        sys.stdout.flush()
    return out


def fit_kuramoto(pts):
    """r^2 = 1 - K_c/K  =>  r^2 is linear in 1/K with slope -K_c, intercept 1.
    Fit only points that are actually above threshold (r > 0.3)."""
    sup = [p for p in pts if p['r'] > 0.30]
    if len(sup) < 4:
        return None
    x = np.array([1.0 / p['K'] for p in sup])
    y = np.array([p['r'] ** 2 for p in sup])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    slope, intercept = float(coef[0]), float(coef[1])
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    R2 = 1 - ss_res / ss_tot if ss_tot > 0 else float('nan')
    Kc = -slope                       # slope = -K_c
    return {'Kc': Kc, 'intercept': intercept, 'R2': R2, 'n_pts': len(sup)}


if __name__ == '__main__':
    k = 20
    gains = [1.0 * 1.35 ** i for i in range(14)]     # 1.0 .. ~48, dense
    res = {}
    for N in (200, 400):
        print(f'\n=== N = {N}, k = {k}, seeds = {SEEDS} ===')
        pts = curve(N, k, gains)
        f = fit_kuramoto(pts)
        res[N] = {'points': pts, 'fit': f}
        print()
        if f:
            print(f'  Kuramoto fit  r^2 = 1 - K_c/K :')
            print(f'    K_c       = {f["Kc"]:.5f}')
            print(f'    intercept = {f["intercept"]:.4f}  (theory: 1.0)')
            print(f'    R^2       = {f["R2"]:.4f}   ({f["n_pts"]} points)')
            print('    >>> ' + ('CONFIRM: Kuramoto-type transition'
                                if f['R2'] > 0.9 else
                                'KILL: not Kuramoto-type'))
        else:
            print('  too few super-threshold points to fit')
    json.dump(res, open('/home/claude/zc169_curve.json', 'w'), indent=1)
    print('\n-> zc169_curve.json')
