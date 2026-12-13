#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc170_tau.py -- the object is not K_c. It is tau_sync.

WHAT ZC169 GOT WRONG (found by zc170_budget.py):
K_c falls by 9.5x when the sweep budget rises 6x, at every N. So the quantity
ZC169 called a "critical coupling" is not a property of the system: it is the
coupling needed to sync WITHIN THE WINDOW I HAPPENED TO WATCH. LEM-ZC167-01
already said why -- the sync manifold is absorbing, so the system orders at ANY
coupling, given time. The true K_c is 0. There is no phase transition.

What is real, and what the corpus actually needs, is the TIME:
    tau_sync(K, N) = sweeps to reach the absorbing manifold.
The physical claim ("the field does not order during the activity era") is then
not about a threshold at all. It is: tau_sync(K_eff) > lifetime of the era.

THE FORM, FORCED BY STRUCTURE (not fitted):
Phase alignment on a graph is diffusion. The relaxation time of diffusion on a
graph with normalised-Laplacian spectral gap lambda_2, under coupling K, is
    tau ~ 1 / (K * lambda_2).
This is standard and it is NOT a free fit: no exponent is being tuned. The
prediction is therefore
    tau_sync * K * lambda_2 = const,
a single dimensionless number, the same for every (K, N).

PRE-COMMITTED (PWA-19), before any output:
  CONFIRM-LAW : the product tau*K*lambda_2 is constant across all (K,N)
                to within 25% (coefficient of variation)
                -> a derivable law; the constant is the object to derive.
  KILL        : CV > 50% -> the form is wrong. Do not patch it with an
                exponent; report the failure and look for another form.
  KILL-2      : tau_sync does NOT diverge as K -> 0
                -> the manifold is not absorbing after all and LEM-ZC167-01
                   is in trouble. (I do not expect this. It must still be
                   checkable.)

lambda_2 is MEASURED per run, not assumed.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SYNC = 0.90          # the absorbing-manifold criterion, fixed in advance
SEEDS = [12345, 999]


def run(N, k, gain, seed, budget):
    """Returns tau_sync (sweeps to r>SYNC, or None), mean_KL, lambda_2."""
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N); kls = []
    lam_acc = []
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

        # spectral gap of the *normalised* graph, sampled a few times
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
        if tau is None and abs(np.mean(np.exp(1j * Phi))) > SYNC:
            tau = s + 1
    return tau, float(np.mean(kls[:200])), float(np.mean(lam_acc))


if __name__ == '__main__':
    k = 20
    cases = [(N, g) for N in (100, 200, 400)
                    for g in (8, 12, 16, 24, 32)]
    BUDGET = 1200
    rows = []
    print(f'sync criterion r > {SYNC}; budget {BUDGET}; k = {k}\n')
    print(f"{'N':>4} {'gain':>5} | {'K':>8} {'lam2':>7} {'tau':>6} | "
          f"{'tau*K*lam2':>10}")
    print('-' * 54)
    for N, g in cases:
        taus, Ks, lams = [], [], []
        for sd in SEEDS:
            t, mkl, l2 = run(N, k, g, sd, BUDGET)
            if t is None:
                t = BUDGET          # censored
            taus.append(t); Ks.append(0.05 * g * mkl); lams.append(l2)
        tau = float(np.mean(taus)); K = float(np.mean(Ks))
        l2 = float(np.mean(lams))
        prod = tau * K * l2
        rows.append({'N': N, 'gain': g, 'K': K, 'lam2': l2,
                     'tau': tau, 'prod': prod,
                     'censored': tau >= BUDGET})
        cen = '*' if tau >= BUDGET else ' '
        print(f'{N:>4} {g:>5} | {K:>8.5f} {l2:>7.4f} {tau:>6.0f}{cen}| '
              f'{prod:>10.4f}')
        sys.stdout.flush()

    good = [r for r in rows if not r['censored']]
    pr = np.array([r['prod'] for r in good])
    cv = float(pr.std() / pr.mean()) if len(pr) else np.nan
    print()
    print(f'tau*K*lambda_2 : mean = {pr.mean():.4f}   sd = {pr.std():.4f}')
    print(f'coefficient of variation = {cv*100:.1f}%   '
          f'({len(good)}/{len(rows)} uncensored)')
    if cv < 0.25:
        v = ('CONFIRM-LAW: tau ~ 1/(K*lambda_2). The constant is the object '
             'to derive.')
    elif cv > 0.50:
        v = 'KILL: the form is wrong. Do not patch with an exponent.'
    else:
        v = 'AMBIGUOUS (25-50%): report; do not derive.'
    print(f'>>> {v}')

    # KILL-2 check: does tau diverge as K falls?
    print('\nKILL-2 check (does tau diverge as K -> 0?):')
    for N in (200,):
        for g in (4, 2, 1):
            t, mkl, l2 = run(N, k, g, 12345, 3000)
            K = 0.05 * g * mkl
            print(f'  N={N}, gain={g:>2}: K={K:.5f}  tau='
                  f'{t if t else ">3000"}')
            sys.stdout.flush()

    json.dump({'rows': rows, 'cv': cv, 'mean_prod': float(pr.mean())},
              open('/home/claude/zc170_tau.json', 'w'), indent=1, default=str)
