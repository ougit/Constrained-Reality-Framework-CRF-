#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc168_probe4.py — round 4. Kill conditions pre-committed (PWA-19) before any
output was seen. Two prior hypotheses of mine have already been killed by
these probes (coupling-starvation-as-eps0-decay, and rewiring); this round
tests the survivor and looks for the real critical coupling.

TEST I (Born-rule ablation): firing ON, R-events still counted and mass still
        accumulates, but the P-reset (born_resolve) is a NO-OP.
  CONFIRM: mean_KL grows, coupling strengthens, phi_var -> 0
           => the Born reset is what suppresses the coupling.
  KILL   : mean_KL stays ~0.05 and phi_var ~0.50
           => something else holds KL down; Born rule is a passenger.

TEST J (does a REAL critical coupling exist?): canonical dynamics, firing ON,
        but multiply the phase-coupling gain by g. Sweep g.
  CONFIRM: there is a g* above which the system syncs and below which it does
           not => a real, MEASURABLE critical coupling with a referent
           (unlike sigma_Omega). Report it in eff_KL units.
  KILL   : phi_var falls smoothly with g, no knee => no threshold at all,
           only a rate. Either way the answer is reportable.

TEST K (ZC167 replication): canonical, 3000 sweeps, firing left to die on its
        own. Measure whether phi_var falls BECAUSE mean_KL rises.
  CONFIRM: corr(mean_KL, r) strongly positive over the run; phi_var collapses
           only after mean_KL climbs.
  KILL   : phi_var falls while mean_KL stays flat => the ZC167 endpoint has a
           different cause and the paper's mechanism claim must not be made.
"""
import numpy as np, json

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15


class Probe:
    def __init__(self, N=500, dim=8, k=20, seed=12345,
                 firing=True, born_reset=True, gain=1.0):
        self.N, self.dim, self.k = N, dim, k
        self.rng = np.random.default_rng(seed)
        P = self.rng.random((N, dim)); self.P = P / P.sum(axis=1, keepdims=True)
        self.Phi = self.rng.random(N) * 2 * np.pi
        self.local_time = np.zeros(N); self.node_mass = np.ones(N)
        self.firing = firing
        self.born_reset = born_reset      # TEST I: False = ablate the reset
        self.gain = gain                  # TEST J: coupling multiplier
        self.log = []

    def _kl(self):
        lP = np.log(self.P + EPS)
        H = (self.P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - self.P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        return KL

    def _nbrs(self, KL):
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        return np.argsort(Ki, axis=1)[:, :self.k]

    def _phi_var(self, idx):
        v = []
        for i in range(self.N):
            v.extend(np.cos(self.Phi[idx[i]] - self.Phi[i]))
        return float(np.var(v))

    def sweep(self, s):
        KL = self._kl()
        idx = self._nbrs(KL)
        mkl = float(np.mean([np.mean(KL[i, idx[i]]) for i in range(self.N)]))

        nP = self.Phi.copy()
        for i in range(self.N):
            nb = idx[i]
            nP[i] += self.gain * 0.05 * np.mean(
                KL[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
        self.Phi = nP % (2 * np.pi)

        self.P += EPS0 * self.rng.normal(size=(self.N, self.dim))
        self.P = np.maximum(self.P, EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)
        self.node_mass = 1.0 + self.local_time * KAPPA

        r_ev = 0
        if self.firing:
            for i in range(self.N):
                nb = idx[i]
                klm = np.mean(KL[i, nb])
                tn = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
                if tn > (1 - np.exp(-klm / D0)) * np.sqrt(self.node_mass[i]):
                    if self.born_reset:                 # TEST I ablation point
                        t = np.mean(self.P[nb], axis=0)
                        self.P[i] = np.maximum(
                            self.rng.dirichlet((t + EPS0) / EPS0), EPS)
                    self.local_time[i] += 1
                    r_ev += 1

        rec = {'sweep': s, 'mean_KL': mkl,
               'eff_K': self.gain * 0.05 * mkl,
               'phi_var': self._phi_var(idx),
               'r': float(np.abs(np.mean(np.exp(1j * self.Phi)))),
               'fire_rate': r_ev / self.N}
        self.log.append(rec)
        return rec


def run(name, sweeps=800, show=False, **kw):
    p = Probe(**kw)
    for s in range(sweeps):
        r = p.sweep(s)
        if show and (s % max(1, sweeps // 10) == 0 or s == sweeps - 1):
            print(f"    sw {s:4d} | KL={r['mean_KL']:.4f} | eff_K={r['eff_K']:.4f}"
                  f" | phi_var={r['phi_var']:.4f} | r={r['r']:.4f}"
                  f" | fire={r['fire_rate']:.4f}")
    L = p.log
    f = L[-1]
    half = next((x['sweep'] for x in L if x['phi_var'] < 0.25), None)
    if not show:
        print(f"{name:<40s} KL_fin={f['mean_KL']:.4f} eff_K={f['eff_K']:.4f}"
              f" | phi_var={f['phi_var']:.4f} | r={f['r']:.4f}"
              f" | fire={f['fire_rate']:.4f} | t_half={half if half else '--':>4}")
    return {'name': name, 'log': L, 't_half': half,
            'final': f}


if __name__ == '__main__':
    out = {}

    print('=' * 110)
    print('TEST I -- BORN-RULE ABLATION (firing ON, R-events counted, P-reset '
          'removed)')
    print('=' * 110)
    print('  [I-a] canonical (Born reset ON) -- reference:')
    out['I_canon'] = run('canon', 800, show=True, born_reset=True)
    print('  [I-b] Born reset ABLATED:')
    out['I_abl'] = run('abl', 800, show=True, born_reset=False)

    print()
    print('=' * 110)
    print('TEST J -- IS THERE A REAL CRITICAL COUPLING? (canonical + firing, '
          'sweep the phase-coupling gain g)')
    print('=' * 110)
    out['J'] = []
    for g in [1, 2, 4, 8, 12, 16, 24, 32]:
        out['J'].append(run(f'  gain g = {g:>2}', 600, gain=g))

    print()
    print('=' * 110)
    print('TEST K -- ZC167 REPLICATION (canonical, 3000 sweeps, firing left to '
          'die)')
    print('=' * 110)
    out['K'] = run('K', 3000, show=True)
    L = out['K']['log']
    mk = np.array([x['mean_KL'] for x in L])
    rr = np.array([x['r'] for x in L])
    fr = np.array([x['fire_rate'] for x in L])
    pv = np.array([x['phi_var'] for x in L])
    print(f"\n  corr(mean_KL, r)      = {np.corrcoef(mk, rr)[0,1]:+.4f}")
    print(f"  corr(fire_rate, r)    = {np.corrcoef(fr, rr)[0,1]:+.4f}")
    print(f"  corr(mean_KL, phi_var)= {np.corrcoef(mk, pv)[0,1]:+.4f}")
    print(f"  corr(fire_rate, mean_KL) = {np.corrcoef(fr, mk)[0,1]:+.4f}")

    json.dump({k: (v if isinstance(v, list) else v)
               for k, v in out.items()},
              open('/home/claude/zc168_probe4.json', 'w'), default=str)
    print('\n-> zc168_probe4.json')
