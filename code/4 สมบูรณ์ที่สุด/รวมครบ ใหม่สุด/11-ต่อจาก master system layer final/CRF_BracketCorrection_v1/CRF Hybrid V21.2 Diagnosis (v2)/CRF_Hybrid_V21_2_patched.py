"""
===============================================================================
  CRF Hybrid V21.2 — Geometry Lock Edition
===============================================================================
  PURPOSE: Third recalibration after consulting NotebookLM + Project Memory.

  CORRECTED UNDERSTANDING:
  
  f_II_crit = 0.147 is NOT cumulative "fraction of Phase II nodes".
  It is the CRITICAL CONCURRENT FIRING FRACTION: fraction of nodes that
  fire IN THE SAME SWEEP (renewal window).
  
  Two distinct quantities:
    - cum_phase2 = count(M > 1.3)/N     (monotonic, node-level cumulative)
    - concurrent = N_fire/N              (per-sweep, geometry-level activity)
  
  The "Geometry Lock" regime (where canonical identities hold) is when
    concurrent = N_fire/N ≈ f_crit = 0.147
  
  Two predicted values for f_crit:
    - 1/n = 0.125 (Ψ-mode symmetry derivation)
    - 0.147 (measured, including 1.18× collective enhancement)
    - enhancement ratio ≈ φ^(1/3) = 1.174 (candidate algebraic form)

  K6 Fourth Fixed Point:
    m_fire = φ = 1.618 (per firing event, not per sweep)
    m(m-1) = 1 algebraically exact

  REGIME CLASSIFICATION (per sweep):
    REGIME_SUB:   N_fire/N < 0.09          (below geometry lock threshold)
    REGIME_CRIT:  0.09 ≤ N_fire/N < 0.20   (geometry lock window)  <-- KEY
    REGIME_HYPER: 0.20 ≤ N_fire/N < 0.50   (over-active)
    REGIME_QUIET: N_fire/N < 0.02          (near-silent, saturated)

  Each event inherits the regime of its sweep.
  
  Canonical identities should hold in REGIME_CRIT events.

  NEW V21.2 OUTPUTS:
    - sweep.concurrent_frac (= N_fire/N)
    - event.sweep_regime (from N_fire/N)
    - event.cum_phase2_frac (from cumulative)
    - Separate summaries per regime
    - K6 test using only events with concurrent in CRIT window
    - K7 Variance test with same stratification

  AUTHOR: Ougit Jarittum (ORCID: 0009-0009-4451-6811)
          V21.2 recalibration: Claude (after NotebookLM consultation)
          CC-BY-NC 4.0, April 2026
===============================================================================
"""

from __future__ import annotations
import argparse, csv, json, os, time, warnings
from typing import Any

import numpy as np

warnings.filterwarnings("ignore")

# ============================================================================
# CANONICAL CONSTANTS
# ============================================================================
def _solve_kstar(D0: float) -> float:
    """K* = fixed point of θ(x) = 1-exp(-x/D0) = x  (CRF θ-formula)."""
    from scipy.optimize import brentq
    return brentq(lambda x: x - (1.0 - np.exp(-x / D0)), 1e-6, D0)

# D0 = 0.9403  (SINDy/EIC measured value; identity D0 = 1-n·ε₀ gives 0.9396, gap 0.08%)
# kappa = 0.15  (simulator parameter; K7 hypothesis κ=√ds·ln2/n gives 0.15007, gap 0.05%
#               but K7 is Hypothesis-class — use the exact simulator constant here)
# Kstar = θ-fixed-point, NOT D0/n
CANONICAL = {
    "n":              8,
    "ds":             3,
    "eps0":           0.00755,
    "alpha":          np.log(2),
    "D0":             0.9403,                             # SINDy measured (not n(1-e^{-1/n}))
    "Kstar":          None,                               # set below via θ-fixed-point
    "kappa":          0.15,                               # exact simulator parameter (not K7 formula)
    "phi":            (1.0 + np.sqrt(5.0)) / 2.0,
    "sqrt_ds":        np.sqrt(3.0),
    "ln_n":           np.log(8.0),
    "beta_K11":       None,                               # set below: ds·ln2/D0
    "bracket_target": None,                               # set below: κ/ln2
    "K12_target":     np.pi/2.0,
    "K3_target":      np.sqrt(3.0),
    "K6_target":      (1.0 + np.sqrt(5.0))/2.0,          # φ
    "K7prime_target": 0.5 - np.sqrt(3.0)/64.0,           # K7': φ_var = 1/2 - √ds/n²  (Derived)
    "var_m_target":   None,                               # set below: κ·√ds/φ (for M-variance test)
    "fII_crit_meas":  0.147,                              # measured
    "fII_crit_deriv": 0.125,                              # 1/n
}
CANONICAL["Kstar"]          = _solve_kstar(CANONICAL["D0"])          # θ-fixed-point
CANONICAL["beta_K11"]       = 3.0 * CANONICAL["alpha"] / CANONICAL["D0"]  # ds·ln2/D0
CANONICAL["bracket_target"] = CANONICAL["kappa"] / CANONICAL["alpha"]     # κ/ln2
CANONICAL["var_m_target"]   = (CANONICAL["kappa"] * CANONICAL["sqrt_ds"]  # κ√ds/φ  (for M-var)
                               / CANONICAL["phi"])


# ============================================================================
# Regime classification (based on concurrent firing fraction = N_fire/N)
# ============================================================================
REGIME_QUIET = -1    # <0.02  near-silent (post-saturation)
REGIME_SUB   = 0     # 0.02-0.09  sub-critical
REGIME_CRIT  = 1     # 0.09-0.20  GEOMETRY LOCK WINDOW (canonical identities)
REGIME_HYPER = 2     # 0.20-0.50  hyper-critical (start-up burst)
REGIME_BURST = 3     # >=0.50  burst (sw 0 typical)
REGIME_NAMES = {
    REGIME_QUIET: "Quiet",
    REGIME_SUB:   "Sub",
    REGIME_CRIT:  "Crit",  # <-- Geometry Lock, canonical identities
    REGIME_HYPER: "Hyper",
    REGIME_BURST: "Burst",
}


def classify_concurrent_regime(N_fire: int, N: int) -> int:
    f = N_fire / N
    if f >= 0.50:
        return REGIME_BURST
    if f >= 0.20:
        return REGIME_HYPER
    if f >= 0.09:
        return REGIME_CRIT
    if f >= 0.02:
        return REGIME_SUB
    return REGIME_QUIET


# Mass tier boundaries
TIER_YOUNG, TIER_MID, TIER_CRYST = 0, 1, 2
TIER_NAMES = ["Young", "Mid", "Cryst"]
def mass_tier(M: float) -> int:
    if M < 1.3: return TIER_YOUNG
    if M < 2.0: return TIER_MID
    return TIER_CRYST


# ============================================================================
# Simulator
# ============================================================================
class CRFHybridV21_2:
    def __init__(self, N=500, dim=8, k=20, seed=42):
        self.N, self.dim, self.k, self.seed = N, dim, k, seed
        self.EPS = 1e-8
        np.random.seed(seed)

        self.alpha     = CANONICAL["alpha"]
        self.eps0      = CANONICAL["eps0"]
        self.D0        = CANONICAL["D0"]
        self.Kstar    = CANONICAL["Kstar"]
        self.kappa     = CANONICAL["kappa"]
        self.SINDY_T   = 0.02
        self.sigma     = 0.5
        self.lam_omega = 0.002

        self.Ncrit = int(CANONICAL["fII_crit_meas"] * N)
        self.Ncrit_deriv = int(CANONICAL["fII_crit_deriv"] * N)

        self.P          = self._init_P()
        self.X          = self._init_X()
        self._add_spatial_bias()
        self.metric     = [np.eye(dim) for _ in range(N)]
        self.local_time = np.zeros(N)
        self.node_mass  = np.ones(N)
        self.Phi        = np.random.rand(N)*2*np.pi
        self.Psi        = np.random.randn(N)*0.1

        self.event_log: list[dict] = []
        self.sweep_summary: list[dict] = []
        self.last_fire_sweep = np.zeros(N, dtype=int)
        self.sweep_counter = 0

    def _init_P(self):
        P = np.random.rand(self.N, self.dim)
        return P / P.sum(axis=1, keepdims=True)

    def _init_X(self):
        base = np.random.randn(self.N, 3)
        base /= np.linalg.norm(base, axis=1, keepdims=True)
        extra = np.random.randn(self.N, self.dim-3)*0.1
        return np.concatenate([base, extra], axis=1)

    def _add_spatial_bias(self):
        for i in range(self.N):
            bias = np.abs(self.X[i, :self.dim]) + self.eps0
            self.P[i] = bias/bias.sum()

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
        self.Phi = new_Phi % (2*np.pi)

    def _update_psi(self, idx):
        new_Psi = self.Psi.copy()
        for i in range(self.N):
            nb = idx[i]
            sel = np.exp(-np.abs(self.Psi[nb] - self.Psi[i])/self.sigma)
            sel_sum = sel.sum() + self.EPS
            new_Psi[i] = (0.9*self.Psi[i]
                         + 0.1*np.sum(self.Psi[nb]*sel)/sel_sum
                         + self.eps0*np.random.randn())
        self.Psi = new_Psi

    def _compute_idv(self, idx):
        H_P = -(self.P * np.log(self.P + self.EPS)).sum(axis=1)
        phi_var = np.zeros(self.N)
        psi_grad = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            phi_var[i] = np.var(np.cos(self.Phi[nb] - self.Phi[i]))
            psi_grad[i] = np.mean(np.abs(self.Psi[nb] - self.Psi[i]))
        V_int = (H_P * (1.0 + phi_var) * (1.0 + psi_grad)
                 * np.log1p(self.node_mass))
        return V_int, H_P, phi_var, psi_grad

    def _compute_tension_threshold(self, KL, idx):
        tension = np.zeros(self.N)
        threshold = np.zeros(self.N)
        for i in range(self.N):
            nb = idx[i]
            kl_mean = np.mean(KL[i, nb])
            tension[i] = np.mean(KL[i, nb]*np.sqrt(self.node_mass[nb]))
            theta_i = 1.0 - np.exp(-kl_mean/self.D0)
            threshold[i] = theta_i*np.sqrt(self.node_mass[i])
        return tension, threshold

    def _born_resolve(self, i, idx_i):
        target = np.mean(self.P[idx_i], axis=0)
        alpha_d = (target + self.eps0)/self.eps0
        return np.maximum(np.random.dirichlet(alpha_d), self.EPS)

    def _metric_leap(self, i, idx_i, KL):
        curv = np.zeros(self.dim)
        for j in idx_i:
            curv += KL[i, j]*(self.X[j] - self.X[i])
        curv /= self.k
        align = np.mean(self.X[idx_i], axis=0) - self.X[i]
        self.X[i] += 0.1*curv + 0.05*align + self.eps0*np.random.randn(self.dim)
        G = self.metric[i] + 0.01*np.outer(curv, curv)
        Omega_i = float(self.node_mass[i] - 1.0)
        for j in idx_i:
            r3 = (self.X[j] - self.X[i])[:3]
            cos_p = np.cos(self.Phi[j] - self.Phi[i])
            G[:3,:3] += self.lam_omega*Omega_i*cos_p*np.outer(r3, r3)
        G = 0.5*(G + G.T)
        ev, evec = np.linalg.eigh(G)
        ev = np.clip(ev, self.eps0, 2.0)
        self.metric[i] = evec @ np.diag(ev) @ evec.T

    def _sindy_prune(self):
        for i in range(self.N):
            ev, evec = np.linalg.eigh(self.metric[i])
            changed = False
            for j in range(self.dim):
                if self.eps0 < ev[j] < self.SINDY_T:
                    ev[j] = self.eps0 + np.random.rand()*self.eps0*0.1
                    changed = True
            if changed:
                self.metric[i] = evec @ np.diag(ev) @ evec.T
            for d in range(3, self.dim):
                if abs(self.X[i, d]) < self.SINDY_T:
                    self.X[i, d] = np.sign(self.X[i, d])*self.eps0

    def _estimate_ds(self, idx, n_trials=16):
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
                lp.append(np.log(max(hits/(self.N/10 + self.EPS), 1e-4)))
            all_lp.append(lp)
        mlp = np.mean(all_lp, axis=0)
        if np.std(mlp) < 0.25:
            return np.nan
        slope, _ = np.polyfit(log_t, mlp, 1)
        return -2.0*slope

    def sweep(self, sweep_idx):
        """One sweep. Returns (N_fire, ds, concurrent_frac, regime).
        Events are recorded WITHOUT the regime — regime is assigned AFTER
        sweep completes (since we need N_fire count first)."""
        self.sweep_counter = sweep_idx
        KL  = self._kl_matrix()
        idx = self._get_neighbors(KL)
        self._update_phi(KL, idx)
        self._update_psi(idx)

        self.P += self.eps0*np.random.randn(self.N, self.dim)
        self.P  = np.maximum(self.P, self.EPS)
        self.P /= self.P.sum(axis=1, keepdims=True)

        self.node_mass = 1.0 + self.local_time*self.kappa
        V_int, H_P, phi_var, psi_grad = self._compute_idv(idx)

        tension, threshold = self._compute_tension_threshold(KL, idx)

        n_phase2 = int(np.sum(self.node_mass > 1.3))
        cum_fraction = n_phase2 / self.N

        # First pass: collect potential firings with their pre-fire state
        pending_events = []
        for i in range(self.N):
            if tension[i] > threshold[i]:
                pending_events.append({
                    "i": i,
                    "H_before": float(H_P[i]),
                    "mass_before": float(self.node_mass[i]),
                    "phi_var": float(phi_var[i]),
                    "psi_grad": float(psi_grad[i]),
                })

        # Now N_fire is known, compute regime
        N_fire = len(pending_events)
        concurrent_frac = N_fire / self.N
        regime = classify_concurrent_regime(N_fire, self.N)

        # Second pass: actually fire and record events with regime
        fire_masses = []
        for ev in pending_events:
            i = ev["i"]
            H_before_i = ev["H_before"]
            mass_i = ev["mass_before"]
            phi_var_i = ev["phi_var"]
            psi_grad_i = ev["psi_grad"]

            self.P[i] = self._born_resolve(i, idx[i])
            self._metric_leap(i, idx[i], KL)

            T_inter = sweep_idx - self.last_fire_sweep[i]
            self.last_fire_sweep[i] = sweep_idx
            self.local_time[i] += 1

            H_after_i = -float(np.sum(self.P[i]*np.log(self.P[i] + self.EPS)))

            # Record event
            M = mass_i
            dH = H_after_i - H_before_i
            bracket_val = H_after_i*np.log(1.0 + M + self.kappa) - H_before_i*np.log(1.0 + M)
            f12 = (1.0 + phi_var_i)*(1.0 + psi_grad_i)

            self.event_log.append({
                "sweep":        int(sweep_idx),
                "node":         int(i),
                "regime":       int(regime),
                "concurrent_frac": float(concurrent_frac),
                "cum_phase2_frac": float(cum_fraction),
                "tier":         int(mass_tier(M)),
                "M":            float(M),
                "m_norm_phi":   float(M/CANONICAL["phi"]),
                "m_sq_less_m":  float(M*(M-1.0)),
                "H_before":     float(H_before_i),
                "H_after":      float(H_after_i),
                "dH":           float(dH),
                "phi_var":      float(phi_var_i),
                "psi_grad":     float(psi_grad_i),
                "f12":          float(f12),
                "T_inter":      int(T_inter),
                "bracket":      float(bracket_val),
                "A_term":       float(H_after_i/(1.0+M)),
                "B_term":       float(np.log(1.0+M)),
                "C_term":       float(dH/self.kappa),
                "K3_val":       float(0.5*(H_after_i+H_before_i)),
                "K12_val":      float(self.D0*H_before_i),
                "K14_F_phi2":   float(f12*CANONICAL["phi"]**2),
                "bracket_M":    float(H_after_i*np.log(M+self.kappa)
                                      - H_before_i*np.log(max(M, self.EPS))),
                "phi_var_i":    float(phi_var_i),
                "Sigma_inv":    float(np.sum(1.0/(self.P[i] + self.EPS))),
            })
            fire_masses.append(mass_i)

        if sweep_idx > 0 and sweep_idx % 10 == 0:
            self._sindy_prune()

        ds = self._estimate_ds(idx)

        self.sweep_summary.append({
            "sweep":            int(sweep_idx),
            "N_fire":           int(N_fire),
            "concurrent_frac":  float(concurrent_frac),
            "cum_phase2_frac":  float(cum_fraction),
            "regime":           int(regime),
            "regime_name":      REGIME_NAMES[regime],
            "ds":               float(ds) if not np.isnan(ds) else None,
            "n_phase2":         int(n_phase2),
            "M_pop_mean":       float(np.mean(self.node_mass)),
            "M_fire_mean":      float(np.mean(fire_masses)) if fire_masses else None,
            "M_fire_var":       float(np.var(fire_masses))  if len(fire_masses)>1 else None,
            "M_max":            float(np.max(self.node_mass)),
            "H_mean":           float(np.mean(H_P)),
            "phi_var_mean":     float(np.mean(phi_var)),
            "psi_grad_mean":    float(np.mean(psi_grad)),
            "F_mean":           float(np.mean((1.0 + phi_var)*(1.0 + psi_grad))),
        })

        return N_fire, ds, concurrent_frac, regime


# ============================================================================
# Audit summary
# ============================================================================
def compute_audit_summary(sim: CRFHybridV21_2) -> dict:
    if not sim.event_log:
        return {"error": "no events", "N": sim.N, "seed": sim.seed}

    out = {
        "N":         sim.N,
        "seed":      sim.seed,
        "n_sweeps":  len(sim.sweep_summary),
        "n_events":  len(sim.event_log),
        "Ncrit":         sim.Ncrit,
        "Ncrit_deriv":   sim.Ncrit_deriv,
        "fII_crit_meas": CANONICAL["fII_crit_meas"],
        "fII_crit_deriv":CANONICAL["fII_crit_deriv"],
    }

    out["targets"] = {
        "K3":      CANONICAL["K3_target"],
        "K6":      CANONICAL["K6_target"],
        "K7prime": CANONICAL["K7prime_target"],
        "var_m":   CANONICAL["var_m_target"],
        "K12":     CANONICAL["K12_target"],
        "bracket": CANONICAL["bracket_target"],
        "beta":    CANONICAL["beta_K11"],
    }

    out["by_regime"] = {}
    for r in [REGIME_BURST, REGIME_HYPER, REGIME_CRIT, REGIME_SUB, REGIME_QUIET]:
        events_r = [e for e in sim.event_log if e["regime"] == r]
        regime_name = REGIME_NAMES[r]
        n = len(events_r)
        reg_dict: dict[str, Any] = {"n_events": n, "regime_id": r}
        if n == 0:
            out["by_regime"][regime_name] = reg_dict
            continue

        def agg(key):
            vals = np.array([e[key] for e in events_r], dtype=float)
            vals = vals[np.isfinite(vals)]
            return {
                "mean": float(np.mean(vals)) if len(vals) else None,
                "std":  float(np.std(vals))  if len(vals) else None,
                "var":  float(np.var(vals))  if len(vals) else None,
                "n":    int(len(vals)),
            }

        for key in ["M", "H_before", "H_after", "dH", "bracket", "bracket_M",
                    "A_term", "B_term", "C_term", "K3_val", "K12_val",
                    "m_sq_less_m", "f12", "phi_var", "psi_grad", "phi_var_i",
                    "K14_F_phi2", "Sigma_inv", "concurrent_frac"]:
            reg_dict[key] = agg(key)

        tests = {}
        M_s = reg_dict["M"]
        bracket_s = reg_dict["bracket"]
        K12_s = reg_dict["K12_val"]
        K3_s = reg_dict["K3_val"]
        mm1 = reg_dict["m_sq_less_m"]

        if M_s["mean"] is not None:
            tests["K6_m_fire"] = {
                "measured": M_s["mean"],
                "target":   CANONICAL["K6_target"],
                "gap_pct":  (M_s["mean"] - CANONICAL["K6_target"]) / CANONICAL["K6_target"] * 100,
            }
            # var_m_fire: variance of M at firing events vs κ√ds/φ
            # NOTE: this tests an empirical pattern, NOT K7 (κ formula) or K7' (φ_var formula)
            tests["var_m_fire"] = {
                "measured": M_s["var"],
                "target":   CANONICAL["var_m_target"],
                "gap_pct":  ((M_s["var"] - CANONICAL["var_m_target"]) / CANONICAL["var_m_target"] * 100)
                            if M_s["var"] is not None else None,
            }
            tests["K6_algebraic_m_sq_less_m_equals_1"] = {
                "measured": mm1["mean"],
                "target":   1.0,
                "gap_pct":  (mm1["mean"] - 1.0) * 100,
            }
        if bracket_s["mean"] is not None:
            tests["bracket"] = {
                "measured": bracket_s["mean"],
                "target":   CANONICAL["bracket_target"],
                "gap_pct":  (bracket_s["mean"] - CANONICAL["bracket_target"]) / CANONICAL["bracket_target"] * 100,
            }
        if K12_s["mean"] is not None:
            tests["K12"] = {
                "measured": K12_s["mean"],
                "target":   CANONICAL["K12_target"],
                "gap_pct":  (K12_s["mean"] - CANONICAL["K12_target"]) / CANONICAL["K12_target"] * 100,
            }
        if K3_s["mean"] is not None:
            tests["K3"] = {
                "measured": K3_s["mean"],
                "target":   CANONICAL["K3_target"],
                "gap_pct":  (K3_s["mean"] - CANONICAL["K3_target"]) / CANONICAL["K3_target"] * 100,
            }
        # K14: F·φ² = 4
        K14_s = reg_dict.get("K14_F_phi2", {})
        if K14_s.get("mean") is not None:
            tests["K14_F_phi2"] = {
                "measured": K14_s["mean"],
                "target":   4.0,
                "gap_pct":  (K14_s["mean"] - 4.0) / 4.0 * 100,
            }
        # bracket with M-form (log(M) not log(1+M))
        bM_s = reg_dict.get("bracket_M", {})
        if bM_s.get("mean") is not None:
            tests["bracket_M"] = {
                "measured": bM_s["mean"],
                "target":   CANONICAL["bracket_target"],
                "gap_pct":  (bM_s["mean"] - CANONICAL["bracket_target"]) / CANONICAL["bracket_target"] * 100,
            }
        # K7prime: φ_var per event
        phi_var_ev = reg_dict.get("phi_var_i", {})
        if phi_var_ev.get("mean") is not None:
            tests["K7prime_phi_var"] = {
                "measured": phi_var_ev["mean"],
                "target":   CANONICAL["K7prime_target"],
                "gap_pct":  (phi_var_ev["mean"] - CANONICAL["K7prime_target"]) / CANONICAL["K7prime_target"] * 100,
            }

        A = reg_dict["A_term"]["mean"]
        B = reg_dict["B_term"]["mean"]
        C = reg_dict["C_term"]["mean"]
        if None not in (A, B, C):
            inv_ln2 = 1.0/np.log(2.0)
            lhs = A + C*B
            tests["factored_identity"] = {
                "A": A, "B": B, "C": C,
                "lhs": lhs, "target": inv_ln2,
                "gap_pct": (lhs - inv_ln2)/inv_ln2 * 100,
            }

        reg_dict["tests"] = tests
        out["by_regime"][regime_name] = reg_dict

    # Sweep-level d_s per regime
    for r in [REGIME_BURST, REGIME_HYPER, REGIME_CRIT, REGIME_SUB, REGIME_QUIET]:
        regime_name = REGIME_NAMES[r]
        sweeps_r = [s for s in sim.sweep_summary
                    if s["regime"] == r and s["ds"] is not None]
        if sweeps_r:
            ds_vals = [s["ds"] for s in sweeps_r]
            out["by_regime"][regime_name]["ds_mean"] = float(np.mean(ds_vals))
            out["by_regime"][regime_name]["ds_std"] = float(np.std(ds_vals))
            out["by_regime"][regime_name]["ds_n_sweeps"] = len(ds_vals)

    return out


# ============================================================================
# Output writers
# ============================================================================
def write_events_csv(sim, path):
    if not sim.event_log: return
    keys = list(sim.event_log[0].keys())
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for row in sim.event_log:
            w.writerow(row)

def write_sweeps_csv(sim, path):
    if not sim.sweep_summary: return
    keys = list(sim.sweep_summary[0].keys())
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for row in sim.sweep_summary:
            w.writerow(row)

def write_summary_json(summary, path):
    with open(path, "w") as f:
        json.dump(summary, f, indent=2, default=str)


# ============================================================================
# Pretty printer
# ============================================================================
def print_summary(summary):
    print()
    print("=" * 78)
    print(f"AUDIT V21.2 — N={summary['N']}, seed={summary['seed']}")
    print(f"  sweeps={summary['n_sweeps']}, events={summary['n_events']}")
    print(f"  Ncrit (meas) = {summary['Ncrit']}  ({summary['fII_crit_meas']})")
    print(f"  Ncrit (deriv)= {summary['Ncrit_deriv']}  ({summary['fII_crit_deriv']})")
    print("=" * 78)

    T = summary["targets"]
    print()
    print("Canonical targets:")
    print(f"  K3:    √ds      = {T['K3']:.5f}")
    print(f"  K6:    φ        = {T['K6']:.5f}")
    print(f"  K7':   φ_var    = {T['K7prime']:.5f}  [K7' Derived: 1/2-√ds/n²]")
    print(f"  var_m: κ√ds/φ   = {T['var_m']:.5f}  [M-variance pattern]")
    print(f"  K12:   π/2      = {T['K12']:.5f}")
    print(f"  β:     ds·ln2/D0= {T['beta']:.5f}")
    print(f"  bracket: κ/ln2  = {T['bracket']:.5f}")

    for rname in ["Burst", "Hyper", "Crit", "Sub", "Quiet"]:
        r = summary["by_regime"].get(rname, {})
        n_ev = r.get("n_events", 0)
        n_sw = r.get("ds_n_sweeps", 0)
        print(f"\n--- REGIME: {rname} (events={n_ev}, sweeps={n_sw})")
        marker = "  <-- GEOMETRY LOCK" if rname == "Crit" else ""
        print(marker)
        if n_ev == 0:
            print("  (no events)")
            continue

        ds_m = r.get("ds_mean")
        if ds_m is not None:
            print(f"  d_s mean = {ds_m:.4f} ± {r.get('ds_std'):.4f}")
        cf = r.get("concurrent_frac", {}).get("mean")
        if cf is not None:
            print(f"  concurrent_frac mean = {cf:.4f}")

        t = r.get("tests", {})
        for name in ["K6_m_fire", "K6_algebraic_m_sq_less_m_equals_1", "var_m_fire",
                     "K3", "K7prime_phi_var", "K12", "K14_F_phi2",
                     "bracket", "bracket_M"]:
            if name in t and t[name].get("gap_pct") is not None:
                m = t[name].get("measured")
                tgt = t[name].get("target")
                g = t[name]["gap_pct"]
                print(f"  {name:<36}: {m:.5f}  target={tgt:.5f}  gap={g:+.3f}%")

        if "factored_identity" in t:
            f = t["factored_identity"]
            print(f"  factored A+CB : A={f['A']:.4f} B={f['B']:.4f} C={f['C']:.4f}")
            print(f"                  LHS={f['lhs']:.5f}  target={f['target']:.5f}  gap={f['gap_pct']:+.3f}%")

    print("=" * 78)


# ============================================================================
# Runners
# ============================================================================
def run_single(N=500, sweeps=400, seed=42,
               output_dir="./crf_v21_2_out", verbose=True):
    os.makedirs(output_dir, exist_ok=True)
    t0 = time.time()

    if verbose:
        print(f"\n### V21.2 run: N={N}, sweeps={sweeps}, seed={seed}")
        print(f"### Ncrit_meas={int(CANONICAL['fII_crit_meas']*N)}, "
              f"Ncrit_deriv={int(CANONICAL['fII_crit_deriv']*N)}")

    sim = CRFHybridV21_2(N=N, seed=seed)
    print_every = max(1, sweeps//20)

    for s in range(sweeps):
        N_fire, ds, cf, regime = sim.sweep(s)
        if verbose and s % print_every == 0:
            ds_s = f"{ds:6.3f}" if not np.isnan(ds) else "   NaN"
            reg_name = REGIME_NAMES[regime]
            print(f"  sw {s:4d} | R={N_fire:3d} ({cf:.3f}) | ds={ds_s} | "
                  f"regime=[{reg_name:<6}] | M_max={np.max(sim.node_mass):.2f}")

    elapsed = time.time() - t0
    if verbose:
        print(f"### done {elapsed:.1f}s | events={len(sim.event_log)}")

    summary = compute_audit_summary(sim)
    summary["elapsed_sec"] = elapsed

    base = f"N{N}_seed{seed}_sw{sweeps}"
    write_events_csv(sim, os.path.join(output_dir, f"events_{base}.csv"))
    write_sweeps_csv(sim, os.path.join(output_dir, f"sweeps_{base}.csv"))
    write_summary_json(summary, os.path.join(output_dir, f"summary_{base}.json"))

    if verbose:
        print_summary(summary)
    return summary


def run_scan(N_list=None, seeds=None, sweeps_per_N=None,
             output_dir="./crf_v21_2_out"):
    if N_list is None:
        N_list = [250, 500, 1000, 2000]
    if seeds is None:
        seeds = [42, 123, 777]
    if sweeps_per_N is None:
        # Enough sweeps to get good Crit-regime stats
        # (typically Crit is early; Sub+Quiet dominate late)
        sweeps_per_N = {
            250:  500,
            500:  500,
            1000: 500,
            2000: 500,
        }

    all_summaries = []
    for N in N_list:
        sw = sweeps_per_N.get(N, 500)
        for seed in seeds:
            print("\n" + "#"*78)
            print(f"# V21.2 SCAN: N={N}, seed={seed}, sweeps={sw}")
            print("#"*78)
            try:
                summary = run_single(N=N, sweeps=sw, seed=seed,
                                     output_dir=output_dir, verbose=True)
                all_summaries.append(summary)
            except Exception as ex:
                print(f"  FAILED: {ex}")
                all_summaries.append({
                    "N": N, "seed": seed, "sweeps": sw, "error": str(ex),
                })

    cross_path = os.path.join(output_dir, "scan_summary.json")
    with open(cross_path, "w") as f:
        json.dump(all_summaries, f, indent=2, default=str)
    print(f"\n### Scan summary -> {cross_path}")
    return all_summaries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CRF Hybrid V21.2 — geometry lock edition")
    parser.add_argument("--N", type=int, default=500)
    parser.add_argument("--sweeps", type=int, default=500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=str, default="./crf_v21_2_out")
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--scan-Ns", type=str, default="250,500,1000,2000")
    parser.add_argument("--scan-seeds", type=str, default="42,123,777")

    args = parser.parse_args()
    if args.scan:
        N_list = [int(x) for x in args.scan_Ns.split(",")]
        seeds = [int(x) for x in args.scan_seeds.split(",")]
        run_scan(N_list=N_list, seeds=seeds, output_dir=args.output_dir)
    else:
        run_single(N=args.N, sweeps=args.sweeps, seed=args.seed,
                   output_dir=args.output_dir)
