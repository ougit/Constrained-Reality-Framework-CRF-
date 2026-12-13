"""
===============================================================================
  CRF Hybrid V21 — Audit Edition
===============================================================================
  Purpose: Instrument V20.5 to answer the open questions identified by
           Parts I-III of the bracket-correction audit (April 2026).

  Key targets (Priority from CRF_BracketCorrection_v1/v2/v3):

    1A. Reconcile bracket measurements across seeds and N.
    1B. Measure H_a(M), H_b(M) per mass bin, for extrapolation to N->inf.
    1C. Measure p_ev(M) exactly, compute A = <H_a/(1+M)>, B = <ln(1+M)>.

  Also captures the full V20.5 signature (d_s, beta, F, gravity, etc.)
  for consistency check across V21 vs V20.5 reference.

  CHANGES FROM V20.5:
    (a) Parameterised N, max_sweeps, seed.
    (b) Per-event log now includes K12 (D0*H_b), K3 ((Ha+Hb)/2 - sqrt(ds)),
        bracket components, inverse-P sum Sigma_inv, normalized mass m.
    (c) Per-sweep summary stats with tier stratification (Young/Mid/Cryst).
    (d) Raw CSV dumps of all three logs: events, sweeps, snapshots.
    (e) Structured JSON summary with all derived quantities.
    (f) Optional N-scan driver at the bottom.

  OUTPUT FILES (in output_dir, default ./crf_v21_out/):
    events_N{N}_seed{seed}.csv   - one row per R-event
    sweeps_N{N}_seed{seed}.csv   - one row per sweep
    tier_summary_N{N}_seed{seed}.csv - one row per (tier, sweep)
    summary_N{N}_seed{seed}.json - aggregated scalars and verdict

  USAGE (single run):
    python crf_hybrid_v21.py --N 500 --sweeps 1500 --seed 42

  USAGE (N-scan):
    python crf_hybrid_v21.py --scan

  CANONICAL AUDIT TARGETS (from Quantity Registry v1):
    K3:       (H_a + H_b)/2 = sqrt(ds) = 1.73205,  gap ~ 0.003% (idealised)
    K12:      D_0 * H_b = pi/2 = 1.57080,           gap ~ 0.041%
    bracket:  <H_a ln(1+M+kappa) - H_b ln(1+M)> = kappa/ln2 = 0.21650
    beta:     ln(n)/D_0 = 2.21211
    d_s:      3.0 (structural)
    T_avg:    2nK*/[(n-1)eps0] = 35.42  (Wald)

  AUTHOR: Ougit Jarittum (ORCID: 0009-0009-4451-6811)
          Audit instrumentation: Claude (audit Parts I-III)
          CC-BY-NC 4.0, April 2026
===============================================================================
"""

from __future__ import annotations
import argparse
import csv
import json
import os
import sys
import time
import warnings
from dataclasses import dataclass, field
from typing import Any

import numpy as np

warnings.filterwarnings("ignore")

# ============================================================================
# CANONICAL CONSTANTS — do not modify (from CRF Quantity Registry v1)
# ============================================================================
CANONICAL = {
    "n":        8,
    "ds":       3,
    "eps0":     0.00755,
    "alpha":    np.log(2),
    "D0":       8.0 * (1.0 - np.exp(-1.0 / 8.0)),   # 0.94003 (K2)
    "Kstar":    None,   # filled at class init as D0/n
    "kappa":    np.sqrt(3.0) * np.log(2.0) / 8.0,    # 0.15007 (K7)
    "phi":      (1.0 + np.sqrt(5.0)) / 2.0,
    "sqrt_ds":  np.sqrt(3.0),                        # 1.73205
    "ln_n":     np.log(8.0),                         # 2.07944
    "beta_K11": np.log(8.0) / (8.0 * (1.0 - np.exp(-1.0 / 8.0))),  # 2.21211
    "bracket_target": None,  # kappa / ln 2
    "K12_target":     None,  # pi/2
}
CANONICAL["Kstar"]          = CANONICAL["D0"] / CANONICAL["n"]
CANONICAL["bracket_target"] = CANONICAL["kappa"] / CANONICAL["alpha"]
CANONICAL["K12_target"]     = np.pi / 2.0


# ============================================================================
# Mass tier boundaries (matches V20.5 convention)
# ============================================================================
TIER_YOUNG = 0
TIER_MID   = 1
TIER_CRYST = 2
TIER_NAMES = ["Young", "Mid", "Cryst"]


def mass_tier(M: float) -> int:
    if M < 1.3:
        return TIER_YOUNG
    if M < 2.0:
        return TIER_MID
    return TIER_CRYST


# ============================================================================
# CRF Hybrid V21 simulator
# ============================================================================
class CRFHybridV21:

    def __init__(self, N: int = 500, dim: int = 8, k: int = 20,
                 seed: int = 42):
        self.N    = N
        self.dim  = dim
        self.k    = k
        self.seed = seed
        self.EPS  = 1e-8

        # Seed the RNG
        np.random.seed(seed)

        # Constants
        self.alpha     = CANONICAL["alpha"]
        self.I_eff     = 0.7007
        self.eps0      = CANONICAL["eps0"]
        self.D0        = CANONICAL["D0"]
        self.Kstar    = CANONICAL["Kstar"]
        self.kappa     = CANONICAL["kappa"]
        self.SINDY_T   = 0.02
        self.sigma     = 0.5
        self.lam_omega = 0.002
        self.ds_target = CANONICAL["ds"]

        # States
        self.P          = self._init_P()
        self.X          = self._init_X()
        self._add_spatial_bias()
        self.metric     = [np.eye(dim) for _ in range(N)]
        self.local_time = np.zeros(N)
        self.node_mass  = np.ones(N)
        self.Phi        = np.random.rand(N) * 2.0 * np.pi
        self.Psi        = np.random.randn(N) * 0.1

        # Inherited V20 logs
        self.ds_history        = []
        self.r_history         = []
        self.F_history         = []
        self.omega_history     = []
        self.idv_history       = []
        self.gravity_logs      = []

        # Audit-specific per-event log:
        #   each entry is a dict with canonical keys
        self.event_log: list[dict] = []

        # Audit-specific per-sweep summary:
        self.sweep_summary: list[dict] = []

        # Tracking
        self.last_fire_sweep = np.zeros(N, dtype=int)
        self.sweep_counter   = 0
        self.Ncrit           = int(0.147 * N)
        self.n_phase2_history = []
        self.tau_first_lock  = None
        self._lock_streak    = 0
        self._geom_locked    = False

    # ----------------------------------------------------------------------
    # Initialisers (V20.5-compatible; keeps 3D sphere for reference)
    # ----------------------------------------------------------------------
    def _init_P(self):
        P = np.random.rand(self.N, self.dim)
        return P / P.sum(axis=1, keepdims=True)

    def _init_X(self):
        base  = np.random.randn(self.N, 3)
        base /= np.linalg.norm(base, axis=1, keepdims=True)
        extra = np.random.randn(self.N, self.dim - 3) * 0.1
        return np.concatenate([base, extra], axis=1)

    def _add_spatial_bias(self):
        for i in range(self.N):
            bias = np.abs(self.X[i, :self.dim]) + self.eps0
            self.P[i] = bias / bias.sum()

    # ----------------------------------------------------------------------
    # Core dynamics (same as V20.5)
    # ----------------------------------------------------------------------
    def _kl_matrix(self):
        log_P = np.log(self.P + self.EPS)
        H     = (self.P * log_P).sum(axis=1)
        cross = self.P @ log_P.T
        KL    = np.maximum(H[:, None] - cross, 0)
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
            new_Phi[i] += 0.05 * np.mean(
                KL[i, nb] * np.sin(self.Phi[nb] - self.Phi[i]))
        self.Phi = new_Phi % (2 * np.pi)

    def _update_psi(self, idx):
        new_Psi = self.Psi.copy()
        for i in range(self.N):
            nb       = idx[i]
            sel      = np.exp(-np.abs(self.Psi[nb] - self.Psi[i]) / self.sigma)
            sel_sum  = sel.sum() + self.EPS
            new_Psi[i] = (0.9 * self.Psi[i]
                          + 0.1 * np.sum(self.Psi[nb] * sel) / sel_sum
                          + self.eps0 * np.random.randn())
        self.Psi = new_Psi

    def _compute_idv(self, idx):
        H_P      = -(self.P * np.log(self.P + self.EPS)).sum(axis=1)
        phi_var  = np.zeros(self.N)
        psi_grad = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            phi_var[i]  = np.var(np.cos(self.Phi[nb] - self.Phi[i]))
            psi_grad[i] = np.mean(np.abs(self.Psi[nb] - self.Psi[i]))
        V_int = (H_P * (1.0 + phi_var) * (1.0 + psi_grad)
                 * np.log1p(self.node_mass))
        return V_int, H_P, phi_var, psi_grad

    def _compute_tension_threshold(self, KL, idx):
        tension   = np.zeros(self.N)
        threshold = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            kl_mean = np.mean(KL[i, nb])
            tension[i]   = np.mean(KL[i, nb] * np.sqrt(self.node_mass[nb]))
            theta_i      = 1.0 - np.exp(-kl_mean / self.D0)
            threshold[i] = theta_i * np.sqrt(self.node_mass[i])
        return tension, threshold

    def _born_resolve(self, i, idx_i):
        target  = np.mean(self.P[idx_i], axis=0)
        alpha_d = (target + self.eps0) / self.eps0
        return np.maximum(np.random.dirichlet(alpha_d), self.EPS)

    def _metric_leap(self, i, idx_i, KL):
        """V20.5 metric update (3D projection). Kept for consistency."""
        curv = np.zeros(self.dim)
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
        G  = 0.5 * (G + G.T)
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

    # ----------------------------------------------------------------------
    # Spectral dimension estimator (same as V20.5)
    # ----------------------------------------------------------------------
    def _estimate_ds(self, idx, n_trials: int = 16):
        walk_times = list(range(2, 20, 2))
        log_t = np.log(walk_times)
        all_lp = []
        for _ in range(n_trials):
            lp = []
            for wt in walk_times:
                hits = 0
                for s in range(0, self.N, 10):
                    c = s
                    for _ in range(wt):
                        c = int(idx[c, np.random.randint(self.k)])
                    if c == s: hits += 1
                lp.append(np.log(max(hits / (self.N / 10 + self.EPS), 1e-4)))
            all_lp.append(lp)
        mlp = np.mean(all_lp, axis=0)
        if np.std(mlp) < 0.25:
            return np.nan
        slope, _ = np.polyfit(log_t, mlp, 1)
        return -2.0 * slope

    # ----------------------------------------------------------------------
    # AUDIT-SPECIFIC: per-event instrumentation
    # ----------------------------------------------------------------------
    def _record_event(self, i: int, H_before: float, H_after: float,
                      phi_var_i: float, psi_grad_i: float,
                      mass_before: float, T_inter: int):
        """Record a comprehensive per-event log entry."""
        M      = mass_before
        dH     = H_after - H_before
        kappa  = self.kappa

        # Canonical bracket definition (from CRF 21 Final):
        #   bracket = H_a ln(1 + M + kappa) - H_b ln(1 + M)
        bracket = H_after * np.log(1.0 + M + kappa) - H_before * np.log(1.0 + M)

        # Factored form components:
        #   A_i = H_a / (1 + M)          -> mean is A
        #   B_i = ln(1 + M)              -> mean is B
        #   C_i = dH / kappa             -> mean is C
        A_term = H_after / (1.0 + M)
        B_term = np.log(1.0 + M)
        C_term = dH / kappa

        # Identity-check quantities (audit targets):
        K3_val   = 0.5 * (H_after + H_before)     # target = sqrt(ds)
        K12_val  = self.D0 * H_before              # target = pi/2
        m_norm   = M / CANONICAL["phi"]            # K212: m_fire = phi

        # Sigma_inv = sum_k P_k^{-1}  (inverse-entropy mass, see ProofTarget)
        Sigma_inv = float(np.sum(1.0 / (self.P[i] + self.EPS)))

        # Per-event beta (idv-based, matches V20.5 convention):
        f12 = (1.0 + phi_var_i) * (1.0 + psi_grad_i)

        self.event_log.append({
            "sweep":       int(self.sweep_counter),
            "node":        int(i),
            "tier":        int(mass_tier(M)),
            "M":           float(M),
            "m_norm":      float(m_norm),
            "H_before":    float(H_before),
            "H_after":     float(H_after),
            "dH":          float(dH),
            "phi_var":     float(phi_var_i),
            "psi_grad":    float(psi_grad_i),
            "f12":         float(f12),
            "T_inter":     int(T_inter),
            "bracket":     float(bracket),
            "A_term":      float(A_term),
            "B_term":      float(B_term),
            "C_term":      float(C_term),
            "K3_val":      float(K3_val),
            "K12_val":     float(K12_val),
            "Sigma_inv":   float(Sigma_inv),
        })

    # ----------------------------------------------------------------------
    # Main sweep
    # ----------------------------------------------------------------------
    def sweep(self, sweep_idx: int):
        self.sweep_counter = sweep_idx
        KL  = self._kl_matrix()
        idx = self._get_neighbors(KL)
        self._update_phi(KL, idx)
        self._update_psi(idx)

        self.P += self.eps0 * np.random.randn(self.N, self.dim)
        self.P  = np.maximum(self.P, self.EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

        self.node_mass = 1.0 + self.local_time * self.kappa
        V_int, H_P, phi_var, psi_grad = self._compute_idv(idx)
        Omega = self.node_mass - 1.0
        Fi    = H_P / (Omega + self.eps0)

        self.idv_history.append(float(np.mean(V_int)))
        self.omega_history.append(float(np.mean(Omega)))
        self.F_history.append(float(np.mean(Fi)))

        tension, threshold = self._compute_tension_threshold(KL, idx)
        r_ev = 0
        for i in range(self.N):
            if tension[i] > threshold[i]:
                H_before_i = float(H_P[i])
                mass_i     = float(self.node_mass[i])
                phi_var_i  = float(phi_var[i])
                psi_grad_i = float(psi_grad[i])

                # Fire
                self.P[i] = self._born_resolve(i, idx[i])
                self._metric_leap(i, idx[i], KL)

                T_inter = sweep_idx - self.last_fire_sweep[i]
                self.last_fire_sweep[i] = sweep_idx
                self.local_time[i] += 1
                r_ev += 1

                # Recompute H after firing:
                H_after_i = -float(np.sum(self.P[i] * np.log(self.P[i] + self.EPS)))

                self._record_event(
                    i, H_before=H_before_i, H_after=H_after_i,
                    phi_var_i=phi_var_i, psi_grad_i=psi_grad_i,
                    mass_before=mass_i, T_inter=T_inter,
                )

        if sweep_idx > 0 and sweep_idx % 10 == 0:
            self._sindy_prune()

        n_phase2 = int(np.sum(self.node_mass > 1.3))
        self.n_phase2_history.append(n_phase2)

        ds = self._estimate_ds(idx)
        self.ds_history.append(ds)
        self.r_history.append(r_ev)

        # Geometry lock tracking
        if not np.isnan(ds):
            in_lock = (n_phase2 >= self.Ncrit) and (2.8 <= ds <= 3.2)
            if in_lock:
                self._lock_streak += 1
                if self._lock_streak >= 10 and self.tau_first_lock is None:
                    self.tau_first_lock = sweep_idx
                    self._geom_locked = True
            else:
                self._lock_streak = 0

        # Per-sweep summary (tier-stratified):
        sweep_rec: dict[str, Any] = {
            "sweep":    int(sweep_idx),
            "N_fire":   int(r_ev),
            "ds":       float(ds) if not np.isnan(ds) else None,
            "n_phase2": int(n_phase2),
            "M_mean":   float(np.mean(self.node_mass)),
            "M_max":    float(np.max(self.node_mass)),
            "H_mean":   float(np.mean(H_P)),
            "phi_var_mean":  float(np.mean(phi_var)),
            "psi_grad_mean": float(np.mean(psi_grad)),
            "F_mean":   float(np.mean((1.0 + phi_var) * (1.0 + psi_grad))),
        }
        self.sweep_summary.append(sweep_rec)

        return r_ev, ds


# ============================================================================
# Analysis — compute audit-quantities after the run
# ============================================================================
def compute_audit_summary(sim: CRFHybridV21,
                          burn_in_frac: float = 0.30) -> dict:
    """
    Compute all audit-target quantities from the event log,
    honestly stratified by tier and with burn-in excluded.
    """
    n_sweeps = len(sim.sweep_summary)
    burn_in  = int(n_sweeps * burn_in_frac)

    # Keep only post-burn-in events:
    events = [e for e in sim.event_log if e["sweep"] >= burn_in]
    n_events = len(events)

    if n_events == 0:
        return {"error": "no events after burn-in", "n_events": 0}

    out: dict[str, Any] = {
        "N":            sim.N,
        "seed":         sim.seed,
        "n_sweeps":     n_sweeps,
        "burn_in":      burn_in,
        "n_events":     n_events,
    }

    # Global event-weighted averages:
    def agg(key: str) -> dict:
        vals = np.array([e[key] for e in events], dtype=float)
        vals = vals[np.isfinite(vals)]
        if len(vals) == 0:
            return {"mean": None, "std": None, "n": 0}
        return {
            "mean": float(np.mean(vals)),
            "std":  float(np.std(vals)),
            "n":    int(len(vals)),
        }

    for key in ["M", "H_before", "H_after", "dH", "bracket",
                "A_term", "B_term", "C_term",
                "K3_val", "K12_val", "f12",
                "phi_var", "psi_grad", "Sigma_inv"]:
        out["evwt_" + key] = agg(key)

    # Tier-stratified:
    out["tiers"] = {}
    for t in [TIER_YOUNG, TIER_MID, TIER_CRYST]:
        tier_events = [e for e in events if e["tier"] == t]
        tier_name   = TIER_NAMES[t]
        if not tier_events:
            out["tiers"][tier_name] = {"n_events": 0}
            continue
        tier_stats: dict[str, Any] = {"n_events": len(tier_events)}
        for key in ["M", "H_before", "H_after", "dH", "bracket",
                    "A_term", "B_term", "K3_val", "K12_val"]:
            vals = np.array([e[key] for e in tier_events], dtype=float)
            vals = vals[np.isfinite(vals)]
            tier_stats[key] = {
                "mean": float(np.mean(vals)) if len(vals) else None,
                "std":  float(np.std(vals))  if len(vals) else None,
            }
        out["tiers"][tier_name] = tier_stats

    # Sweep-level averages:
    ds_vals = [s["ds"] for s in sim.sweep_summary[burn_in:] if s["ds"] is not None]
    if ds_vals:
        out["ds_mean_post_burn"]  = float(np.mean(ds_vals))
        out["ds_std_post_burn"]   = float(np.std(ds_vals))
        out["ds_median_post_burn"] = float(np.median(ds_vals))

    # T_avg from event log:
    T_inter_vals = np.array([e["T_inter"] for e in events if e["T_inter"] > 0])
    if len(T_inter_vals):
        out["T_avg_events"] = float(np.mean(T_inter_vals))
        out["T_avg_median"] = float(np.median(T_inter_vals))

    # Poisson rate lambda = (post-burn-in sweeps) / T_avg_mean
    if "T_avg_events" in out and out["T_avg_events"] > 0:
        S_post = n_sweeps - burn_in
        out["lambda_est"] = S_post / out["T_avg_events"]

    # Audit-target comparisons:
    bracket_mean = out["evwt_bracket"]["mean"]
    bracket_target = CANONICAL["bracket_target"]
    if bracket_mean is not None:
        out["bracket_target"] = bracket_target
        out["bracket_gap_pct"] = (bracket_mean - bracket_target) / bracket_target * 100

    K12_mean = out["evwt_K12_val"]["mean"]
    K12_target = CANONICAL["K12_target"]
    if K12_mean is not None:
        out["K12_target"] = K12_target
        out["K12_gap_pct"] = (K12_mean - K12_target) / K12_target * 100

    K3_mean = out["evwt_K3_val"]["mean"]
    K3_target = CANONICAL["sqrt_ds"]
    if K3_mean is not None:
        out["K3_target"] = K3_target
        out["K3_gap_pct"] = (K3_mean - K3_target) / K3_target * 100

    # Factored identity check:  A + C*B = 1/ln 2 ?
    A = out["evwt_A_term"]["mean"]
    B = out["evwt_B_term"]["mean"]
    C = out["evwt_C_term"]["mean"]
    inv_ln2 = 1.0 / np.log(2.0)
    if None not in (A, B, C):
        lhs = A + C * B
        out["factored_identity_lhs"]   = lhs
        out["factored_identity_rhs"]   = inv_ln2
        out["factored_identity_gap_pct"] = (lhs - inv_ln2) / inv_ln2 * 100

    # beta per-event via bracket:  beta = f12 * bracket / (-kappa)
    # (just use |beta|)
    if bracket_mean is not None:
        f12_mean = out["evwt_f12"]["mean"]
        if f12_mean is not None:
            out["beta_A_event"] = float(abs(f12_mean * bracket_mean / sim.kappa))
            out["beta_B_formula"] = CANONICAL["beta_K11"]
            out["beta_AB_gap_pct"] = (
                (out["beta_B_formula"] - out["beta_A_event"]) /
                out["beta_B_formula"] * 100
            )

    return out


# ============================================================================
# Output writers
# ============================================================================
def write_events_csv(sim: CRFHybridV21, path: str):
    if not sim.event_log:
        return
    keys = list(sim.event_log[0].keys())
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for row in sim.event_log:
            w.writerow(row)


def write_sweeps_csv(sim: CRFHybridV21, path: str):
    if not sim.sweep_summary:
        return
    keys = list(sim.sweep_summary[0].keys())
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for row in sim.sweep_summary:
            w.writerow(row)


def write_tier_summary_csv(sim: CRFHybridV21, path: str,
                           burn_in_frac: float = 0.30):
    """Per-sweep x per-tier aggregates (compact)."""
    burn_in = int(len(sim.sweep_summary) * burn_in_frac)
    # Group events by (sweep, tier):
    by_key: dict[tuple[int, int], list[dict]] = {}
    for e in sim.event_log:
        if e["sweep"] < burn_in:
            continue
        k = (e["sweep"], e["tier"])
        by_key.setdefault(k, []).append(e)

    keys = ["sweep", "tier", "tier_name", "n", "M_mean",
            "H_before_mean", "H_after_mean", "dH_mean",
            "bracket_mean", "K3_mean", "K12_mean"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for (sw, t), es in sorted(by_key.items()):
            arr = {k: np.array([x[k] for x in es]) for k in
                   ["M", "H_before", "H_after", "dH", "bracket", "K3_val", "K12_val"]}
            w.writerow({
                "sweep":         sw,
                "tier":          t,
                "tier_name":     TIER_NAMES[t],
                "n":             len(es),
                "M_mean":        float(np.mean(arr["M"])),
                "H_before_mean": float(np.mean(arr["H_before"])),
                "H_after_mean":  float(np.mean(arr["H_after"])),
                "dH_mean":       float(np.mean(arr["dH"])),
                "bracket_mean":  float(np.mean(arr["bracket"])),
                "K3_mean":       float(np.mean(arr["K3_val"])),
                "K12_mean":      float(np.mean(arr["K12_val"])),
            })


def write_summary_json(summary: dict, path: str):
    with open(path, "w") as f:
        json.dump(summary, f, indent=2, default=str)


# ============================================================================
# Pretty printer
# ============================================================================
def print_summary(summary: dict):
    print()
    print("=" * 70)
    print(f"AUDIT SUMMARY — N={summary['N']}, seed={summary['seed']}")
    print(f"  sweeps={summary['n_sweeps']}, burn_in={summary['burn_in']}, "
          f"n_events={summary['n_events']}")
    print("=" * 70)

    def fmt_gap(x):
        if x is None:
            return "    N/A"
        return f"{x:+8.4f}%"

    def fmt_val(d, digits=6):
        if d is None or d.get("mean") is None:
            return "N/A"
        return f"{d['mean']:.{digits}f} +/- {d['std']:.{digits}f}"

    print("\n--- Canonical identity targets ---")
    print(f"  bracket    : {fmt_val(summary.get('evwt_bracket'))}")
    print(f"              target = {CANONICAL['bracket_target']:.6f}, "
          f"gap = {fmt_gap(summary.get('bracket_gap_pct'))}")
    print(f"  K12 (D0*H_b): {fmt_val(summary.get('evwt_K12_val'))}")
    print(f"              target = {CANONICAL['K12_target']:.6f}, "
          f"gap = {fmt_gap(summary.get('K12_gap_pct'))}")
    print(f"  K3 (avg H/2): {fmt_val(summary.get('evwt_K3_val'))}")
    print(f"              target = {CANONICAL['sqrt_ds']:.6f}, "
          f"gap = {fmt_gap(summary.get('K3_gap_pct'))}")

    print("\n--- Factored bracket identity A + C*B = 1/ln 2 ---")
    a = summary.get("evwt_A_term", {}).get("mean")
    b = summary.get("evwt_B_term", {}).get("mean")
    c = summary.get("evwt_C_term", {}).get("mean")
    if None not in (a, b, c):
        print(f"  A = <H_a/(1+M)>         = {a:.6f}")
        print(f"  B = <ln(1+M)>           = {b:.6f}")
        print(f"  C = <dH>/kappa          = {c:.6f}")
        print(f"  LHS = A + C*B           = {summary['factored_identity_lhs']:.6f}")
        print(f"  RHS = 1/ln 2            = {summary['factored_identity_rhs']:.6f}")
        print(f"  gap                     = {fmt_gap(summary['factored_identity_gap_pct'])}")

    print("\n--- beta routes ---")
    if "beta_A_event" in summary:
        print(f"  beta_A (= f12*bracket/kappa) = {summary['beta_A_event']:.5f}")
        print(f"  beta_B (= ln n / D0)          = {summary['beta_B_formula']:.5f}")
        print(f"  gap (B-A)/B                   = {fmt_gap(summary['beta_AB_gap_pct'])}")

    print("\n--- Dynamics ---")
    if "ds_mean_post_burn" in summary:
        print(f"  d_s mean (post-burn)    = {summary['ds_mean_post_burn']:.4f} "
              f"(std {summary['ds_std_post_burn']:.4f})")
    if "T_avg_events" in summary:
        print(f"  T_avg (events)          = {summary['T_avg_events']:.2f} sweeps")
    if "lambda_est" in summary:
        print(f"  lambda = S_post/T_avg   = {summary['lambda_est']:.3f}")

    print("\n--- Tier-stratified (audit Part II target) ---")
    print(f"  {'Tier':<8} {'n_ev':>6} {'M_mean':>8} {'H_b':>8} {'H_a':>8} "
          f"{'dH':>8} {'bracket':>9} {'K12':>9}")
    for tname in TIER_NAMES:
        t = summary.get("tiers", {}).get(tname, {})
        if not t or t.get("n_events", 0) == 0:
            print(f"  {tname:<8} {'0':>6}  (no events)")
            continue
        hb = t.get("H_before", {}).get("mean")
        ha = t.get("H_after", {}).get("mean")
        mm = t.get("M", {}).get("mean")
        dh = t.get("dH", {}).get("mean")
        br = t.get("bracket", {}).get("mean")
        k12 = t.get("K12_val", {}).get("mean")
        print(f"  {tname:<8} {t['n_events']:>6} {mm:>8.4f} {hb:>8.4f} "
              f"{ha:>8.4f} {dh:>8.4f} {br:>9.4f} {k12:>9.4f}")

    print("=" * 70)


# ============================================================================
# Main runner
# ============================================================================
def run_single(N: int = 500, sweeps: int = 1500, seed: int = 42,
               output_dir: str = "./crf_v21_out",
               verbose: bool = True) -> dict:
    os.makedirs(output_dir, exist_ok=True)
    t0 = time.time()

    if verbose:
        print(f"\n### CRF V21 run: N={N}, sweeps={sweeps}, seed={seed}")
        print(f"### Canonical: ds={CANONICAL['ds']}, n={CANONICAL['n']}, "
              f"D0={CANONICAL['D0']:.6f}, eps0={CANONICAL['eps0']}")
        print(f"### Targets: bracket={CANONICAL['bracket_target']:.5f}, "
              f"K12={CANONICAL['K12_target']:.5f}, "
              f"K3={CANONICAL['sqrt_ds']:.5f}")

    sim = CRFHybridV21(N=N, seed=seed)

    # Run
    print_every = max(1, sweeps // 20)
    for s in range(sweeps):
        r_ev, ds = sim.sweep(s)
        if verbose and s % print_every == 0:
            ds_s = f"{ds:6.3f}" if not np.isnan(ds) else "   NaN"
            n_ev_total = len(sim.event_log)
            print(f"  sw {s:5d} | R={r_ev:3d} | ds={ds_s} | "
                  f"events_total={n_ev_total} | M_max={np.max(sim.node_mass):.2f}")

    elapsed = time.time() - t0
    if verbose:
        print(f"### Run done in {elapsed:.1f}s. Writing outputs...")

    # Compute summary
    summary = compute_audit_summary(sim, burn_in_frac=0.30)
    summary["elapsed_sec"] = elapsed
    summary["sweeps_requested"] = sweeps

    # Write outputs
    base = f"N{N}_seed{seed}_sw{sweeps}"
    ev_path    = os.path.join(output_dir, f"events_{base}.csv")
    sw_path    = os.path.join(output_dir, f"sweeps_{base}.csv")
    tier_path  = os.path.join(output_dir, f"tier_summary_{base}.csv")
    sum_path   = os.path.join(output_dir, f"summary_{base}.json")

    write_events_csv(sim, ev_path)
    write_sweeps_csv(sim, sw_path)
    write_tier_summary_csv(sim, tier_path, burn_in_frac=0.30)
    write_summary_json(summary, sum_path)

    if verbose:
        print(f"  events   -> {ev_path}  ({len(sim.event_log)} rows)")
        print(f"  sweeps   -> {sw_path}  ({len(sim.sweep_summary)} rows)")
        print(f"  tiers    -> {tier_path}")
        print(f"  summary  -> {sum_path}")
        print_summary(summary)

    return summary


def run_scan(N_list: list[int] = None, seeds: list[int] = None,
             sweeps_per_N: dict = None,
             output_dir: str = "./crf_v21_out") -> list[dict]:
    """
    N-scan driver for Priority 1A+2 audit:
      Cross N and seed, record all summaries.
    """
    if N_list is None:
        N_list = [250, 500, 1000, 2000]
    if seeds is None:
        seeds = [42, 123, 777]
    if sweeps_per_N is None:
        # Longer sweeps for larger N (roughly constant event count per node):
        sweeps_per_N = {
            250:  2000,
            500:  1500,
            1000: 1000,
            2000:  600,
        }

    all_summaries = []
    for N in N_list:
        sw = sweeps_per_N.get(N, 1000)
        for seed in seeds:
            print("\n" + "#" * 70)
            print(f"# SCAN: N={N}, seed={seed}, sweeps={sw}")
            print("#" * 70)
            try:
                summary = run_single(N=N, sweeps=sw, seed=seed,
                                     output_dir=output_dir, verbose=True)
                all_summaries.append(summary)
            except Exception as ex:
                print(f"  FAILED: {ex}")
                all_summaries.append({
                    "N": N, "seed": seed, "sweeps": sw, "error": str(ex),
                })

    # Cross-run summary
    cross_path = os.path.join(output_dir, "scan_summary.json")
    with open(cross_path, "w") as f:
        json.dump(all_summaries, f, indent=2, default=str)
    print(f"\n### Scan summary -> {cross_path}")

    return all_summaries


# ============================================================================
# CLI
# ============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="CRF Hybrid V21 — audit-instrumented simulator")
    parser.add_argument("--N", type=int, default=500,
                        help="Number of nodes (default 500)")
    parser.add_argument("--sweeps", type=int, default=1500,
                        help="Number of sweeps (default 1500)")
    parser.add_argument("--seed", type=int, default=42,
                        help="RNG seed (default 42)")
    parser.add_argument("--output-dir", type=str, default="./crf_v21_out",
                        help="Output directory (default ./crf_v21_out)")
    parser.add_argument("--scan", action="store_true",
                        help="Run N-scan campaign")
    parser.add_argument("--scan-Ns", type=str, default="250,500,1000,2000",
                        help="Comma-separated N list for --scan")
    parser.add_argument("--scan-seeds", type=str, default="42,123,777",
                        help="Comma-separated seed list for --scan")
    parser.add_argument("--quiet", action="store_true",
                        help="Reduce verbosity")

    args = parser.parse_args()

    if args.scan:
        N_list = [int(x) for x in args.scan_Ns.split(",")]
        seeds  = [int(x) for x in args.scan_seeds.split(",")]
        run_scan(N_list=N_list, seeds=seeds, output_dir=args.output_dir)
    else:
        run_single(N=args.N, sweeps=args.sweeps, seed=args.seed,
                   output_dir=args.output_dir, verbose=not args.quiet)
