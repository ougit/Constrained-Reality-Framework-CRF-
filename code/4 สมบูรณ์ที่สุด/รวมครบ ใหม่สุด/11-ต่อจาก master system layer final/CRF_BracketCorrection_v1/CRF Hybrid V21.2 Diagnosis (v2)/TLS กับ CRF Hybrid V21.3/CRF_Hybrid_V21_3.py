"""
===============================================================================
  CRF Hybrid V21.3 — Phase-Ordered Identity Testing
===============================================================================
  Addresses ALL Priority 1–4 items from V21.2 Diagnosis v2:

  PRIORITY 1a — Crit→Sub transition boundary detector
    New: sweeps tagged as transition events when activity drops Crit→Sub
    while maturity bin is Mature. K6 and var_m measured in ±1 transition window.
    Prediction: ⟨m_fire⟩ → φ at transition (V21.2 missed this by sampling wrong regime).

  PRIORITY 1b — Dependency direction test
    New: Hb_offset injection. Every 100 sweeps, apply ±ΔH_inject to all Hb
    (via P rescaling) and check whether K6 convergence at Sub is disturbed.
    If K6 is robust under K3/K12 perturbation → identities independent.
    If K6 degrades → geometry-first structure is confirmed.

  PRIORITY 2 — ds at N=2000 (V20.5 baseline comparison)
    Spatial d_s estimator (V20.6 fix): X[:,:3] k-NN walk, walk_times scale
    as t_upper = 20*(N/500)^(2/3). Eliminates KL-NN saturation bias.
    V21.2 bug: still used KL k-NN walk → d_s→4 at N=2000.

  PRIORITY 3 — Phase hierarchy reading
    Dual-axis classifier: Axis-1 activity (N_fire/N), Axis-2 maturity (cum_phase2).
    Each event inherits regime PAIR (activity_label, maturity_label).
    Phase hierarchy: Hyper→Crit(geometry)→Sub(algebra)→Quiet(drift).
    Identity homes:
      K3, K12, K14, bracket → (Crit, any maturity)
      K6, var_m             → (Sub, Mature)
      Factored A+CB         → (Crit, Mature)  [requires stable p(M)]

  PRIORITY 4 — Separate fII_crit concepts
    Concept A (cumulative/maturity): cum_phase2 = |M>1.3|/N → monotonic
    Concept B (activity/concurrent): a(t) = N_fire/N per sweep → fluctuating
    Burn-in gate: drop events where cum_phase2 < 0.10 (prevents sweep 0–3
    Crit bursts from polluting K6 at large N).

  CARRY-OVER from V21.2 (unchanged):
    - All canonical constants and targets
    - Two-pass firing (N_fire known before Born resampling)
    - Per-event logging with full IDV components
    - Five activity regimes: Burst/Hyper/Crit/Sub/Quiet

  NEW OUTPUTS:
    - event.maturity_label: Pre / NearCrit / Mature
    - event.is_transition: True if sweep is Crit→Sub transition event
    - event.burn_in_pass: True if cum_phase2 ≥ 0.10 at sweep time
    - by_regime[activity][maturity] — 15-cell identity table
    - transition_window statistics (K6, var_m, K3, K12 in ±1 sweep)
    - perturbation test: K6 gap with/without Hb offset
    - spatial ds estimator (V20.6 algorithm, N-scaled walk times)

  AUTHOR: Ougit Jarittum (ORCID: 0009-0009-4451-6811)
          V21.3: Claude (V21.2 Diagnosis v2 implementation)
          CC-BY-NC 4.0, April 2026
===============================================================================
"""

from __future__ import annotations
import argparse, csv, json, os, time, warnings
from typing import Any

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import KDTree

warnings.filterwarnings("ignore")

# ============================================================================
# CANONICAL CONSTANTS  (δ-chain, no free parameters)
# ============================================================================
def _solve_kstar(D0: float) -> float:
    return brentq(lambda x: x - (1.0 - np.exp(-x / D0)), 1e-6, D0)

CANONICAL = {
    "n":              8,
    "ds":             3.031,          # V20.3 confirmed value
    "ds_target":      3.0,            # theoretical target
    "eps0":           0.00755,
    "alpha":          np.log(2),
    "D0":             0.9403,
    "kappa":          0.15,
    "phi":            (1.0 + np.sqrt(5.0)) / 2.0,
    "K12_target":     np.pi / 2.0,
    "K3_target":      np.sqrt(3.0),
    "K6_target":      (1.0 + np.sqrt(5.0)) / 2.0,     # φ
    "K7prime_target": 0.5 - np.sqrt(3.0) / 64.0,      # 1/2 - √ds/n²
    "K14_target":     4.0,                             # F·φ² = 4
    "fII_crit_meas":  0.147,
    "fII_crit_deriv": 0.125,                           # 1/n
    "fII_lock_tls":   0.140,                           # TLS v2 prediction
    # Burn-in gate: events before cum_phase2 ≥ BURNIN_GATE are excluded
    # from K6 and var_m tests (prevents M=1.0 pollution at large N)
    "burnin_gate":    0.10,
}
CANONICAL["Kstar"]          = _solve_kstar(CANONICAL["D0"])
CANONICAL["bracket_target"] = CANONICAL["kappa"] / CANONICAL["alpha"]  # κ/ln2
CANONICAL["var_m_target"]   = (CANONICAL["kappa"] * np.sqrt(CANONICAL["ds"])
                               / CANONICAL["phi"])                      # κ√ds/φ

# ============================================================================
# AXIS-1: Activity regime  (per-sweep N_fire/N)
# ============================================================================
ACT_QUIET = -1   # < 0.02
ACT_SUB   = 0    # 0.02 – 0.09
ACT_CRIT  = 1    # 0.09 – 0.20   ← geometry lock window
ACT_HYPER = 2    # 0.20 – 0.50
ACT_BURST = 3    # ≥ 0.50

ACT_NAMES = {ACT_QUIET:"Quiet", ACT_SUB:"Sub", ACT_CRIT:"Crit",
             ACT_HYPER:"Hyper", ACT_BURST:"Burst"}

def classify_activity(N_fire: int, N: int) -> int:
    f = N_fire / N
    if f >= 0.50: return ACT_BURST
    if f >= 0.20: return ACT_HYPER
    if f >= 0.09: return ACT_CRIT
    if f >= 0.02: return ACT_SUB
    return ACT_QUIET

# ============================================================================
# AXIS-2: Maturity regime  (per-sweep cum_phase2 = |M>1.3|/N)
# ============================================================================
MAT_PRE      = 0   # < 0.08             — before any geometry forms
MAT_NEARCRIT = 1   # 0.08 – 0.18        — contains 0.147 (geometry lock)
MAT_MATURE   = 2   # ≥ 0.18             — post-lock, algebra eligible

MAT_NAMES = {MAT_PRE:"Pre", MAT_NEARCRIT:"NearCrit", MAT_MATURE:"Mature"}

def classify_maturity(cum_phase2: float) -> int:
    if cum_phase2 >= 0.18: return MAT_MATURE
    if cum_phase2 >= 0.08: return MAT_NEARCRIT
    return MAT_PRE

# Mass tier (for per-tier β analysis, unchanged)
def mass_tier(M: float) -> int:
    if M < 1.3: return 0
    if M < 2.0: return 1
    return 2

# ============================================================================
# SPATIAL ds ESTIMATOR  (V20.6 algorithm — fixes KL-NN saturation bias)
# ============================================================================
def estimate_ds_spatial(X3: np.ndarray, N: int, k: int,
                         node_mass: np.ndarray,
                         n_trials: int = 16, EPS: float = 1e-8) -> float:
    """
    Random walk on X[:,:3] spatial k-NN graph (not KL-NN).

    V21.2 bug: used KL k-NN → after crystallisation KL≈0 → near-random graph
    → mixes in 2-3 steps → d_s bias to 4-5 at N≥2000.

    Fix: spatial graph preserves geometry permanently.
    Walk times scaled as t_upper = 20*(N/500)^(2/3) to stay in diffusive regime.
    Case Blue: prefer Phase-II walk starts (mass > 1.3).
    """
    t_upper = max(20, int(20 * (N / 500) ** (2/3)))
    walk_times = np.unique(
        np.round(np.linspace(2, t_upper, 10)).astype(int)
    ).tolist()
    n_walkers = max(50, N // 10)

    # Build spatial k-NN (fast for N≤1000; batched for N>1000)
    if N <= 1000:
        diff = X3[:, None, :] - X3[None, :, :]
        dist2 = np.sum(diff**2, axis=-1)
        np.fill_diagonal(dist2, np.inf)
        sp_idx = np.argsort(dist2, axis=1)[:, :k]
    else:
        try:
            tree = KDTree(X3)
            _, sp_idx = tree.query(X3, k=k+1)
            sp_idx = sp_idx[:, 1:]     # exclude self
        except Exception:
            # Fallback: batched
            sp_idx = np.zeros((N, k), dtype=int)
            batch = 200
            for b in range(0, N, batch):
                be = min(b + batch, N)
                bsz = be - b
                diff = X3[b:be, None, :] - X3[None, :, :]
                d2 = np.sum(diff**2, axis=-1)
                for i in range(bsz): d2[i, b+i] = np.inf
                sp_idx[b:be] = np.argsort(d2, axis=1)[:, :k]

    # Case Blue: prefer Phase-II walk starts
    phase2_nodes = np.where(node_mass > 1.3)[0]
    if len(phase2_nodes) >= 11:
        n_sel = min(n_walkers, len(phase2_nodes))
        starts = np.random.choice(phase2_nodes, n_sel, replace=False)
    else:
        starts = np.random.choice(N, n_walkers, replace=False)

    log_t = np.log(np.array(walk_times, dtype=float))
    all_lp = []
    for _ in range(n_trials):
        lp = []
        for wt in walk_times:
            hits = 0
            for s in starts:
                c = int(s)
                for _ in range(wt):
                    c = int(sp_idx[c, np.random.randint(k)])
                if c == int(s): hits += 1
            lp.append(np.log(max(hits / (len(starts) + EPS), 1e-4)))
        all_lp.append(lp)

    mlp = np.mean(all_lp, axis=0)
    if np.std(mlp) < 0.10:
        return float('nan')
    slope, _ = np.polyfit(log_t, mlp, 1)
    return -2.0 * slope

# ============================================================================
# SIMULATOR
# ============================================================================
class CRFHybridV21_3:
    def __init__(self, N: int = 500, dim: int = 8, k: int = 20,
                 seed: int = 42, hb_perturb_interval: int = 0,
                 hb_perturb_delta: float = 0.05):
        """
        Parameters
        ----------
        hb_perturb_interval : int
            If > 0, apply Hb perturbation every this many sweeps (Priority 1b test).
            0 = disabled (default run).
        hb_perturb_delta : float
            Magnitude of Hb offset injection (in entropy units). Default 0.05.
        """
        self.N, self.dim, self.k, self.seed = N, dim, k, seed
        self.EPS = 1e-8
        np.random.seed(seed)

        self.alpha     = CANONICAL["alpha"]
        self.eps0      = CANONICAL["eps0"]
        self.D0        = CANONICAL["D0"]
        self.Kstar     = CANONICAL["Kstar"]
        self.kappa     = CANONICAL["kappa"]
        self.SINDY_T   = 0.02
        self.sigma     = 0.5
        self.lam_omega = 0.002

        self.burnin_gate = CANONICAL["burnin_gate"]
        self.hb_perturb_interval = hb_perturb_interval
        self.hb_perturb_delta    = hb_perturb_delta
        self._perturbation_active = False    # True during injection window

        self.P          = self._init_P()
        self.X          = self._init_X()
        self._add_spatial_bias()
        self.metric     = [np.eye(dim) for _ in range(N)]
        self.local_time = np.zeros(N)
        self.node_mass  = np.ones(N)
        self.Phi        = np.random.rand(N) * 2 * np.pi
        self.Psi        = np.random.randn(N) * 0.1

        # Logs
        self.event_log:  list[dict] = []
        self.sweep_log:  list[dict] = []
        self.last_fire_sweep = np.zeros(N, dtype=int)
        self.sweep_counter   = 0

        # Transition boundary detection state
        self._prev_act_regime = ACT_QUIET    # activity regime of previous sweep
        self._prev_mat_regime = MAT_PRE      # maturity of previous sweep

    # ────────────────────────────────────────────────
    # Initialisation
    # ────────────────────────────────────────────────
    def _init_P(self):
        P = np.random.rand(self.N, self.dim)
        return P / P.sum(axis=1, keepdims=True)

    def _init_X(self):
        base = np.random.randn(self.N, 3)
        base /= np.linalg.norm(base, axis=1, keepdims=True)
        extra = np.random.randn(self.N, self.dim - 3) * 0.1
        return np.concatenate([base, extra], axis=1)

    def _add_spatial_bias(self):
        for i in range(self.N):
            bias = np.abs(self.X[i, :self.dim]) + self.eps0
            self.P[i] = bias / bias.sum()

    # ────────────────────────────────────────────────
    # Core field updates
    # ────────────────────────────────────────────────
    def _kl_matrix(self):
        log_P = np.log(self.P + self.EPS)
        H = (self.P * log_P).sum(axis=1)
        cross = self.P @ log_P.T
        KL = np.maximum(H[:, None] - cross, 0)
        np.fill_diagonal(KL, 0)
        return KL

    def _get_neighbors(self, KL):
        KL_inf = KL.copy()
        np.fill_diagonal(KL_inf, np.inf)
        return np.argsort(KL_inf, axis=1)[:, :self.k]

    def _update_phi(self, KL, idx):
        new_Phi = self.Phi.copy()
        for i in range(self.N):
            nb = idx[i]
            new_Phi[i] += 0.05 * np.mean(KL[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
        self.Phi = new_Phi % (2 * np.pi)

    def _update_psi(self, idx):
        new_Psi = self.Psi.copy()
        for i in range(self.N):
            nb = idx[i]
            sel = np.exp(-np.abs(self.Psi[nb] - self.Psi[i]) / self.sigma)
            sel_sum = sel.sum() + self.EPS
            new_Psi[i] = (0.9 * self.Psi[i]
                         + 0.1 * np.sum(self.Psi[nb] * sel) / sel_sum
                         + self.eps0 * np.random.randn())
        self.Psi = new_Psi

    def _compute_idv(self, idx):
        H_P = -(self.P * np.log(self.P + self.EPS)).sum(axis=1)
        phi_var  = np.zeros(self.N)
        psi_grad = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            phi_var[i]  = np.var(np.cos(self.Phi[nb] - self.Phi[i]))
            psi_grad[i] = np.mean(np.abs(self.Psi[nb] - self.Psi[i]))
        V_int = H_P * (1.0 + phi_var) * (1.0 + psi_grad) * np.log1p(self.node_mass)
        return V_int, H_P, phi_var, psi_grad

    def _compute_tension_threshold(self, KL, idx):
        tension   = np.zeros(self.N)
        threshold = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            kl_mean     = np.mean(KL[i, nb])
            tension[i]  = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
            theta_i     = 1.0 - np.exp(-kl_mean / self.D0)
            threshold[i] = theta_i * np.sqrt(self.node_mass[i])
        return tension, threshold

    def _born_resolve(self, i, idx_i):
        target  = np.mean(self.P[idx_i], axis=0)
        alpha_d = (target + self.eps0) / self.eps0
        return np.maximum(np.random.dirichlet(alpha_d), self.EPS)

    def _metric_leap(self, i, idx_i, KL):
        curv  = np.zeros(self.dim)
        for j in idx_i:
            curv += KL[i, j] * (self.X[j] - self.X[i])
        curv /= self.k
        align = np.mean(self.X[idx_i], axis=0) - self.X[i]
        self.X[i] += 0.1 * curv + 0.05 * align + self.eps0 * np.random.randn(self.dim)
        G = self.metric[i] + 0.01 * np.outer(curv, curv)
        Omega_i = float(self.node_mass[i] - 1.0)
        for j in idx_i:
            r3    = (self.X[j] - self.X[i])[:3]
            cos_p = np.cos(self.Phi[j] - self.Phi[i])
            G[:3, :3] += self.lam_omega * Omega_i * cos_p * np.outer(r3, r3)
        G = 0.5 * (G + G.T)
        ev, evec = np.linalg.eigh(G)
        ev = np.clip(ev, self.eps0, 2.0)
        self.metric[i] = evec @ np.diag(ev) @ evec.T

    def _sindy_prune(self):
        for i in range(self.N):
            ev, evec = np.linalg.eigh(self.metric[i])
            changed = False
            for j in range(self.dim):
                if self.eps0 < ev[j] < self.SINDY_T:
                    ev[j] = self.eps0 + np.random.rand() * self.eps0 * 0.1
                    changed = True
            if changed:
                self.metric[i] = evec @ np.diag(ev) @ evec.T
            for d in range(3, self.dim):
                if abs(self.X[i, d]) < self.SINDY_T:
                    self.X[i, d] = np.sign(self.X[i, d]) * self.eps0

    # ────────────────────────────────────────────────
    # Priority 1b: Hb perturbation injection
    # Rescale P uniformly to shift mean entropy by +delta,
    # then immediately re-normalise. Perturbs Born outcomes
    # on next firing without changing threshold dynamics.
    # ────────────────────────────────────────────────
    def _apply_hb_perturbation(self, delta: float):
        """
        Inject a small entropy offset to P (affects Hb = H_before on next event).
        Method: add delta/dim to each component, renormalise.
        Sign: positive delta → increase entropy (flatten P toward uniform).
        """
        noise = delta / self.dim
        self.P += noise
        self.P = np.maximum(self.P, self.EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

    # ────────────────────────────────────────────────
    # Transition boundary detection (Priority 1a)
    # ────────────────────────────────────────────────
    def _is_crit_to_sub_transition(self, act_now: int, mat_now: int) -> bool:
        """
        True if this sweep is the ARRIVAL sweep of a Crit→Sub transition
        AND the system is Mature (cum_phase2 ≥ 0.18).
        Detector: previous sweep was Crit, current sweep is Sub, both Mature.
        """
        return (self._prev_act_regime == ACT_CRIT
                and act_now == ACT_SUB
                and mat_now == MAT_MATURE
                and self._prev_mat_regime == MAT_MATURE)

    # ────────────────────────────────────────────────
    # Main sweep
    # ────────────────────────────────────────────────
    def sweep(self, sweep_idx: int):
        self.sweep_counter = sweep_idx

        # ── Optional Hb perturbation (Priority 1b) ──
        if (self.hb_perturb_interval > 0
                and sweep_idx > 0
                and sweep_idx % self.hb_perturb_interval == 0):
            self._apply_hb_perturbation(self.hb_perturb_delta)
            self._perturbation_active = True
        else:
            # Active only for 1 sweep after injection
            self._perturbation_active = (
                self.hb_perturb_interval > 0
                and sweep_idx > 0
                and (sweep_idx - 1) % self.hb_perturb_interval == 0
            )

        KL  = self._kl_matrix()
        idx = self._get_neighbors(KL)
        self._update_phi(KL, idx)
        self._update_psi(idx)

        self.P += self.eps0 * np.random.randn(self.N, self.dim)
        self.P  = np.maximum(self.P, self.EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

        self.node_mass = 1.0 + self.local_time * self.kappa
        V_int, H_P, phi_var, psi_grad = self._compute_idv(idx)
        tension, threshold = self._compute_tension_threshold(KL, idx)

        n_phase2     = int(np.sum(self.node_mass > 1.3))
        cum_fraction = n_phase2 / self.N
        mat_regime   = classify_maturity(cum_fraction)
        burn_in_pass = (cum_fraction >= self.burnin_gate)

        # First pass: collect firings with pre-fire state
        pending = []
        for i in range(self.N):
            if tension[i] > threshold[i]:
                pending.append({
                    "i":         i,
                    "H_before":  float(H_P[i]),
                    "mass_before": float(self.node_mass[i]),
                    "phi_var":   float(phi_var[i]),
                    "psi_grad":  float(psi_grad[i]),
                })

        N_fire         = len(pending)
        concurrent_frac = N_fire / self.N
        act_regime     = classify_activity(N_fire, self.N)
        is_transition  = self._is_crit_to_sub_transition(act_regime, mat_regime)

        # Determine transition window membership:
        # Events are in the window if current OR previous sweep was a transition point.
        # We mark them with the sweep index; post-processing identifies the ±1 window.

        # Second pass: fire and log
        fire_masses = []
        for ev in pending:
            i            = ev["i"]
            H_before_i   = ev["H_before"]
            mass_i       = ev["mass_before"]
            phi_var_i    = ev["phi_var"]
            psi_grad_i   = ev["psi_grad"]

            self.P[i] = self._born_resolve(i, idx[i])
            self._metric_leap(i, idx[i], KL)

            T_inter = sweep_idx - self.last_fire_sweep[i]
            self.last_fire_sweep[i] = sweep_idx
            self.local_time[i] += 1

            H_after_i = -float(np.sum(self.P[i] * np.log(self.P[i] + self.EPS)))
            dH        = H_after_i - H_before_i
            M         = mass_i
            bracket   = (H_after_i * np.log(1.0 + M + self.kappa)
                         - H_before_i * np.log(1.0 + M))
            f12       = (1.0 + phi_var_i) * (1.0 + psi_grad_i)

            self.event_log.append({
                # Identifiers
                "sweep":            int(sweep_idx),
                "node":             int(i),
                # Dual-axis classification
                "act_regime":       int(act_regime),
                "act_name":         ACT_NAMES[act_regime],
                "mat_regime":       int(mat_regime),
                "mat_name":         MAT_NAMES[mat_regime],
                # Transition / burn-in flags
                "is_transition":    bool(is_transition),
                "burn_in_pass":     bool(burn_in_pass),
                "perturbed":        bool(self._perturbation_active),
                # Activity and maturity state
                "concurrent_frac":  float(concurrent_frac),
                "cum_phase2_frac":  float(cum_fraction),
                "tier":             int(mass_tier(M)),
                # Physical quantities
                "M":                float(M),
                "m_sq_less_m":      float(M * (M - 1.0)),
                "H_before":         float(H_before_i),
                "H_after":          float(H_after_i),
                "dH":               float(dH),
                "phi_var":          float(phi_var_i),
                "psi_grad":         float(psi_grad_i),
                "f12":              float(f12),
                "T_inter":          int(T_inter),
                # Identity values (raw)
                "bracket":          float(bracket),
                "A_term":           float(H_after_i / (1.0 + M)),
                "B_term":           float(np.log(1.0 + M)),
                "C_term":           float(dH / self.kappa),
                "K3_val":           float(0.5 * (H_after_i + H_before_i)),
                "K12_val":          float(self.D0 * H_before_i),
            })
            fire_masses.append(mass_i)

        if sweep_idx > 0 and sweep_idx % 10 == 0:
            self._sindy_prune()

        # Spatial ds (V20.6 algorithm)
        ds = estimate_ds_spatial(self.X[:, :3], self.N, self.k,
                                  self.node_mass, n_trials=16, EPS=self.EPS)

        self.sweep_log.append({
            "sweep":            int(sweep_idx),
            "N_fire":           int(N_fire),
            "concurrent_frac":  float(concurrent_frac),
            "cum_phase2_frac":  float(cum_fraction),
            "act_regime":       int(act_regime),
            "act_name":         ACT_NAMES[act_regime],
            "mat_regime":       int(mat_regime),
            "mat_name":         MAT_NAMES[mat_regime],
            "is_transition":    bool(is_transition),
            "burn_in_pass":     bool(burn_in_pass),
            "ds_spatial":       float(ds) if not np.isnan(ds) else None,
            "n_phase2":         int(n_phase2),
            "M_pop_mean":       float(np.mean(self.node_mass)),
            "M_fire_mean":      float(np.mean(fire_masses)) if fire_masses else None,
            "M_fire_var":       float(np.var(fire_masses)) if len(fire_masses) > 1 else None,
            "M_max":            float(np.max(self.node_mass)),
        })

        # Update transition detector state
        self._prev_act_regime = act_regime
        self._prev_mat_regime = mat_regime

        return N_fire, ds, concurrent_frac, act_regime, mat_regime

    # ────────────────────────────────────────────────
    def run(self, max_sweeps: int = 500, verbose: bool = True):
        t0 = time.time()
        if verbose:
            print(f"V21.3  N={self.N}  seed={self.seed}  "
                  f"perturb={'ON every '+str(self.hb_perturb_interval)+'sw' if self.hb_perturb_interval else 'OFF'}")
            print(f"  burn-in gate: cum_phase2 >= {self.burnin_gate}")
            print(f"  ds estimator: spatial X[:,:3], walk_times scale as 20*(N/500)^(2/3)")
            print("-" * 66)
        for s in range(max_sweeps):
            N_fire, ds, cf, ar, mr = self.sweep(s)
            if verbose and s % 50 == 0:
                ds_str = f"{ds:.3f}" if ds and not np.isnan(ds) else "  NaN"
                cum    = self.sweep_log[-1]["cum_phase2_frac"]
                print(f"  sw {s:4d} | fire={N_fire:4d}({cf:.3f}) "
                      f"| {ACT_NAMES[ar]:5s}/{MAT_NAMES[mr]:8s} "
                      f"| cum={cum:.3f} | ds={ds_str}")
        elapsed = time.time() - t0
        if verbose:
            print(f"Done in {elapsed:.1f}s")


# ============================================================================
# AUDIT SUMMARY
# ============================================================================
def _agg(events: list[dict], key: str) -> dict:
    """Aggregate a scalar field over a list of events."""
    vals = np.array([e[key] for e in events], dtype=float)
    vals = vals[np.isfinite(vals)]
    if len(vals) == 0:
        return {"mean": None, "std": None, "var": None, "n": 0}
    return {"mean": float(np.mean(vals)), "std": float(np.std(vals)),
            "var":  float(np.var(vals)),  "n":   int(len(vals))}


def _identity_tests(events: list[dict]) -> dict:
    """Compute all identity gaps for an event slice."""
    if not events:
        return {}
    tests = {}
    C = CANONICAL

    M_agg       = _agg(events, "M")
    K3_agg      = _agg(events, "K3_val")
    K12_agg     = _agg(events, "K12_val")
    bracket_agg = _agg(events, "bracket")
    mm1_agg     = _agg(events, "m_sq_less_m")
    f12_agg     = _agg(events, "f12")
    phi_var_agg = _agg(events, "phi_var")
    A_agg       = _agg(events, "A_term")
    B_agg       = _agg(events, "B_term")
    C_agg       = _agg(events, "C_term")

    def gap(meas, target):
        if meas is None or target == 0: return None
        return (meas - target) / abs(target) * 100.0

    if M_agg["mean"] is not None:
        tests["K6"]     = {"measured": M_agg["mean"],     "target": C["K6_target"],
                           "gap_pct": gap(M_agg["mean"], C["K6_target"])}
        tests["var_m"]  = {"measured": M_agg["var"],      "target": C["var_m_target"],
                           "gap_pct": gap(M_agg["var"],   C["var_m_target"])}
        tests["K6_alg"] = {"measured": mm1_agg["mean"],   "target": 1.0,
                           "gap_pct": gap(mm1_agg["mean"], 1.0)}

    if K3_agg["mean"] is not None:
        tests["K3"]     = {"measured": K3_agg["mean"],    "target": C["K3_target"],
                           "gap_pct": gap(K3_agg["mean"], C["K3_target"])}

    if K12_agg["mean"] is not None:
        tests["K12"]    = {"measured": K12_agg["mean"],   "target": C["K12_target"],
                           "gap_pct": gap(K12_agg["mean"], C["K12_target"])}

    if bracket_agg["mean"] is not None:
        tests["bracket"]= {"measured": bracket_agg["mean"], "target": C["bracket_target"],
                           "gap_pct": gap(bracket_agg["mean"], C["bracket_target"])}

    if phi_var_agg["mean"] is not None:
        tests["K7prime"]= {"measured": phi_var_agg["mean"], "target": C["K7prime_target"],
                           "gap_pct": gap(phi_var_agg["mean"], C["K7prime_target"])}

    if f12_agg["mean"] is not None:
        K14_meas = f12_agg["mean"] * CANONICAL["phi"]**2
        tests["K14"]    = {"measured": K14_meas, "target": C["K14_target"],
                           "gap_pct": gap(K14_meas, C["K14_target"])}

    A, B, Cv = A_agg["mean"], B_agg["mean"], C_agg["mean"]
    if None not in (A, B, Cv):
        lhs = A + Cv * B
        inv_ln2 = 1.0 / np.log(2.0)
        tests["factored"] = {"A": A, "B": B, "C": Cv, "lhs": lhs,
                             "target": inv_ln2,
                             "gap_pct": gap(lhs, inv_ln2)}
    return tests


def compute_audit(sim: CRFHybridV21_3) -> dict:
    out = {
        "N": sim.N, "seed": sim.seed,
        "n_sweeps":  len(sim.sweep_log),
        "n_events":  len(sim.event_log),
        "targets":   {k: float(v) if isinstance(v, (int, float, np.floating)) else v
                      for k, v in CANONICAL.items() if isinstance(v, (int, float, np.floating))},
    }

    # ── 1. Dual-axis 15-cell table ──────────────────────────────────────
    cells: dict[str, Any] = {}
    for ar in [ACT_BURST, ACT_HYPER, ACT_CRIT, ACT_SUB, ACT_QUIET]:
        a_name = ACT_NAMES[ar]
        for mr in [MAT_PRE, MAT_NEARCRIT, MAT_MATURE]:
            m_name = MAT_NAMES[mr]
            # All events in this cell
            evs_all = [e for e in sim.event_log
                       if e["act_regime"] == ar and e["mat_regime"] == mr]
            # Burn-in passed subset (for K6/var_m)
            evs_burn = [e for e in evs_all if e["burn_in_pass"]]
            cell = {
                "n_all":       len(evs_all),
                "n_burn_pass": len(evs_burn),
                "tests_all":   _identity_tests(evs_all),
                "tests_burn":  _identity_tests(evs_burn),   # K6/var_m meaningful here
            }
            cells[f"{a_name}/{m_name}"] = cell
    out["dual_axis"] = cells

    # ── 2. Classic single-axis (activity only, all events) ─────────────
    classic: dict[str, Any] = {}
    for ar in [ACT_BURST, ACT_HYPER, ACT_CRIT, ACT_SUB, ACT_QUIET]:
        a_name = ACT_NAMES[ar]
        evs = [e for e in sim.event_log if e["act_regime"] == ar]
        evs_burn = [e for e in evs if e["burn_in_pass"]]
        sweeps_r = [s for s in sim.sweep_log if s["act_regime"] == ar
                    and s["ds_spatial"] is not None]
        ds_vals  = [s["ds_spatial"] for s in sweeps_r]
        classic[a_name] = {
            "n_events":    len(evs),
            "n_burn_pass": len(evs_burn),
            "tests_all":   _identity_tests(evs),
            "tests_burn":  _identity_tests(evs_burn),
            "ds_mean":     float(np.mean(ds_vals)) if ds_vals else None,
            "ds_std":      float(np.std(ds_vals))  if ds_vals else None,
            "ds_n_sweeps": len(ds_vals),
        }
    out["classic"] = classic

    # ── 3. Transition boundary window (Priority 1a) ─────────────────────
    # Find all sweep indices that are flagged is_transition
    trans_sweeps = {s["sweep"] for s in sim.sweep_log if s["is_transition"]}
    # Expand ±1
    window_sweeps = set()
    for ts in trans_sweeps:
        window_sweeps |= {ts - 1, ts, ts + 1}
    evs_trans = [e for e in sim.event_log if e["sweep"] in window_sweeps]
    out["transition_window"] = {
        "n_transition_sweeps": len(trans_sweeps),
        "n_window_events":     len(evs_trans),
        "tests":               _identity_tests(evs_trans),
    }

    # ── 4. Perturbation test (Priority 1b) ──────────────────────────────
    if sim.hb_perturb_interval > 0:
        evs_pert   = [e for e in sim.event_log if e["perturbed"]
                      and e["act_regime"] == ACT_SUB and e["burn_in_pass"]]
        evs_unpert = [e for e in sim.event_log if not e["perturbed"]
                      and e["act_regime"] == ACT_SUB and e["burn_in_pass"]]
        out["perturbation_test"] = {
            "n_perturbed":   len(evs_pert),
            "n_unperturbed": len(evs_unpert),
            "K6_perturbed":  _identity_tests(evs_pert).get("K6"),
            "K6_unperturbed":_identity_tests(evs_unpert).get("K6"),
            "K3_perturbed":  _identity_tests(evs_pert).get("K3"),
            "K3_unperturbed":_identity_tests(evs_unpert).get("K3"),
        }
    else:
        out["perturbation_test"] = {"status": "disabled (hb_perturb_interval=0)"}

    # ── 5. ds summary ────────────────────────────────────────────────────
    all_ds = [s["ds_spatial"] for s in sim.sweep_log if s["ds_spatial"] is not None]
    late_ds = [s["ds_spatial"] for s in sim.sweep_log
               if s["ds_spatial"] is not None and s["sweep"] >= len(sim.sweep_log) // 2]
    out["ds_summary"] = {
        "mean_all":  float(np.mean(all_ds))  if all_ds  else None,
        "std_all":   float(np.std(all_ds))   if all_ds  else None,
        "mean_late": float(np.mean(late_ds)) if late_ds else None,
        "std_late":  float(np.std(late_ds))  if late_ds else None,
        "n_valid":   len(all_ds),
        "estimator": "spatial_X3_kdtree",
    }

    return out


# ============================================================================
# PRETTY PRINTER
# ============================================================================
def _gap_star(g):
    if g is None: return "    ?"
    if abs(g) < 1.0: return f"{g:+6.2f}% ★"
    if abs(g) < 5.0: return f"{g:+6.2f}% ◆"
    return f"{g:+6.2f}%"

def print_audit(aud: dict):
    N, seed = aud["N"], aud["seed"]
    print()
    print("=" * 80)
    print(f"V21.3 AUDIT  N={N}  seed={seed}  "
          f"sweeps={aud['n_sweeps']}  events={aud['n_events']}")
    print("=" * 80)

    # Classic single-axis summary (for comparison with V21.2)
    print("\n── Classic single-axis (activity × all maturity) ──")
    print(f"  {'Regime':<8} {'n_ev':>6} {'n_burn':>7} {'K3':>9} {'K12':>9} "
          f"{'K6':>9} {'bracket':>10} {'K14':>9} {'ds_mean':>8}")
    for rname in ["Hyper", "Crit", "Sub", "Quiet"]:
        r = aud["classic"].get(rname, {})
        n_ev = r.get("n_events", 0)
        n_bu = r.get("n_burn_pass", 0)
        t    = r.get("tests_all", {})
        tb   = r.get("tests_burn", {})
        K3_g  = t.get("K3",      {}).get("gap_pct")
        K12_g = t.get("K12",     {}).get("gap_pct")
        K6_g  = tb.get("K6",     {}).get("gap_pct")   # use burn-in-gated for K6
        br_g  = t.get("bracket", {}).get("gap_pct")
        K14_g = t.get("K14",     {}).get("gap_pct")
        ds_m  = r.get("ds_mean")
        ds_s  = f"{ds_m:.3f}" if ds_m else "   —"
        print(f"  {rname:<8} {n_ev:>6} {n_bu:>7} "
              f"{_gap_star(K3_g):>9} {_gap_star(K12_g):>9} "
              f"{_gap_star(K6_g):>9} {_gap_star(br_g):>10} "
              f"{_gap_star(K14_g):>9} {ds_s:>8}")

    # Phase ordering highlight
    print("\n── Phase ordering: identity homes ──")
    crit_tests = aud["classic"].get("Crit",  {}).get("tests_all",  {})
    sub_tests  = aud["classic"].get("Sub",   {}).get("tests_burn", {})
    print(f"  K3   Crit: {_gap_star(crit_tests.get('K3',{}).get('gap_pct'))}  "
          f"  Sub: {_gap_star(sub_tests.get('K3',{}).get('gap_pct'))}")
    print(f"  K12  Crit: {_gap_star(crit_tests.get('K12',{}).get('gap_pct'))}  "
          f"  Sub: {_gap_star(sub_tests.get('K12',{}).get('gap_pct'))}")
    print(f"  K6   Crit: {_gap_star(aud['classic'].get('Crit',{}).get('tests_burn',{}).get('K6',{}).get('gap_pct'))}  "
          f"  Sub: {_gap_star(sub_tests.get('K6',{}).get('gap_pct'))}")
    print(f"  var_m Crit: {_gap_star(aud['classic'].get('Crit',{}).get('tests_burn',{}).get('var_m',{}).get('gap_pct'))}  "
          f"  Sub: {_gap_star(sub_tests.get('var_m',{}).get('gap_pct'))}")

    # Transition window
    tw = aud.get("transition_window", {})
    n_trans = tw.get("n_transition_sweeps", 0)
    n_wev   = tw.get("n_window_events", 0)
    print(f"\n── Transition boundary (Crit→Sub, Mature) ──")
    print(f"  transition sweeps detected: {n_trans}  |  ±1 window events: {n_wev}")
    if n_wev > 0:
        tw_t = tw.get("tests", {})
        print(f"  K6 in window:   {_gap_star(tw_t.get('K6',{}).get('gap_pct'))}  "
              f"(predicted: < 5%)")
        print(f"  K3 in window:   {_gap_star(tw_t.get('K3',{}).get('gap_pct'))}")
        print(f"  var_m in window:{_gap_star(tw_t.get('var_m',{}).get('gap_pct'))}")
    else:
        print("  (none detected — run longer or check N/sweep count)")

    # Perturbation test
    pt = aud.get("perturbation_test", {})
    if "K6_perturbed" in pt:
        print(f"\n── Priority 1b: Hb perturbation test ──")
        K6_p  = (pt.get("K6_perturbed")  or {}).get("gap_pct")
        K6_u  = (pt.get("K6_unperturbed") or {}).get("gap_pct")
        K3_p  = (pt.get("K3_perturbed")  or {}).get("gap_pct")
        K3_u  = (pt.get("K3_unperturbed") or {}).get("gap_pct")
        print(f"  K6  perturbed: {_gap_star(K6_p)}   unperturbed: {_gap_star(K6_u)}")
        print(f"  K3  perturbed: {_gap_star(K3_p)}   unperturbed: {_gap_star(K3_u)}")
        if K6_p is not None and K6_u is not None:
            if abs(K6_p - K6_u) < 2.0:
                print("  → K6 robust under Hb perturbation → identities independent")
            else:
                print("  → K6 sensitive to Hb perturbation → geometry-first structure")

    # ds summary
    ds = aud.get("ds_summary", {})
    print(f"\n── ds (spatial estimator, V20.6 algorithm) ──")
    print(f"  mean_all = {ds.get('mean_all', '—'):.4f} ± {ds.get('std_all','—'):.4f}"
          f"  (n={ds.get('n_valid','—')})")
    print(f"  mean_late= {ds.get('mean_late','—'):.4f} ± {ds.get('std_late','—'):.4f}"
          f"  (target: 3.031)")

    print()


# ============================================================================
# OUTPUT WRITERS
# ============================================================================
def write_events_csv(sim: CRFHybridV21_3, path: str):
    if not sim.event_log: return
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sim.event_log[0].keys()))
        w.writeheader()
        for row in sim.event_log:
            w.writerow(row)

def write_sweeps_csv(sim: CRFHybridV21_3, path: str):
    if not sim.sweep_log: return
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sim.sweep_log[0].keys()))
        w.writeheader()
        for row in sim.sweep_log:
            w.writerow(row)

def write_audit_json(aud: dict, path: str):
    with open(path, "w") as f:
        json.dump(aud, f, indent=2, default=str)


# ============================================================================
# ENTRY POINT
# ============================================================================
def main():
    ap = argparse.ArgumentParser(description="CRF Hybrid V21.3")
    ap.add_argument("--N",      type=int, default=500)
    ap.add_argument("--seed",   type=int, default=42)
    ap.add_argument("--sweeps", type=int, default=500)
    ap.add_argument("--perturb_interval", type=int, default=0,
                    help="Hb perturbation interval (0=off). Priority 1b test.")
    ap.add_argument("--perturb_delta", type=float, default=0.05)
    ap.add_argument("--out_dir", type=str, default="/mnt/user-data/outputs")
    ap.add_argument("--quiet",   action="store_true")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    tag = f"N{args.N}_s{args.seed}"

    sim = CRFHybridV21_3(
        N=args.N, seed=args.seed,
        hb_perturb_interval=args.perturb_interval,
        hb_perturb_delta=args.perturb_delta,
    )
    sim.run(max_sweeps=args.sweeps, verbose=not args.quiet)

    aud = compute_audit(sim)
    print_audit(aud)

    write_events_csv(sim,  f"{args.out_dir}/V21_3_events_{tag}.csv")
    write_sweeps_csv(sim,  f"{args.out_dir}/V21_3_sweeps_{tag}.csv")
    write_audit_json(aud,  f"{args.out_dir}/V21_3_audit_{tag}.json")
    print(f"Output written to {args.out_dir}/V21_3_*_{tag}.*")


if __name__ == "__main__":
    main()
