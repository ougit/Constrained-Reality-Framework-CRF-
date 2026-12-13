#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc171_K.py -- HYP-ZC171-03: the malformed term is K, not lambda_2.

WHAT THE PREVIOUS PROBE FOUND (zc171_dkl.py):
The lambda_2-weight suspicion was KILLED on its slope clause (weighted vs
unweighted lambda_2 trend alike in N: -0.094 vs -0.072, diff 0.023 < 0.05).
But its DIAGNOSTIC overturned my own mechanism and named a different one:

    <Knb>  (k-NN edge weight, what the ENGINE actually couples with):
        0.0480 -> 0.0521 -> 0.0507      FLAT in N
    <D_KL> (all-pairs mean, what ZC169/ZC170 built K from):
        0.1139 -> 0.1672 -> 0.2147      GROWS in N (~ln N)
    ratio: 0.42 -> 0.31 -> 0.24         COLLAPSES

The engine's phase update is
    Phi += gain * 0.05 * mean(Knb * sin(dPhi))
i.e. the coupling that ACTS is built from the k-NN weights, which are
scale-invariant. But ZC170 reported
    K = 0.05 * gain * <mean k-NN row mean>   ... via kls[]
Note kls[] IS klm.mean() = the k-NN row mean -- so ZC170's K is ALREADY the
k-NN quantity, not the all-pairs one. This probe checks that directly and asks
whether ANY K-definition flattens the drift.

THE TEST: recompute the product under three K-definitions on the SAME
trajectories, same tau, same lambda_2:
    K_zc170 = 0.05*gain*mean(klm)          (as ZC170: k-NN row means)
    K_knb   = 0.05*gain*mean(Knb)          (k-NN edge mean; should equal above)
    K_all   = 0.05*gain*mean(D_KL offdiag) (all-pairs; the inflating one)

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM-C : |log-log slope of tau*K*lam2 vs N| < 0.04 for SOME K-definition
              (i.e. substantially flatter than the -0.094 baseline)
              -> K was the malformed term; 2.046 was measured with a
                 mis-specified coupling; OBS-ZC170-01 must be re-based and
                 GAP-ZC170-01 may be asking about an artefact.
  KILL-C    : every K-definition leaves the slope beyond -0.07
              -> K is not the culprit either. BOTH my mechanisms are dead.
                 The drift is elsewhere. Do not patch with an exponent.
  AMBIGUOUS : 0.04 - 0.07 -> report; derive nothing.

PWA-24 self-check: tau and lambda_2 are computed ONCE per trajectory and shared
across all three K-definitions. Only K changes between arms. No seed noise can
enter the comparison. The engine is untouched (verbatim V21.3 dynamics).
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SYNC = 0.90
SEEDS = [12345, 999]
SAMPLE_SWEEPS = (50, 150, 250)


def lam2_from(W):
    deg = W.sum(axis=1)
    with np.errstate(divide='ignore'):
        dm = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
    L = np.eye(W.shape[0]) - (dm[:, None] * W * dm[None, :])
    return float(np.sort(np.linalg.eigvalsh(L))[1])


def run(N, k, gain, seed, budget):
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N)
    kls = []          # klm.mean() per sweep -- ZC170's K basis
    knb_all = []      # Knb.mean() per sweep -- k-NN edge mean
    allp = []         # off-diagonal D_KL mean -- all-pairs
    lam_w = []
    tau = None
    rows = np.arange(N)[:, None]

    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]

        if s in SAMPLE_SWEEPS:
            W = np.zeros((N, N)); W[rows, idx] = Knb
            W = 0.5 * (W + W.T)
            lam_w.append(lam2_from(W))

        # record all three coupling bases every sweep (first 200, as ZC170)
        if s < 200:
            knb_all.append(float(Knb.mean()))
            off = KL[~np.eye(N, dtype=bool)]
            allp.append(float(off.mean()))

        # ---- engine, verbatim ----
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

        if tau is None and abs(np.mean(np.exp(1j * Phi))) > SYNC:
            tau = s + 1

    return (tau,
            float(np.mean(kls[:200])),      # ZC170 basis
            float(np.mean(knb_all)),        # k-NN edge basis
            float(np.mean(allp)),           # all-pairs basis
            float(np.mean(lam_w)))


if __name__ == '__main__':
    k = 20
    BUDGET = 1200
    Ns = (100, 200, 400)
    gains = (8, 12, 16, 24, 32)
    ARMS = ('zc170', 'knb', 'all')

    rows = []
    print('HYP-ZC171-03 -- is K the malformed term?')
    print(f'sync r > {SYNC}; budget {BUDGET}; k = {k}; seeds {SEEDS}')
    print('tau and lambda_2 shared across arms; only K differs.\n')
    print(f"{'N':>4} {'gain':>5} | {'tau':>5} {'lam2':>6} | "
          f"{'K_zc170':>8} {'K_knb':>8} {'K_all':>8} | "
          f"{'p_zc170':>8} {'p_knb':>8} {'p_all':>8}")
    print('-' * 88)

    for N in Ns:
        for g in gains:
            a = {kk: [] for kk in ('tau', 'kz', 'kn', 'ka', 'l2')}
            for sd in SEEDS:
                t, kz, kn, ka, l2 = run(N, k, g, sd, BUDGET)
                if t is None:
                    t = BUDGET
                a['tau'].append(t); a['kz'].append(0.05 * g * kz)
                a['kn'].append(0.05 * g * kn); a['ka'].append(0.05 * g * ka)
                a['l2'].append(l2)
            tau = float(np.mean(a['tau'])); l2 = float(np.mean(a['l2']))
            Kz = float(np.mean(a['kz'])); Kn = float(np.mean(a['kn']))
            Ka = float(np.mean(a['ka']))
            r = {'N': N, 'gain': g, 'tau': tau, 'lam2': l2,
                 'K_zc170': Kz, 'K_knb': Kn, 'K_all': Ka,
                 'p_zc170': tau * Kz * l2, 'p_knb': tau * Kn * l2,
                 'p_all': tau * Ka * l2, 'censored': tau >= BUDGET}
            rows.append(r)
            m = '*' if r['censored'] else ' '
            print(f"{N:>4} {g:>5} | {tau:>5.0f}{m}{l2:>6.4f} | "
                  f"{Kz:>8.5f} {Kn:>8.5f} {Ka:>8.5f} | "
                  f"{r['p_zc170']:>8.4f} {r['p_knb']:>8.4f} "
                  f"{r['p_all']:>8.4f}")
            sys.stdout.flush()

    good = [r for r in rows if not r['censored']]

    def stats(key):
        v = np.array([r[key] for r in good])
        xs, ys = [], []
        for N in Ns:
            w = [r[key] for r in good if r['N'] == N]
            if w:
                xs.append(N); ys.append(np.mean(w))
        sl = float(np.polyfit(np.log(xs), np.log(ys), 1)[0]) \
            if len(xs) >= 2 else np.nan
        return v.mean(), v.std() / v.mean(), sl

    print()
    print(f"{'arm':>10} | {'mean':>8} {'CV':>7} | {'slope vs N':>11}")
    print('-' * 44)
    res = {}
    for arm in ARMS:
        mu, cv, sl = stats(f'p_{arm}')
        res[arm] = {'mean': float(mu), 'cv': float(cv), 'slope': float(sl)}
        print(f'{arm:>10} | {mu:>8.4f} {cv*100:>6.1f}% | {sl:>+11.3f}')

    print(f'\n(baseline from zc171_dkl.py: slope = -0.094)')
    print(f'{len(good)}/{len(rows)} uncensored\n')

    best = min(ARMS, key=lambda x: abs(res[x]['slope']))
    bs = abs(res[best]['slope'])
    if bs < 0.04:
        v = (f"CONFIRM-C: arm '{best}' flattens the drift "
             f"(|slope| = {bs:.3f} < 0.04).\n    K was the malformed term. "
             f"2.046 was measured with a mis-specified coupling.\n    "
             f"OBS-ZC170-01 must be re-based; GAP-ZC170-01 may be asking "
             f"about an artefact.")
    elif all(abs(res[x]['slope']) > 0.07 for x in ARMS):
        v = ("KILL-C: every K-definition leaves the slope beyond -0.07.\n    "
             "K is NOT the culprit. Both my mechanisms are dead.\n    "
             "The drift is elsewhere. Do not patch with an exponent.")
    else:
        v = (f"AMBIGUOUS (best |slope| = {bs:.3f}, arm '{best}'): "
             f"report; derive nothing.")
    print(f'>>> {v}')

    print('\nCoupling-basis growth with N (mechanism check):')
    print(f"{'N':>5} | {'K_zc170':>9} {'K_knb':>9} {'K_all':>9} "
          f"| {'K_all/K_knb':>11}")
    print('-' * 52)
    for N in Ns:
        z = np.mean([r['K_zc170'] for r in good if r['N'] == N])
        n = np.mean([r['K_knb'] for r in good if r['N'] == N])
        aa = np.mean([r['K_all'] for r in good if r['N'] == N])
        print(f'{N:>5} | {z:>9.5f} {n:>9.5f} {aa:>9.5f} | {aa/n:>11.4f}')

    json.dump({'rows': rows, 'res': res},
              open('/home/claude/zc171_K.json', 'w'), indent=1, default=str)
