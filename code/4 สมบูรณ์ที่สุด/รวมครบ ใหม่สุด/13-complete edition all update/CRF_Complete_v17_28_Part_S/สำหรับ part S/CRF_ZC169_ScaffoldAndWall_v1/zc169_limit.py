#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc169_limit.py -- does K_c(N) saturate or diverge?

PRE-COMMITTED (PWA-19), before any output:
  SATURATION : K_c(N) flattens across N = 100..800
               -> a finite K_c(inf) exists; large systems can order;
                  the object to derive is K_c(inf).
  DIVERGENCE : K_c ~ N^a with no flattening (a > 0.2, monotone)
               -> the thermodynamic limit never orders. This is a large claim
                  about CRF and is to be reported with maximum care, not
                  celebrated.
Both are real results. Neither is failure.

PRE-REGISTERED CONSEQUENCE (declared before the data): if K_c diverges, then
LEM-ZC167-01 remains algebraically true (sync is still a fixed point) but the
TIME to reach the absorbing manifold diverges with N. That materially weakens
ZC168's claim that "late-era dephasing quenches" -- it would quench only for
finite N, on a timescale growing with N. I commit now to reporting this even
though it damages a paper written earlier today.

Therefore also measured: time-to-sync at FIXED super-critical coupling, which
is what actually decides the physical claim.

Method: K_c from the Kuramoto fit r^2 = 1 - K_c/K (the form confirmed at
R^2 > 0.9 in zc169_curve.py), 3 seeds, dense gain ladder. No knee-hunting.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
BUDGET = 300
SEEDS = [12345, 999, 777]


def run_once(N, k, gain, seed, budget=BUDGET, track_sync=False):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []
    t_sync = None
    for s in range(budget):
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
        if track_sync and t_sync is None:
            if abs(np.mean(np.exp(1j * Phi))) > 0.90:
                t_sync = s
    r = float(abs(np.mean(np.exp(1j * Phi))))
    return r, float(np.mean(kls[-40:])), t_sync


def fit_Kc(N, k, gains):
    pts = []
    for g in gains:
        rs, ms = [], []
        for sd in SEEDS:
            r, m, _ = run_once(N, k, g, sd)
            rs.append(r); ms.append(m)
        pts.append({'K': 0.05 * g * float(np.mean(ms)),
                    'r': float(np.mean(rs))})
    sup = [p for p in pts if p['r'] > 0.30]
    if len(sup) < 4:
        return None, pts
    x = np.array([1.0 / p['K'] for p in sup])
    y = np.array([p['r'] ** 2 for p in sup])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ssr = float(np.sum((y - pred) ** 2)); sst = float(np.sum((y - y.mean())**2))
    R2 = 1 - ssr / sst if sst > 0 else float('nan')
    return {'Kc': float(-coef[0]), 'intercept': float(coef[1]),
            'R2': R2, 'n': len(sup)}, pts


if __name__ == '__main__':
    k = 20
    gains = [1.0 * 1.35 ** i for i in range(13)]
    Ns = [100, 200, 400, 800]
    rows = []
    print(f'{"N":>5} | {"K_c":>8} | {"R^2":>6} | {"intercept":>9}')
    print('-' * 40)
    for N in Ns:
        f, pts = fit_Kc(N, k, gains)
        if f:
            rows.append({'N': N, **f})
            print(f'{N:>5} | {f["Kc"]:>8.5f} | {f["R2"]:>6.3f} |'
                  f' {f["intercept"]:>9.3f}')
        sys.stdout.flush()

    K = np.array([r['Kc'] for r in rows])
    Nv = np.array([r['N'] for r in rows], dtype=float)
    a = float(np.polyfit(np.log(Nv), np.log(K), 1)[0])
    print(f'\nlog-log slope  K_c ~ N^a  =>  a = {a:+.4f}')
    # is it flattening? compare successive local slopes
    loc = [float((np.log(K[i+1]) - np.log(K[i])) /
                 (np.log(Nv[i+1]) - np.log(Nv[i]))) for i in range(len(K)-1)]
    print('local slopes  :', ' '.join(f'{s:+.3f}' for s in loc))
    if a > 0.2 and loc[-1] > 0.15:
        verdict = 'DIVERGENCE (no flattening) -- report with maximum care'
    elif abs(a) <= 0.2 or loc[-1] < 0.08:
        verdict = 'SATURATION (flattening) -- K_c(inf) finite'
    else:
        verdict = 'AMBIGUOUS -- report as such'
    print(f'>>> {verdict}')

    # --- time-to-sync at FIXED supercritical coupling ---
    print('\ntime-to-sync at fixed gain g=16 (supercritical for all N):')
    tsync = []
    for N in Ns:
        ts = []
        for sd in SEEDS:
            _, _, t = run_once(N, k, 16.0, sd, budget=600, track_sync=True)
            ts.append(t if t is not None else 600)
        tsync.append({'N': N, 't_mean': float(np.mean(ts)),
                      't_sd': float(np.std(ts))})
        print(f'  N={N:>4} : t_sync = {np.mean(ts):6.1f} +- {np.std(ts):.1f}')
        sys.stdout.flush()

    json.dump({'Kc_rows': rows, 'slope_a': a, 'local': loc,
               'verdict': verdict, 'tsync': tsync},
              open('/home/claude/zc169_limit.json', 'w'), indent=1)
    print('\n-> zc169_limit.json')
