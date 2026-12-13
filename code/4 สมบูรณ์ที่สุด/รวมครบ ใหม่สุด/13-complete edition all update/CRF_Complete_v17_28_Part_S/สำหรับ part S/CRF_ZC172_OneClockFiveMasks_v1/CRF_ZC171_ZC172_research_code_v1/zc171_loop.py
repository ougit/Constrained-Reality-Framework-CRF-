#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc171_loop.py -- HYP-ZC171-01 (the loop) tested against TWO rivals it must beat.

Two of my mechanisms are already dead this session (lambda_2 weights: KILL;
K definition: KILL). Both died from over-focusing on the one door I was
pointed at. So the loop does not get tested alone. It gets tested against:

  RIVAL A (candidate 5) -- FIXED-k SPARSITY.
    k=20 is held fixed while N grows, so k/N = 0.20 -> 0.10 -> 0.05. The graph
    departs from mean-field exactly as N grows. The 1.26 excess and the N-drift
    may be nothing but that. Needs no loop, no instrument defect. Tested by a
    null arm holding k/N FIXED at 0.20.

  RIVAL B (candidate 2) -- lambda_2 MEASURED AFTER THE EVENT.
    ZC170 samples lambda_2 at sweeps 50/150/250 and averages. But tau ranges
    69..408 on its own grid: at N=100/gain=32 (tau=69) TWO of the three sample
    points lie AFTER sync. lambda_2 is being averaged over a window that partly
    postdates the thing it predicts, and tau correlates with N. That alone can
    manufacture a slope. Fixed here: lambda_2 sampled at 0.25/0.50/0.75 of each
    run's OWN tau, via a pilot pass. Never after sync.

THE TREATMENT (ZC170's hypbox, verbatim):
    w[i] += sum_j cos(Phi_j - Phi_i) * D_KL_ij      (gated: only if > 0)
    mass  = 1 + kappa * w                            (coherence memory)
CONTROL (canonical V21.3):
    mass  = 1 + kappa * local_time                   (event counter)
Everything else identical: same seeds, same trajectories, same dynamics.

PRE-COMMITTED (PWA-19), before any output:

  (iii) phi_var -- THE ONE WITH STAKES (DER-ZC169-01: 1/2 - sqrt(d_s)/n^2)
    SANITY   : control must reproduce ~0.473. If it does NOT, the probe is
               malformed and every verdict below is VOID.
    ALARM    : treatment |phi_var - 0.473| > 0.02
               -> DER-ZC169-01 depends on the loop being CUT. The corpus has a
                  much larger question than a coupling. ZC171 reports THAT and
                  nothing else.

  (ii) the constant 2.046
    MATERIAL : moves > 15%  -> the loop is material to it.
    DEAD     : moves <  5%  -> loop-independent; HYP-ZC171-01 dies as an
                               explanation of the constant.

  (i) back-reaction
    CONFIRM  : treatment |corr(r, lam2)| > 0.5   (control ~0.07 per ZC170)

  RIVAL A (sparsity null, canonical mass, k/N = 0.20 fixed)
    CONFIRM-SPARSITY : |slope vs N| < 0.04
        -> the drift was fixed-k sparsity ALL ALONG. The loop is irrelevant to
           it and GAP-ZC170-01's premise is an artefact of the sweep design.
    KILL-SPARSITY    : |slope vs N| > 0.07

  RIVAL B (lambda_2 timing)
    If the tau-scaled lambda_2 alone shifts the baseline slope off -0.094,
    that is a PWA-24 catch on ZC170's OWN probe and OBS-ZC170-01 must be
    re-based -- independently of anything the loop does.

PWA-24 self-check before reading output:
  - control and treatment share seeds and initial conditions exactly.
  - the ONLY line that differs between them is the mass law.
  - lambda_2 timing is identical across control/treatment (so it cannot
    manufacture a treatment effect); it differs only from ZC170's baseline,
    which is the point of RIVAL B.
  - the gate 'if interference > 0' is Wave-Phase V18's, not invented here.
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
SYNC = 0.90
SEEDS = [12345, 999]
PHIVAR_TARGET = 0.473


def lam2_from(W):
    deg = W.sum(axis=1)
    with np.errstate(divide='ignore'):
        dm = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
    L = np.eye(W.shape[0]) - (dm[:, None] * W * dm[None, :])
    return float(np.sort(np.linalg.eigvalsh(L))[1])


def run(N, k, gain, seed, budget, mass_law='count', lam_at=None):
    """mass_law: 'count' (canonical) | 'coherence' (restored loop).
       lam_at: iterable of sweeps at which to sample lambda_2.
       Returns dict."""
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N)          # event counter
    w = np.zeros(N)           # coherence accumulator (V18 interference)
    kls = []
    lam_s, r_s = [], []       # lambda_2 samples and r at those sweeps
    phivar_acc = []
    tau = None
    rows = np.arange(N)[:, None]
    lam_at = set(lam_at or ())

    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]

        dPhi = Phi[idx] - Phi[:, None]          # (N,k)

        if s in lam_at:
            W = np.zeros((N, N)); W[rows, idx] = Knb
            W = 0.5 * (W + W.T)
            lam_s.append(lam2_from(W))
            r_s.append(float(abs(np.mean(np.exp(1j * Phi)))))

        # phi_var, exactly as V21.3 defines it: var of cos(dPhi) over neighbours
        phivar_acc.append(float(np.mean(np.var(np.cos(dPhi), axis=1))))

        # ---- coherence accumulator (the restored loop) ----
        if mass_law == 'coherence':
            interference = np.sum(np.cos(dPhi) * Knb, axis=1)
            w += np.maximum(interference, 0.0)      # V18's gate
            mass = 1.0 + KAPPA * w
        else:
            mass = 1.0 + KAPPA * lt

        # ---- engine, verbatim ----
        Phi = (Phi + gain * 0.05 * np.mean(
            Knb * np.sin(dPhi), axis=1)) % (2 * np.pi)
        P += EPS0 * rng.normal(size=(N, dim))
        P = np.maximum(P, EPS); P /= P.sum(axis=1, keepdims=True)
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

    corr = np.nan
    if len(lam_s) >= 3 and np.std(lam_s) > 0 and np.std(r_s) > 0:
        corr = float(np.corrcoef(r_s, lam_s)[0, 1])

    # phi_var is a property of the DISORDERED era (ZC169 L610: uniform phase
    # => Var[cos theta] = 1/2; the measured 0.473 is that 1/2 minus a deficit).
    # Measuring it after sync gives 0 by construction -- cos(dPhi)->1, var->0.
    # Window fixed STRUCTURALLY, in advance: the first quarter of the approach,
    # [0, 0.25*tau). Same window in every arm. (PM-ZC171-03)
    t_end = int(0.25 * (tau or budget))
    t_end = max(t_end, 5)
    return {'tau': tau, 'K_basis': float(np.mean(kls[:200])),
            'lam2': float(np.mean(lam_s)) if lam_s else np.nan,
            'corr': corr,
            'phivar': float(np.mean(phivar_acc[:t_end]))}


def pilot_tau(N, k, gain, seed, budget, mass_law):
    """cheap pass to find tau, so lambda_2 can be sampled at 0.25/0.5/0.75 tau"""
    r = run(N, k, gain, seed, budget, mass_law=mass_law, lam_at=())
    return r['tau'] or budget


def cell(N, k, gain, budget, mass_law):
    """one (N,k,gain,law) cell, averaged over seeds, with tau-scaled lam2."""
    acc = {'tau': [], 'K': [], 'lam2': [], 'corr': [], 'phivar': []}
    for sd in SEEDS:
        t0 = pilot_tau(N, k, gain, sd, budget, mass_law)
        pts = [max(5, int(f * t0)) for f in (0.25, 0.50, 0.75)]
        r = run(N, k, gain, sd, budget, mass_law=mass_law, lam_at=pts)
        tau = r['tau'] or budget
        acc['tau'].append(tau)
        acc['K'].append(0.05 * gain * r['K_basis'])
        acc['lam2'].append(r['lam2'])
        acc['corr'].append(r['corr'])
        acc['phivar'].append(r['phivar'])
    tau = float(np.mean(acc['tau'])); K = float(np.mean(acc['K']))
    l2 = float(np.nanmean(acc['lam2']))
    return {'N': N, 'k': k, 'gain': gain, 'law': mass_law,
            'tau': tau, 'K': K, 'lam2': l2, 'prod': tau * K * l2,
            'corr': float(np.nanmean(acc['corr'])),
            'phivar': float(np.mean(acc['phivar'])),
            'censored': tau >= budget}


def slope_of(rows, key='prod'):
    Ns = sorted({r['N'] for r in rows})
    xs, ys = [], []
    for N in Ns:
        v = [r[key] for r in rows if r['N'] == N and not r['censored']]
        if v:
            xs.append(N); ys.append(np.mean(v))
    if len(xs) < 2:
        return np.nan
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


def summarize(rows, label):
    good = [r for r in rows if not r['censored']]
    p = np.array([r['prod'] for r in good])
    pv = np.array([r['phivar'] for r in good])
    co = np.array([r['corr'] for r in good])
    return {'label': label, 'mean': float(p.mean()),
            'cv': float(p.std() / p.mean()),
            'slope': slope_of(rows), 'phivar': float(pv.mean()),
            'corr': float(np.nanmean(co)),
            'n': len(good), 'total': len(rows)}


if __name__ == '__main__':
    BUDGET = 1200
    Ns = (100, 200, 400)
    gains = (8, 12, 16, 24, 32)

    hdr = (f"{'N':>4} {'k':>3} {'gain':>5} | {'tau':>5} {'K':>7} {'lam2':>6} "
           f"{'prod':>7} | {'phivar':>7} {'corr':>6}")

    # ---------- ARM 1: CONTROL (canonical mass, fixed k=20, tau-scaled lam2)
    print('=' * 78)
    print('ARM 1 -- CONTROL: canonical mass (1 + kappa*local_time), k=20 fixed')
    print('         lambda_2 at 0.25/0.50/0.75 tau  [RIVAL B fix applied]')
    print('=' * 78)
    print(hdr); print('-' * 66)
    ctrl = []
    for N in Ns:
        for g in gains:
            r = cell(N, 20, g, BUDGET, 'count'); ctrl.append(r)
            print(f"{r['N']:>4} {20:>3} {g:>5} | {r['tau']:>5.0f} "
                  f"{r['K']:>7.5f} {r['lam2']:>6.4f} {r['prod']:>7.4f} | "
                  f"{r['phivar']:>7.4f} {r['corr']:>6.3f}")
            sys.stdout.flush()
    S_ctrl = summarize(ctrl, 'control')

    # ---------- ARM 2: TREATMENT (coherence mass -- the restored loop)
    print()
    print('=' * 78)
    print('ARM 2 -- TREATMENT: coherence mass (1 + kappa*sum cos(dPhi)*D_KL)')
    print('         THE RESTORED LOOP. Same seeds, same k, same lam2 timing.')
    print('=' * 78)
    print(hdr); print('-' * 66)
    treat = []
    for N in Ns:
        for g in gains:
            r = cell(N, 20, g, BUDGET, 'coherence'); treat.append(r)
            m = '*' if r['censored'] else ' '
            print(f"{r['N']:>4} {20:>3} {g:>5} | {r['tau']:>5.0f}{m}"
                  f"{r['K']:>7.5f} {r['lam2']:>6.4f} {r['prod']:>7.4f} | "
                  f"{r['phivar']:>7.4f} {r['corr']:>6.3f}")
            sys.stdout.flush()
    S_treat = summarize(treat, 'treatment')

    # ---------- ARM 3: RIVAL A -- fixed k/N = 0.20, canonical mass
    print()
    print('=' * 78)
    print('ARM 3 -- RIVAL A (null): canonical mass, k/N HELD FIXED at 0.20')
    print('         k = 20/40/80 for N = 100/200/400. No loop. No new physics.')
    print('=' * 78)
    print(hdr); print('-' * 66)
    spars = []
    for N in Ns:
        k = int(0.20 * N)
        for g in gains:
            r = cell(N, k, g, BUDGET, 'count'); spars.append(r)
            print(f"{r['N']:>4} {k:>3} {g:>5} | {r['tau']:>5.0f} "
                  f"{r['K']:>7.5f} {r['lam2']:>6.4f} {r['prod']:>7.4f} | "
                  f"{r['phivar']:>7.4f} {r['corr']:>6.3f}")
            sys.stdout.flush()
    S_spars = summarize(spars, 'sparsity-null')

    # ================= VERDICTS =================
    print()
    print('=' * 78)
    print('SUMMARY')
    print('=' * 78)
    print(f"{'arm':>16} | {'prod':>7} {'CV':>6} {'slope':>7} | "
          f"{'phivar':>7} {'corr':>6}")
    print('-' * 60)
    for S in (S_ctrl, S_treat, S_spars):
        print(f"{S['label']:>16} | {S['mean']:>7.4f} {S['cv']*100:>5.1f}% "
              f"{S['slope']:>+7.3f} | {S['phivar']:>7.4f} {S['corr']:>6.3f}")
    print(f"\nZC170 baseline: prod 2.046, CV 7.0%, slope -0.094, corr 0.07")
    print(f"DER-ZC169-01  : phi_var = 0.473\n")

    V = []

    # SANITY
    pv_c = S_ctrl['phivar']
    sane = abs(pv_c - PHIVAR_TARGET) <= 0.02
    print(f"SANITY  control phi_var = {pv_c:.4f} vs 0.473 "
          f"-> {'OK' if sane else 'FAIL -- ALL VERDICTS VOID'}")
    if not sane:
        print("\n>>> PROBE MALFORMED (PWA-24). The control does not reproduce")
        print("    DER-ZC169-01. Nothing below may be read. Stop.")

    # (iii) phi_var under the loop
    pv_t = S_treat['phivar']
    d_pv = abs(pv_t - PHIVAR_TARGET)
    print(f"\n(iii) phi_var under the LOOP = {pv_t:.4f}  "
          f"|delta from 0.473| = {d_pv:.4f}")
    if d_pv > 0.02:
        V.append("ALARM (iii): DER-ZC169-01 does NOT survive the loop. "
                 "phi_var = %.4f. The strongest derived identity in this arc "
                 "depends on the loop being CUT. This is now the ONLY thing "
                 "ZC171 reports." % pv_t)
    else:
        V.append("(iii) SURVIVES: phi_var holds at %.4f under the restored "
                 "loop. DER-ZC169-01 is loop-independent." % pv_t)

    # (ii) the constant
    mv = abs(S_treat['mean'] - S_ctrl['mean']) / S_ctrl['mean']
    print(f"\n(ii) constant: control {S_ctrl['mean']:.4f} -> treatment "
          f"{S_treat['mean']:.4f}   move = {mv*100:.1f}%")
    if mv > 0.15:
        V.append("(ii) MATERIAL: the loop moves the constant by %.1f%%. "
                 "HYP-ZC171-01 is material to it." % (mv * 100))
    elif mv < 0.05:
        V.append("(ii) DEAD: the loop moves the constant by only %.1f%%. "
                 "The constant is loop-independent; HYP-ZC171-01 dies as an "
                 "explanation of it." % (mv * 100))
    else:
        V.append("(ii) AMBIGUOUS (%.1f%%): report; derive nothing." % (mv*100))

    # (i) back-reaction
    co_t = S_treat['corr']
    print(f"\n(i) back-reaction: control corr = {S_ctrl['corr']:.3f}, "
          f"treatment corr = {co_t:.3f}")
    if abs(co_t) > 0.5:
        V.append("(i) CONFIRM: back-reaction appears under the loop "
                 "(|corr| = %.3f)." % abs(co_t))
    else:
        V.append("(i) NO BACK-REACTION: |corr| = %.3f even with the loop "
                 "restored." % abs(co_t))

    # RIVAL A
    sl_s = abs(S_spars['slope'])
    print(f"\nRIVAL A (sparsity null): |slope| = {sl_s:.3f} "
          f"(control {abs(S_ctrl['slope']):.3f})")
    if sl_s < 0.04:
        V.append("CONFIRM-SPARSITY: holding k/N fixed FLATTENS the drift "
                 "(|slope| = %.3f). The N-drift was fixed-k sparsity all "
                 "along. The loop is irrelevant to it, and GAP-ZC170-01's "
                 "premise is an artefact of the sweep design." % sl_s)
    elif sl_s > 0.07:
        V.append("KILL-SPARSITY: |slope| = %.3f. Sparsity is not it." % sl_s)
    else:
        V.append("SPARSITY AMBIGUOUS (%.3f): report; derive nothing." % sl_s)

    # RIVAL B
    print(f"\nRIVAL B (lambda_2 timing): ZC170 slope -0.094 with fixed "
          f"sweeps 50/150/250;")
    print(f"                           control slope {S_ctrl['slope']:+.3f} "
          f"with tau-scaled sampling.")
    if abs(S_ctrl['slope'] - (-0.094)) > 0.03:
        V.append("PWA-24 CATCH on ZC170's own probe: tau-scaled lambda_2 "
                 "sampling alone shifts the slope from -0.094 to %+.3f. "
                 "OBS-ZC170-01 must be re-based." % S_ctrl['slope'])
    else:
        V.append("RIVAL B clear: lambda_2 timing is not carrying the slope "
                 "(%+.3f vs -0.094)." % S_ctrl['slope'])

    print('\n' + '=' * 78)
    for v in V:
        print(f'>>> {v}\n')

    json.dump({'control': ctrl, 'treatment': treat, 'sparsity': spars,
               'summary': [S_ctrl, S_treat, S_spars], 'verdicts': V},
              open('/home/claude/zc171_loop.json', 'w'), indent=1, default=str)
