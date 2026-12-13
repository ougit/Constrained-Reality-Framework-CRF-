#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc171_dkl.py -- HYP-ZC171-02: is tau*K*lambda_2 a malformed instrument?

THE SUSPICION (author's): D_KL does three jobs at once in this engine --
it CHOOSES the neighbours (argpartition), it WEIGHTS the coupling
(K = 0.05*gain*<D_KL>), and it SETS the firing threshold. So K and lambda_2
are not independent: lambda_2 is the spectral gap of a Laplacian whose edge
weights ARE D_KL. The mean-field form tau ~ 1/(K*lambda_2) assumes they are
two separate things. In this engine they are one thing wearing two hats.

If so, the N-drift in the product (2.046 shrinking, the 1.26 excess growing)
is instrument contamination, not physics -- and no loop restoration is needed
to explain it.

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM-B : |slope_w - slope_u| > 0.10 (log-log vs N) AND CV_u < CV_w
              -> the double appearance of D_KL carries the drift.
  KILL-B    : |slope_w - slope_u| <= 0.05 AND CV_u >= CV_w
              -> not the culprit. HYP-ZC171-02 dies. No exponent patching.
  AMBIGUOUS : 0.05 - 0.10 -> report, derive nothing.

Diagnostic (no verdict rides on it): does <Knb> (k-NN edge weight) fall with N
while <D_KL> (all-pairs, which sets K) stays flat? That is the named mechanism.

PWA-24 self-check: K identical in both arms (untouched). Only the Laplacian
weights differ. Both lambda_2 computed from the SAME trajectory at the SAME
sweeps, so no seed noise enters the comparison.

Engine dynamics verbatim from V21.3 / zc170_tau.py. Measurement wrapper only.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SYNC = 0.90                 # same absorbing-manifold criterion as ZC170
SEEDS = [12345, 999]
SAMPLE_SWEEPS = (50, 150, 250)   # same as zc170_tau.py


def lam2_from(W):
    """algebraic connectivity of normalised Laplacian of symmetric W"""
    deg = W.sum(axis=1)
    with np.errstate(divide='ignore'):
        dm = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
    L = np.eye(W.shape[0]) - (dm[:, None] * W * dm[None, :])
    return float(np.sort(np.linalg.eigvalsh(L))[1])


def run(N, k, gain, seed, budget):
    """One trajectory. Returns tau, K-basis mean_KL, lam2_weighted,
    lam2_unweighted, <Knb> (k-NN edge mean), <D_KL> all-pairs mean."""
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N)
    kls = []                      # mean of k-NN row means -> sets K (as ZC170)
    lam_w, lam_u = [], []
    knb_mean, allp_mean = [], []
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
            # SAME neighbour set for both arms; only the weights differ.
            Ww = np.zeros((N, N)); Ww[rows, idx] = Knb
            Ww = 0.5 * (Ww + Ww.T)
            lam_w.append(lam2_from(Ww))

            Wu = np.zeros((N, N)); Wu[rows, idx] = 1.0
            Wu = 0.5 * (Wu + Wu.T)
            lam_u.append(lam2_from(Wu))

            knb_mean.append(float(Knb.mean()))
            off = KL[~np.eye(N, dtype=bool)]
            allp_mean.append(float(off.mean()))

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

    return (tau, float(np.mean(kls[:200])),
            float(np.mean(lam_w)), float(np.mean(lam_u)),
            float(np.mean(knb_mean)), float(np.mean(allp_mean)))


if __name__ == '__main__':
    k = 20
    BUDGET = 1200
    Ns = (100, 200, 400)
    gains = (8, 12, 16, 24, 32)

    rows = []
    print(f'HYP-ZC171-02 -- D_KL double-appearance test')
    print(f'sync r > {SYNC}; budget {BUDGET}; k = {k}; seeds {SEEDS}\n')
    print(f"{'N':>4} {'gain':>5} | {'K':>8} {'lam2_w':>7} {'lam2_u':>7} "
          f"{'tau':>6} | {'prod_w':>8} {'prod_u':>8}")
    print('-' * 72)

    for N in Ns:
        for g in gains:
            acc = {'tau': [], 'K': [], 'lw': [], 'lu': [], 'knb': [], 'ap': []}
            for sd in SEEDS:
                t, mkl, lw, lu, knb, ap = run(N, k, g, sd, BUDGET)
                if t is None:
                    t = BUDGET
                acc['tau'].append(t); acc['K'].append(0.05 * g * mkl)
                acc['lw'].append(lw); acc['lu'].append(lu)
                acc['knb'].append(knb); acc['ap'].append(ap)
            tau = float(np.mean(acc['tau'])); K = float(np.mean(acc['K']))
            lw = float(np.mean(acc['lw'])); lu = float(np.mean(acc['lu']))
            pw = tau * K * lw; pu = tau * K * lu
            cen = tau >= BUDGET
            rows.append({'N': N, 'gain': g, 'K': K, 'lam2_w': lw,
                         'lam2_u': lu, 'tau': tau, 'prod_w': pw,
                         'prod_u': pu, 'censored': cen,
                         'knb': float(np.mean(acc['knb'])),
                         'allpairs': float(np.mean(acc['ap']))})
            m = '*' if cen else ' '
            print(f'{N:>4} {g:>5} | {K:>8.5f} {lw:>7.4f} {lu:>7.4f} '
                  f'{tau:>6.0f}{m}| {pw:>8.4f} {pu:>8.4f}')
            sys.stdout.flush()

    good = [r for r in rows if not r['censored']]
    pw = np.array([r['prod_w'] for r in good])
    pu = np.array([r['prod_u'] for r in good])
    cv_w = float(pw.std() / pw.mean())
    cv_u = float(pu.std() / pu.mean())

    # N-trend of each product (mean over gains at each N)
    def slope(key):
        xs, ys = [], []
        for N in Ns:
            v = [r[key] for r in good if r['N'] == N]
            if v:
                xs.append(N); ys.append(np.mean(v))
        if len(xs) < 2:
            return np.nan
        return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])

    sw = slope('prod_w'); su = slope('prod_u')

    print()
    print(f'prod_weighted   : mean = {pw.mean():.4f}  sd = {pw.std():.4f}  '
          f'CV = {cv_w*100:.1f}%   (ZC170 reported 2.046, CV 7%)')
    print(f'prod_unweighted : mean = {pu.mean():.4f}  sd = {pu.std():.4f}  '
          f'CV = {cv_u*100:.1f}%')
    print()
    print(f'log-log slope vs N, weighted   : {sw:+.3f}')
    print(f'log-log slope vs N, unweighted : {su:+.3f}')
    print(f'|difference| = {abs(sw-su):.3f}')
    print(f'{len(good)}/{len(rows)} uncensored')
    print()

    d = abs(sw - su)
    if d > 0.10 and cv_u < cv_w:
        v = ('CONFIRM-B: the two lambda_2 arms trend differently in N and the '
             'unweighted product is tighter.\n    D_KL appearing in BOTH K and '
             'the Laplacian weights carries the drift.\n    tau*K*lambda_2 is a '
             'malformed instrument; 2.046 is instrument-contaminated.')
    elif d <= 0.05 and cv_u >= cv_w:
        v = ('KILL-B: both arms trend alike and the unweighted arm is no '
             'tighter.\n    The double appearance of D_KL is NOT the culprit. '
             'HYP-ZC171-02 dies.\n    Do not patch with an exponent.')
    else:
        v = (f'AMBIGUOUS (slope diff {d:.3f}, CV_u {cv_u*100:.1f}% vs CV_w '
             f'{cv_w*100:.1f}%): report; derive nothing.')
    print(f'>>> {v}')

    # ---- diagnostic: the named mechanism (no verdict rides on this) ----
    print('\nDIAGNOSTIC (mechanism, not verdict): does the k-NN edge weight')
    print('fall with N while the all-pairs mean (which sets K) stays flat?\n')
    print(f"{'N':>5} | {'<Knb> (k-NN)':>13} {'<D_KL> all-pairs':>17} "
          f"{'ratio':>7}")
    print('-' * 48)
    for N in Ns:
        v_knb = np.mean([r['knb'] for r in good if r['N'] == N])
        v_ap = np.mean([r['allpairs'] for r in good if r['N'] == N])
        print(f'{N:>5} | {v_knb:>13.5f} {v_ap:>17.5f} {v_knb/v_ap:>7.4f}')

    json.dump({'rows': rows, 'cv_w': cv_w, 'cv_u': cv_u,
               'slope_w': sw, 'slope_u': su},
              open('/home/claude/zc171_dkl.json', 'w'), indent=1, default=str)
