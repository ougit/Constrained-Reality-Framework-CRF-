#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc169_sigma.py -- does sigma_Omega have a referent after all?

The proposal (from the author, reconstructing the WaveDeriv v2 situation):
omega_i was MAPPED onto Omega_i = D_KL(C_i || P) -- the per-node informational
divergence. If so, sigma_Omega = sd(D_KL across nodes), which DOES exist and
IS measurable, and NOT-ZC168-01 must be withdrawn.

PRE-COMMITTED (PWA-19):
  CONFIRM-REFERENT : (2/pi)*sd(<D_KL>_i) ~= 0.0637 (within, say, 25%)
                     -> sigma_Omega has a referent; I was wrong; withdraw
                        NOT-ZC168-01.
  KILL             : the value is far from 0.0637
                     -> no referent even under the most charitable reading;
                        NOT-ZC168-01 stands.
  THIRD (must not be ruled out): the value lands near 0.0637 by accident of
                     scale. Guard: check stability across N, and check whether
                     WaveDeriv's own <D_KL> = 0.138 is even reproducible --
                     my engines give ~0.052, a factor of 2.65 apart. That
                     discrepancy is itself evidence about what era/engine the
                     0.0637 was computed in.

Measured, several candidate readings of "the spread of Omega":
  A) sd over nodes of <D_KL>_i  (neighbour-mean per node)   <- the proposal
  B) sd over ALL pairs of D_KL_ij                            (full matrix)
  C) sd over nodes of D_KL(P_i || Pbar)  (divergence from the mean field)
  D) sd of the constraint mass Omega = node_mass - 1
Each is a thing that exists. Which, if any, gives 0.0637 through (2/pi)?
"""
import numpy as np, json

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
TARGET_KC = 0.0637
TARGET_SIGMA = TARGET_KC * np.pi / 2      # 0.1001


def measure(N=500, k=20, seed=12345, sweeps=300):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N)
    rec = []
    for s in range(sweeps):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        rows = np.arange(N)[:, None]
        Knb = KL[rows, idx]

        Phi = (Phi + 0.05 * np.mean(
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

        if s >= sweeps - 100:      # stationary window
            # A) sd over nodes of neighbour-mean D_KL
            A = float(np.std(klm))
            # B) sd over all off-diagonal pairs
            off = KL[~np.eye(N, dtype=bool)]
            B = float(np.std(off))
            # C) divergence of each P_i from the mean field Pbar
            Pbar = P.mean(axis=0); Pbar /= Pbar.sum()
            C_i = np.sum(P * (np.log(P + EPS) - np.log(Pbar + EPS)), axis=1)
            C = float(np.std(C_i))
            # D) spread of the constraint mass
            D = float(np.std(mass - 1.0))
            rec.append({'A': A, 'B': B, 'C': C, 'D': D,
                        'meanKL': float(klm.mean()),
                        'meanC': float(C_i.mean())})
    m = {k2: float(np.mean([r[k2] for r in rec])) for k2 in rec[0]}
    return m


if __name__ == '__main__':
    print(f'target: K_c = {TARGET_KC}  =>  sigma_Omega must be '
          f'{TARGET_SIGMA:.4f}\n')
    out = {}
    for N in (200, 500, 1000):
        m = measure(N=N)
        out[N] = m
        print(f'--- N = {N} ---')
        print(f"  <D_KL> (neighbour-mean)      = {m['meanKL']:.5f}"
              f"   [WaveDeriv quotes 0.138]")
        print(f"  <D_KL(P_i||Pbar)>            = {m['meanC']:.5f}")
        for key, label in [('A', 'sd of <D_KL>_i  (the proposal)'),
                           ('B', 'sd of all pairs D_KL_ij       '),
                           ('C', 'sd of D_KL(P_i||Pbar)         '),
                           ('D', 'sd of constraint mass Omega   ')]:
            s = m[key]
            kc = (2 / np.pi) * s
            ratio = kc / TARGET_KC
            flag = 'CONFIRM' if 0.75 <= ratio <= 1.25 else ''
            print(f'  {label} : sd={s:.5f} -> (2/pi)sd={kc:.5f}'
                  f'  ({ratio:5.2f}x target) {flag}')
        print()

    json.dump(out, open('/home/claude/zc169_sigma.json', 'w'), indent=1)
