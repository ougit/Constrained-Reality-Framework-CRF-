#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc168_probe3.py — round 3, confirmatory. Kill conditions pre-committed
(PWA-19) BEFORE any output was seen:

TEST F (dose-response): scale the P-noise (multiples of eps0), which is what
        drives k-nearest reshuffling. Firing OFF throughout.
  CONFIRM: rewire rate monotone in noise AND final phi_var / sync speed
           monotone in rewire rate -> a quantitative law, not a switch.
  KILL   : phi_var ~0.5 at EVERY nonzero noise, syncing only at exactly 0
           -> knife-edge, not rewiring-rate; mechanism is something else.

TEST G (discriminator — can embarrass the hypothesis): FREEZE the graph but
        KEEP the noise on.
  CONFIRM: syncs anyway -> noise is harmless per se; the damage is done
           through rewiring alone.
  KILL   : does NOT sync -> P-noise disorders phases by some other route and
           the rewiring story is wrong.

TEST H (confound isolation): in E2 (frozen, no firing) mean_KL blew up from
        0.10 to ~1.0. Did E2 sync because the graph froze, or merely because
        the coupling got 10x stronger? Freeze the graph but RENORMALISE the
        coupling to hold mean_KL at its canonical value.
  CONFIRM: still syncs at canonical coupling strength -> freezing is the
           cause, coupling growth is a side effect.
  KILL   : does not sync when coupling is held down -> it was the coupling
           strength all along, and 'rewiring' was a passenger.
"""
import numpy as np, json

EPS = 1e-8
LN2 = np.log(2); I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2); D0 = 0.9403; KAPPA = 0.15


class Probe:
    def __init__(self, N=500, dim=8, k=20, seed=12345, firing=False,
                 noise_scale=1.0, freeze_graph=False, renorm_KL=False):
        self.N, self.dim, self.k = N, dim, k
        self.rng = np.random.default_rng(seed)
        P = self.rng.random((N, dim)); self.P = P / P.sum(axis=1, keepdims=True)
        self.Phi = self.rng.random(N) * 2 * np.pi
        self.local_time = np.zeros(N); self.node_mass = np.ones(N)
        self.firing = firing
        self.noise = EPS0 * noise_scale
        self.freeze_graph = freeze_graph
        self.renorm_KL = renorm_KL
        self.KL0 = None            # canonical mean_KL, captured at sweep 0
        self.frozen_idx = None
        self.prev_idx = None
        self.log = []

    def _kl_matrix(self):
        lP = np.log(self.P + EPS)
        H = (self.P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - self.P @ lP.T, 0)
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

    def _phi_var(self, idx):
        v = []
        for i in range(self.N):
            v.extend(np.cos(self.Phi[idx[i]] - self.Phi[i]))
        return float(np.var(v))

    def sweep(self, s):
        KL = self._kl_matrix()
        idx = self._nbrs(KL)
        mkl = float(np.mean([np.mean(KL[i, idx[i]]) for i in range(self.N)]))
        if self.KL0 is None:
            self.KL0 = mkl

        # TEST H: hold the coupling at its canonical strength
        Wm = KL * (self.KL0 / (mkl + EPS)) if self.renorm_KL else KL

        if self.prev_idx is not None:
            same = np.mean([len(set(idx[i]) & set(self.prev_idx[i])) / self.k
                            for i in range(self.N)])
            rewire = 1.0 - float(same)
        else:
            rewire = float('nan')
        self.prev_idx = idx.copy()

        new_Phi = self.Phi.copy()
        for i in range(self.N):
            nb = idx[i]
            new_Phi[i] += 0.05 * np.mean(
                Wm[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
        self.Phi = new_Phi % (2 * np.pi)

        self.P += self.noise * self.rng.normal(size=(self.N, self.dim))
        self.P = np.maximum(self.P, EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

        r_ev = 0
        if self.firing:
            self.node_mass = 1.0 + self.local_time * KAPPA
            for i in range(self.N):
                nb = idx[i]
                klm = np.mean(KL[i, nb])
                tn = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
                if tn > (1 - np.exp(-klm / D0)) * np.sqrt(self.node_mass[i]):
                    t = np.mean(self.P[nb], axis=0)
                    self.P[i] = np.maximum(
                        self.rng.dirichlet((t + EPS0) / EPS0), EPS)
                    self.local_time[i] += 1
                    r_ev += 1

        rec = {'sweep': s, 'mean_KL': mkl, 'eff_KL': float(np.mean(
                   [np.mean(Wm[i, idx[i]]) for i in range(self.N)])),
               'phi_var': self._phi_var(idx),
               'r': float(np.abs(np.mean(np.exp(1j * self.Phi)))),
               'rewire': rewire, 'fire_rate': r_ev / self.N}
        self.log.append(rec)
        return rec


def run(name, sweeps=600, quiet=False, **kw):
    p = Probe(**kw)
    for s in range(sweeps):
        p.sweep(s)
    L = p.log
    rw = np.nanmean([r['rewire'] for r in L[1:]])
    # sync half-life: first sweep where phi_var < 0.25 (half of 0.5)
    half = next((r['sweep'] for r in L if r['phi_var'] < 0.25), None)
    fin = L[-1]
    if not quiet:
        print(f"{name:<46s} rewire={rw:.4f} | phi_var_fin={fin['phi_var']:.4f}"
              f" | r_fin={fin['r']:.4f} | eff_KL={fin['eff_KL']:.4f}"
              f" | t_half={half if half is not None else '--':>4}")
    return {'name': name, 'rewire_mean': rw, 'phi_var_final': fin['phi_var'],
            'r_final': fin['r'], 'eff_KL_final': fin['eff_KL'],
            't_half': half, 'log': L}


if __name__ == '__main__':
    out = {}
    print('='*118)
    print('TEST F -- DOSE-RESPONSE: P-noise drives rewiring. Firing OFF. '
          'Does sync speed track the rewiring rate?')
    print('='*118)
    out['F'] = []
    for ns in [0.0, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0]:
        out['F'].append(run(f'  noise = {ns:>4} x eps0', noise_scale=ns))

    print()
    print('='*118)
    print('TEST G -- DISCRIMINATOR: graph FROZEN, noise ON. If rewiring is the '
          'mechanism, this must sync anyway.')
    print('='*118)
    out['G'] = []
    for ns in [1.0, 2.0]:
        out['G'].append(run(f'  frozen graph, noise = {ns} x eps0',
                            noise_scale=ns, freeze_graph=True))

    print()
    print('='*118)
    print('TEST H -- CONFOUND: E2 synced, but its mean_KL grew 10x. Freeze the '
          'graph AND hold coupling at canonical strength.')
    print('='*118)
    out['H'] = [run('  frozen + KL renormalised to canonical',
                    noise_scale=1.0, freeze_graph=True, renorm_KL=True),
                run('  frozen + KL free (E2 replication)',
                    noise_scale=1.0, freeze_graph=True)]

    json.dump({k: [{kk: vv for kk, vv in d.items() if kk != 'log'}
                   for d in v] for k, v in out.items()},
              open('/home/claude/zc168_probe3.json', 'w'), indent=1)
    print('\n-> zc168_probe3.json')
