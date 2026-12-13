#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc168_probe2.py — round 2. Pre-committed kill conditions (PWA-19), written
before any output was seen:

TEST C (long run, 2000 sweeps, engine verbatim):
  CONFIRM quasi-static : phi_var falls below 0.45 as fire_rate -> 0
  KILL                 : phi_var stays ~0.50 while fire_rate ~ 0
                         -> not slow; something pins it

TEST D (firing OFF, alignment flow alone — the clean control):
  CONFIRM              : phi_var -> 0 monotonically (flow works, just slow)
  KILL                 : phi_var flat -> the flow is BLOCKED, not slow.
                         This would be a new result, not a correction.

TEST E (mechanism hunt, only meaningful if D kills):
  Two unnamed suspects in the canonical update:
   (E1) the coupling KL[i,nb] is ASYMMETRIC (KL(P_i||P_j) != KL(P_j||P_i))
        and strictly POSITIVE -> node i pulls toward j with a different
        strength than j pulls toward i. A Kuramoto with asymmetric weights
        has no Lyapunov function and need not converge.
   (E2) neighbours are the k-NEAREST IN KL, recomputed every sweep -> the
        graph REWIRES continuously. Even a tiny P-drift reshuffles who
        couples to whom.
  Measure: asymmetry A = mean|KL_ij - KL_ji| / mean(KL_ij);
           rewiring rate  = fraction of neighbour edges changed per sweep.
  Then ablate: (E1-abl) symmetrise the coupling; (E2-abl) freeze the graph.
  If either ablation makes phi_var fall, that is the mechanism.
"""
import numpy as np, json

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15


class Probe:
    def __init__(self, N=500, dim=8, k=20, seed=12345,
                 firing=True, symmetrise=False, freeze_graph=False):
        self.N, self.dim, self.k = N, dim, k
        self.rng = np.random.default_rng(seed)
        P = self.rng.random((N, dim)); self.P = P / P.sum(axis=1, keepdims=True)
        self.Phi = self.rng.random(N) * 2 * np.pi
        self.local_time = np.zeros(N); self.node_mass = np.ones(N)
        self.firing = firing
        self.symmetrise = symmetrise
        self.freeze_graph = freeze_graph
        self.frozen_idx = None
        self.prev_idx = None
        self.log = []

    def _kl_matrix(self):
        log_P = np.log(self.P + EPS)
        H = (self.P * log_P).sum(axis=1)
        KL = np.maximum(H[:, None] - self.P @ log_P.T, 0)
        np.fill_diagonal(KL, 0)
        return KL

    def _nbrs(self, KL):
        if self.freeze_graph and self.frozen_idx is not None:
            return self.frozen_idx
        KLi = KL.copy(); np.fill_diagonal(KLi, np.inf)
        idx = np.argsort(KLi, axis=1)[:, :self.k]
        if self.freeze_graph and self.frozen_idx is None:
            self.frozen_idx = idx
        return idx

    def _update_phi(self, KL, idx):
        W = 0.5 * (KL + KL.T) if self.symmetrise else KL   # E1 ablation
        new_Phi = self.Phi.copy()
        for i in range(self.N):
            nb = idx[i]
            new_Phi[i] += 0.05 * np.mean(
                W[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
        self.Phi = new_Phi % (2 * np.pi)

    def _born(self, nb):
        t = np.mean(self.P[nb], axis=0)
        return np.maximum(self.rng.dirichlet((t + EPS0) / EPS0), EPS)

    def _phi_var(self, idx):
        v = []
        for i in range(self.N):
            v.extend(np.cos(self.Phi[idx[i]] - self.Phi[i]))
        return float(np.var(v))

    def sweep(self, s):
        KL = self._kl_matrix()
        idx = self._nbrs(KL)

        # --- diagnostics BEFORE the update ---
        off = KL[~np.eye(self.N, dtype=bool)]
        asym = float(np.mean(np.abs(KL - KL.T)) / (np.mean(KL) + EPS))
        if self.prev_idx is not None:
            same = np.mean([len(set(idx[i]) & set(self.prev_idx[i])) / self.k
                            for i in range(self.N)])
            rewire = 1.0 - float(same)
        else:
            rewire = float('nan')
        self.prev_idx = idx.copy()

        self._update_phi(KL, idx)

        self.P += EPS0 * self.rng.normal(size=(self.N, self.dim))
        self.P = np.maximum(self.P, EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)
        self.node_mass = 1.0 + self.local_time * KAPPA

        r_ev = 0
        if self.firing:
            for i in range(self.N):
                nb = idx[i]
                klm = np.mean(KL[i, nb])
                tension = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
                if tension > (1 - np.exp(-klm / D0)) * np.sqrt(self.node_mass[i]):
                    self.P[i] = self._born(nb)
                    self.local_time[i] += 1
                    r_ev += 1

        rec = {'sweep': s,
               'mean_KL': float(np.mean([np.mean(KL[i, idx[i]])
                                         for i in range(self.N)])),
               'phi_var': self._phi_var(idx),
               'r': float(np.abs(np.mean(np.exp(1j * self.Phi)))),
               'fire_rate': r_ev / self.N,
               'asym': asym,
               'rewire': rewire}
        self.log.append(rec)
        return rec


def run(name, sweeps, **kw):
    print(f'\n{"="*74}\n{name}\n{"="*74}')
    p = Probe(**kw)
    step = max(1, sweeps // 12)
    for s in range(sweeps):
        r = p.sweep(s)
        if s % step == 0 or s == sweeps - 1:
            print(f"  sw {s:4d} | KL={r['mean_KL']:.5f} | phi_var={r['phi_var']:.4f}"
                  f" | r={r['r']:.4f} | fire={r['fire_rate']:.4f}"
                  f" | asym={r['asym']:.3f} | rewire={r['rewire']:.3f}")
    return p.log


if __name__ == '__main__':
    out = {}
    out['C_long'] = run('TEST C -- ENGINE VERBATIM, 2000 sweeps '
                        '(does phi_var fall as firing dies?)', 2000)
    out['D_nofire'] = run('TEST D -- FIRING OFF, alignment flow alone '
                          '(CONTROL: does the flow work at all?)',
                          600, firing=False)
    out['E1_sym'] = run('TEST E1 -- firing off + SYMMETRISED coupling '
                        '(ablate KL asymmetry)',
                        600, firing=False, symmetrise=True)
    out['E2_frozen'] = run('TEST E2 -- firing off + FROZEN graph '
                           '(ablate continuous rewiring)',
                           600, firing=False, freeze_graph=True)
    out['E3_both'] = run('TEST E3 -- firing off + symmetrised + frozen '
                         '(both ablations)',
                         600, firing=False, symmetrise=True, freeze_graph=True)
    json.dump(out, open('/home/claude/zc168_probe2.json', 'w'), indent=1)
    print('\n-> zc168_probe2.json')
