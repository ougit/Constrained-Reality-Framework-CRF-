#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zc168_phase_probe.py — the two tests pre-committed for ZC168.

TEST A (engine verbatim): V21.3 dynamics untouched. External wrapper measures
        mean(KL), phi_var, r, per sweep. Question: is the activity-era phase
        disorder held by a threshold (none exists) or by coupling starvation?

TEST B (counterfactual): the SAME engine with an omega_i term injected,
        sigma_Omega = 0.1001 -- the exact value the corpus's quoted
        K_c^Omega = (2/pi)*sigma_Omega = 0.0637 requires. This is NOT a
        canonical run. It asks: if the threshold the corpus describes had
        actually existed, would the corpus's own numbers have come out?

KILL CONDITIONS (pre-committed, PWA-19, before any output was seen):
  A-confirm : mean(KL) decays toward eps0 AND |d(phi_var)/dt| tracks mean(KL)
              -> coupling-starved, not threshold-held.
  A-kill    : mean(KL) stays >> eps0 while phi_var sits flat
              -> something else holds it; GAP-ZC168-01 stays open.
  B-vindicate: omega-run reproduces phi_var ~ 0.473 stably AND omega=0 run
              does not -> the sub-threshold reading was right after all.
  B-refute  : omega-run behaves DIFFERENTLY from Part A's description
              -> Part A's numbers came from an omega=0 engine.

Engine dynamics are reproduced verbatim from CRF_Hybrid_V21_3.py
(_update_phi, _kl_matrix, _get_neighbors, born resolve, theta trigger).
The ONLY modification in Test B is the additive omega_i term, isolated behind
a flag so Test A is bit-identical to canonical.
"""
import numpy as np
import json

EPS = 1e-8
LN2 = np.log(2)
I_EFF = 0.7007
EPS0 = abs(I_EFF - LN2)          # 0.00755, the instability floor
D0 = 0.9403
KAPPA = 0.15


class PhaseProbe:
    def __init__(self, N=500, dim=8, k=20, seed=12345,
                 omega_sigma=0.0):
        """omega_sigma = 0.0 -> Test A (canonical, engine verbatim).
           omega_sigma > 0.0 -> Test B (counterfactual injection)."""
        self.N, self.dim, self.k = N, dim, k
        self.rng = np.random.default_rng(seed)
        self.P = self._init_P()
        self.X = self._init_X()
        self.Phi = self.rng.random(N) * 2 * np.pi
        self.local_time = np.zeros(N)
        self.node_mass = np.ones(N)

        # TEST B ONLY: natural frequencies. Zero in canonical.
        self.omega_sigma = omega_sigma
        self.omega = self.rng.normal(0.0, omega_sigma, N) if omega_sigma > 0 \
            else np.zeros(N)

        self.log = []

    def _init_P(self):
        P = self.rng.random((self.N, self.dim))
        return P / P.sum(axis=1, keepdims=True)

    def _init_X(self):
        base = self.rng.normal(size=(self.N, 3))
        base /= np.linalg.norm(base, axis=1, keepdims=True)
        extra = self.rng.normal(size=(self.N, self.dim - 3)) * 0.1
        return np.concatenate([base, extra], axis=1)

    def _kl_matrix(self):
        log_P = np.log(self.P + EPS)
        H = (self.P * log_P).sum(axis=1)
        cross = self.P @ log_P.T
        KL = np.maximum(H[:, None] - cross, 0)
        np.fill_diagonal(KL, 0)
        return KL

    def _get_neighbors(self, KL):
        KLi = KL.copy()
        np.fill_diagonal(KLi, np.inf)
        return np.argsort(KLi, axis=1)[:, :self.k]

    def _update_phi(self, KL, idx):
        """CANONICAL (V20.3 = V20.4 = V21.3), verbatim:
             new_Phi[i] += 0.05 * mean( KL[i,nb] * sin(Phi[nb]-Phi[i]) )
           TEST B adds the omega_i term the textbook Kuramoto has and the
           canonical engine does not."""
        new_Phi = self.Phi.copy()
        for i in range(self.N):
            nb = idx[i]
            coupling = 0.05 * np.mean(
                KL[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
            new_Phi[i] += self.omega[i] + coupling   # omega == 0 in Test A
        self.Phi = new_Phi % (2 * np.pi)

    def _born_resolve(self, i, nb):
        target = np.mean(self.P[nb], axis=0)
        alpha_d = (target + EPS0) / EPS0
        return np.maximum(self.rng.dirichlet(alpha_d), EPS)

    def _phi_var(self, KL, idx):
        """phi_var = Var over neighbour pairs of cos(dPhi) -- the quantity
        Part A derives as 1/2 from 'uniform phases'."""
        vals = []
        for i in range(self.N):
            vals.extend(np.cos(self.Phi[idx[i]] - self.Phi[i]))
        return float(np.var(vals))

    def _order_r(self):
        return float(np.abs(np.mean(np.exp(1j * self.Phi))))

    def sweep(self, s):
        KL = self._kl_matrix()
        idx = self._get_neighbors(KL)

        self._update_phi(KL, idx)

        # delta never stops (Axiom 0)
        self.P += EPS0 * self.rng.normal(size=(self.N, self.dim))
        self.P = np.maximum(self.P, EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

        self.node_mass = 1.0 + self.local_time * KAPPA

        # R-events: dynamic theta, inertia
        r_ev = 0
        for i in range(self.N):
            nb = idx[i]
            kl_mean = np.mean(KL[i, nb])
            tension = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
            theta_i = 1.0 - np.exp(-kl_mean / D0)
            if tension > theta_i * np.sqrt(self.node_mass[i]):
                self.P[i] = self._born_resolve(i, nb)
                self.local_time[i] += 1
                r_ev += 1

        # neighbour-mean KL: the actual coupling strength the phase field feels
        mean_KL = float(np.mean([np.mean(KL[i, idx[i]]) for i in range(self.N)]))
        rec = {'sweep': s,
               'mean_KL': mean_KL,
               'K_eff': 0.05 * mean_KL,      # the engine's effective coupling
               'phi_var': self._phi_var(KL, idx),
               'r': self._order_r(),
               'r_events': r_ev,
               'fire_rate': r_ev / self.N}
        self.log.append(rec)
        return rec


def run(name, omega_sigma, sweeps=400, seed=12345):
    print(f'\n{"="*72}\n{name}  (omega_sigma={omega_sigma})\n{"="*72}')
    p = PhaseProbe(seed=seed, omega_sigma=omega_sigma)
    for s in range(sweeps):
        rec = p.sweep(s)
        if s % 40 == 0 or s == sweeps - 1:
            print(f"  sw {s:3d} | mean_KL={rec['mean_KL']:.5f} "
                  f"K_eff={rec['K_eff']:.6f} | phi_var={rec['phi_var']:.4f} "
                  f"| r={rec['r']:.4f} | fire={rec['fire_rate']:.3f}")
    return p.log


if __name__ == '__main__':
    SWEEPS = 400
    logA = run('TEST A -- ENGINE VERBATIM (canonical, omega=0)',
               omega_sigma=0.0, sweeps=SWEEPS)
    # sigma_Omega the corpus's K_c^Omega = 0.0637 requires: 0.0637*pi/2
    SIGMA_REQ = 0.0637 * np.pi / 2
    logB = run(f'TEST B -- OMEGA INJECTED (sigma_Omega={SIGMA_REQ:.4f}, '
               f'the value K_c^Omega=0.0637 implies)',
               omega_sigma=SIGMA_REQ, sweeps=SWEEPS)

    json.dump({'testA': logA, 'testB': logB, 'sigma_req': SIGMA_REQ,
               'eps0': EPS0},
              open('/home/claude/zc168_probe_results.json', 'w'), indent=1)
    print('\nresults -> zc168_probe_results.json')
