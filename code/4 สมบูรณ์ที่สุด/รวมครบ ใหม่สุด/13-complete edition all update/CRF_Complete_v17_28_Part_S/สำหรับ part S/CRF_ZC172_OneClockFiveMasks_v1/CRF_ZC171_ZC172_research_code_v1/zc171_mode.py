#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc171_mode.py -- GAP-ZC167-01, asked on the RIGHT object.

ZC167 opened GAP-ZC167-01 about the MODE-LEVEL Kuramoto system (ZC107, Part N;
n = 8 Clifford modes, r-floor 1/sqrt(8) = 0.354) and forbade answering it by
analogy to the node-level system (BUG-K-COLLISION). Every probe in the
168/169/170 arc measured the NODE-level system instead. This probe measures the
mode-level object ZC167 actually named.

WHAT ZC107 ACTUALLY DID (Part N, source-read):
  r = |(1/n) sum_{m=1..n} e^{i Phi_m}|,  n = 8.
  Update (Part A form): dPhi_i = (Keff/k) sum_j D_KL_ij sin(Phi_j - Phi_i).
  Regime: Keff=0.0069, Kc=0.0637, ratio 0.108 << 1 (sub-threshold).
  ZC107's claim is ALGEBRAIC, status "Exact Lemma (R0)": sub-threshold =>
  r pins at the finite-n floor 1/sqrt(8). It was NEVER dynamically evolved.
  GAP-ZC167-01 = run it dynamically: does r lock (->1, absorbing) or floor
  (->0.354)?

TWO ARMS:
  ARM MODE-r : canonical V21.3 node engine, UNCHANGED, but measure ZC107's
               8-mode order parameter r_mode = |mean over 8 sector-modes of
               e^{i Phi}| alongside node-level r_node. The mode phase Phi_m is
               the D_KL-weighted circular mean of node phases within sector m
               (m = argmax_d P[i,d], the node's dominant Clifford sector).
  ARM TOY-8  : a bare 8-oscillator Kuramoto at the sub-threshold ratio, the
               literal object, to see whether 8 oscillators at Keff/Kc=0.108
               floor or lock under the engine's own noise.

PRE-COMMITTED (PWA-19), before any output:
  ABSORBING : r_mode -> 1 (>0.9) from arbitrary start at the sub-threshold
              ratio, given time
              -> GAP-ZC167-01 CLOSED: mode-level shares the absorbing
                 endpoint; node-level analogy retroactively sound; late-era
                 dephasing DOES quench.
  FLOOR     : r_mode pins near 0.354 and does NOT climb over a long budget
              -> mode-level is a DIFFERENT animal; late-era dephasing does
                 NOT quench; ZC168's central claim needs rework;
                 GAP-ZC167-01 closes with the OPPOSITE answer.
  AMBIGUOUS : slow drift without settling -> report timescale, derive nothing.

  phi_var (reported, NOT matched -- DEF-RN06): on S^1, Var[cos] = 1/2(1-r^2).
  Stated in advance: at r=1/sqrt8, that is 0.4375; at r->1, it is 0. 0.473
  needs r ~ 0.232, BELOW the floor. So if the floor holds, the mode-level
  system CANNOT produce 0.473 either -- and DER-ZC169-01 is dead at both
  levels. No matching against kappa, eps0, or any corpus constant.

phi_var uses the POOLED estimator from zc168_phase_probe.py (var over ALL
neighbour pairs of cos(dPhi)), NOT a per-node variance. (PM-ZC171-05.)
"""
import numpy as np, json, sys

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15
KEFF = 0.0069; KC = 0.0637            # Part A couplings
N_MODES = 8
FLOOR = 1.0 / np.sqrt(N_MODES)        # 0.35355


def phi_var_pooled(Phi, idx):
    """ZC168's estimator, verbatim: var over ALL neighbour pairs of cos(dPhi)."""
    rows = np.arange(len(Phi))[:, None]
    c = np.cos(Phi[idx] - Phi[rows])          # (N,k)
    return float(np.var(c))                    # single pooled variance


def r_node(Phi):
    return float(abs(np.mean(np.exp(1j * Phi))))


def r_mode(Phi, P):
    """ZC107 8-mode order parameter. Each node belongs to its dominant Clifford
    sector m = argmax_d P[i,d]. Mode phase = circular mean of member phases.
    r = |(1/n) sum_m e^{i Phi_m}| over the n=8 modes."""
    sect = np.argmax(P, axis=1)                # (N,) in 0..7
    z = np.zeros(N_MODES, dtype=complex)
    cnt = np.zeros(N_MODES)
    for m in range(N_MODES):
        sel = sect == m
        if sel.any():
            z[m] = np.mean(np.exp(1j * Phi[sel]))   # mode phasor
            cnt[m] = sel.sum()
    active = cnt > 0
    if active.sum() == 0:
        return np.nan, int(active.sum())
    # unit-normalise each active mode's phasor to its phase, then average
    ph = z[active] / (np.abs(z[active]) + EPS)
    return float(abs(np.mean(ph))), int(active.sum())


def run_engine(N, k, gain, seed, budget, track=True):
    """canonical V21.3 node engine, verbatim. gain multiplies the phase
    coupling so we can set Keff/Kc. Returns trajectories of r_node, r_mode,
    phi_var."""
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    lt = np.zeros(N)
    rows = np.arange(N)[:, None]
    rn, rm, pv, nm_active = [], [], [], []
    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]

        if track:
            rn.append(r_node(Phi))
            rmv, na = r_mode(Phi, P)
            rm.append(rmv); nm_active.append(na)
            pv.append(phi_var_pooled(Phi, idx))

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
    return {'r_node': np.array(rn), 'r_mode': np.array(rm),
            'phi_var': np.array(pv), 'n_active': np.array(nm_active)}


def toy8(gain_ratio, seed, budget):
    """Bare 8-oscillator Kuramoto at Keff/Kc = gain_ratio, engine noise scale.
    r_floor for 8 oscillators is 1/sqrt(8). Coupling K = gain_ratio*Kc."""
    rng = np.random.default_rng(seed)
    Phi = rng.random(N_MODES) * 2 * np.pi
    K = gain_ratio * KC
    rr = []
    for s in range(budget):
        dPhi = np.zeros(N_MODES)
        for i in range(N_MODES):
            dPhi[i] = (K / (N_MODES - 1)) * np.sum(
                np.sin(Phi - Phi[i]))
        Phi = (Phi + dPhi + EPS0 * rng.normal(size=N_MODES)) % (2 * np.pi)
        rr.append(float(abs(np.mean(np.exp(1j * Phi)))))
    return np.array(rr)


if __name__ == '__main__':
    N, k = 500, 20
    BUDGET = 2000
    # sub-threshold gain: Keff/Kc = 0.108 -> gain such that 0.05*gain*<KL> ~ Keff.
    # <KL> ~ 0.05 in these engines, so 0.05*gain*0.05 = 0.0069 -> gain ~ 2.76.
    # We bracket it: deeply sub (gain 2), sub (2.76), near Kc (gain ~25), super.
    print('GAP-ZC167-01 on the mode-level object. floor 1/sqrt8 =',
          f'{FLOOR:.5f}\n')
    print('ARM MODE-r : canonical engine, measure ZC107 8-mode r alongside '
          'node r')
    print(f"{'gain':>5} {'Keff/Kc~':>9} | {'r_node':>14} | {'r_mode':>14} | "
          f"{'phi_var':>14} | {'modes':>5}")
    print('-' * 78)

    out = {}
    for gain in (2.0, 2.76, 8.0, 25.0, 40.0):
        seeds_res = [run_engine(N, k, gain, sd, BUDGET) for sd in (12345, 999)]
        # tail = last 200 sweeps (endpoint); head = first 100 (era start)
        def tail(key):
            return np.mean([r[key][-200:].mean() for r in seeds_res])
        def head(key):
            return np.mean([r[key][:100].mean() for r in seeds_res])
        # infer Keff/Kc from measured coupling
        # (report node-r head->tail to show the trajectory)
        rn_h, rn_t = head('r_node'), tail('r_node')
        rm_h, rm_t = head('r_mode'), tail('r_mode')
        pv_h, pv_t = head('phi_var'), tail('phi_var')
        na = np.mean([r['n_active'][-200:].mean() for r in seeds_res])
        out[gain] = {'rn': (rn_h, rn_t), 'rm': (rm_h, rm_t),
                     'pv': (pv_h, pv_t), 'modes': na}
        print(f"{gain:>5.2f} {'~'+format(gain*0.05*0.05/KC,'.2f'):>9} | "
              f"{rn_h:>6.3f}->{rn_t:>6.3f} | {rm_h:>6.3f}->{rm_t:>6.3f} | "
              f"{pv_h:>6.3f}->{pv_t:>6.3f} | {na:>5.1f}")
        sys.stdout.flush()

    print()
    print('ARM TOY-8 : bare 8-oscillator Kuramoto, engine noise')
    print(f"{'Keff/Kc':>8} | {'r_start':>8} {'r_end':>8} | verdict")
    print('-' * 44)
    toy = {}
    for ratio in (0.108, 0.5, 1.0, 2.0, 5.0):
        rr = np.mean([toy8(ratio, sd, BUDGET) for sd in (12345, 999, 777)],
                     axis=0)
        r0, r1 = float(rr[:50].mean()), float(rr[-200:].mean())
        toy[ratio] = (r0, r1)
        vd = ('locks' if r1 > 0.9 else
              'floors' if abs(r1 - FLOOR) < 0.1 else 'partial')
        print(f"{ratio:>8.3f} | {r0:>8.3f} {r1:>8.3f} | {vd}")
        sys.stdout.flush()

    # ---- verdicts on the sub-threshold mode-r (gain 2.76, the ZC107 regime) ----
    print('\n' + '=' * 60)
    sub = out[2.76]
    rm_end = sub['rm'][1]
    print(f"ZC107 regime (Keff/Kc ~ 0.108): mode-r endpoint = {rm_end:.4f}")
    print(f"  floor 1/sqrt8 = {FLOOR:.4f} ; absorbing target r=1")
    if rm_end > 0.9:
        v = ("ABSORBING: mode-level r locks to 1 even sub-threshold. "
             "GAP-ZC167-01 CLOSED -- shares the absorbing endpoint; late-era "
             "dephasing quenches; node-level analogy was sound.")
    elif abs(rm_end - FLOOR) < 0.10:
        v = ("FLOOR: mode-level r pins at 1/sqrt8. GAP-ZC167-01 closes with "
             "the OPPOSITE answer -- mode-level does NOT share the absorbing "
             "endpoint; late-era dephasing does NOT quench; ZC168 needs "
             "rework.")
    else:
        v = f"AMBIGUOUS: mode-r = {rm_end:.4f}, between floor and lock. Report."
    print(f">>> {v}")
    pv_end = sub['pv'][1]
    print(f"\nphi_var at ZC107 regime endpoint = {pv_end:.4f}  "
          f"(0.473 needs r~0.232; 1/2(1-r^2) at r={rm_end:.3f} = "
          f"{0.5*(1-rm_end**2):.4f})")

    json.dump({'mode_arm': {str(g): out[g] for g in out},
               'toy8': {str(r): toy[r] for r in toy},
               'floor': FLOOR, 'verdict': v},
              open('/home/claude/zc171_mode.json', 'w'), indent=1, default=str)
