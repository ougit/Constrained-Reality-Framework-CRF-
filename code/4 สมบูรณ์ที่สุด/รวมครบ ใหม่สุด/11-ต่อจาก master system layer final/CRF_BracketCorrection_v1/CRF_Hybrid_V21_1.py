"""
===============================================================================
  CRF Hybrid V21.1 — Lock-Window Edition
===============================================================================
  PURPOSE: Fix V21.0 sampling error. Canonical CRF identities (K3, K6, K7,
           K12, bracket) hold in the GEOMETRIC LOCK WINDOW where f_II ≈ f_crit,
           NOT in the fully-crystallized regime.

  FROM PROJECT MEMORY (Ougit Jarittum):
    - K6 (Golden Partition): m_firing → φ = 1.618, m(m−1) = 1 algebraically
    - K7 (Mass Variance):    Var[m_firing] = κ√ds/φ
    - Firing-bias trap:      NEVER use population average for K6, K7
    - Covariance trap:       Must compute per-event then average (IDV Paradox)
    - Finite-N noise:        0.25%–1.5% gaps are N-limited, not theory-errors
    - fII_crit:              0.147 (Ncrit=74 for N=500, from ThreePhase_v2)

  FROM CRF_GeomLock:
    - Geometric Lock requires f_II >= f_crit AND concurrent firing
    - σ_ds = ds·√(f_II(1-f_II)/N_fire)
    - N → ∞ limit: d_s locks exactly to 3

  KEY DESIGN:
    1. Track f_II = n_phase2/N per sweep
    2. Detect τ_lock (first sustained lock) and τ_saturate (f_II > 0.9)
    3. Stratify events by REGIME:
         REGIME 0: pre-lock transient      (f_II < f_crit)
         REGIME 1: early lock window        (f_crit ≤ f_II < 0.5)
         REGIME 2: broad lock window        (0.5 ≤ f_II < 0.9) 
         REGIME 3: saturated (over-crystallized) (f_II ≥ 0.9)
    4. Canonical identities should hold in REGIME 1 (early lock)
    5. Track N_concurrent per sweep (for GeomLock σ_ds prediction)
    6. Per-regime averages AND per-regime variance (for K7)

  OUTPUT ADDITIONS (beyond V21):
    - regime column in event_log
    - f_II column in sweep_summary
    - N_concurrent column in sweep_summary
    - tau_lock, tau_saturate in summary_json
    - regime-stratified identity tests

  RECOMMENDED SWEEP COUNTS (shorter than V21 — stop before full saturation):
    N=250  → 400 sweeps    (V20.3-class short run)
    N=500  → 400 sweeps    (canonical V20.3 length)
    N=1000 → 400 sweeps
    N=2000 → 400 sweeps    (larger N needs more sweeps to lock, but don't 
                            over-run)

  If identities STILL hold in regime 1 across N-scan, the bracket identity 
  is confirmed in the correct regime.

  AUTHOR: Ougit Jarittum (ORCID: 0009-0009-4451-6811)
          V21.1 recalibration: Claude (after Project Memory review)
          CC-BY-NC 4.0, April 2026
===============================================================================
"""

from __future__ import annotations
import argparse, csv, json, os, time, warnings
from typing import Any

import numpy as np

warnings.filterwarnings("ignore")

# ============================================================================
# CANONICAL CONSTANTS (from Quantity Registry v1 + Project Memory)
# ============================================================================
CANONICAL = {
    "n":              8,
    "ds":             3,
    "eps0":           0.00755,
    "alpha":          np.log(2),
    "D0":             8.0 * (1.0 - np.exp(-1.0/8.0)),
    "Kstar":          None,
    "kappa":          np.sqrt(3.0) * np.log(2.0) / 8.0,
    "phi":            (1.0 + np.sqrt(5.0)) / 2.0,
    "sqrt_ds":        np.sqrt(3.0),
    "ln_n":           np.log(8.0),
    "beta_K11":       np.log(8.0)/(8.0*(1.0 - np.exp(-1.0/8.0))),
    "bracket_target": None,
    "K12_target":     np.pi/2.0,
    "K3_target":      np.sqrt(3.0),
    "K6_target":      (1.0 + np.sqrt(5.0))/2.0,   # φ
    "K7_target":      None,   # κ√ds/φ, computed below
    "fII_crit":       0.147,
}
CANONICAL["Kstar"]          = CANONICAL["D0"]/CANONICAL["n"]
CANONICAL["bracket_target"] = CANONICAL["kappa"]/CANONICAL["alpha"]
CANONICAL["K7_target"]      = (CANONICAL["kappa"] * CANONICAL["sqrt_ds"] 
                              / CANONICAL["phi"])


# ============================================================================
# Regime boundaries (based on f_II = n_phase2/N)
# ============================================================================
REGIME_PRE   = 0   # f_II < f_crit (pre-lock, Phase I dominated)
REGIME_EARLY = 1   # f_crit ≤ f_II < 0.5 (early lock window) <-- KEY
REGIME_BROAD = 2   # 0.5 ≤ f_II < 0.9 (broad lock)
REGIME_SAT   = 3   # f_II ≥ 0.9 (saturated)
REGIME_NAMES = ["PreLock", "EarlyLock", "BroadLock", "Saturated"]


def classify_regime(f_II: float, f_crit: float = 0.147) -> int:
    if f_II < f_crit:
        return REGIME_PRE
    if f_II < 0.5:
        return REGIME_EARLY
    if f_II < 0.9:
        return REGIME_BROAD
    return REGIME_SAT


# Mass tier boundaries (same as V20.5)
TIER_YOUNG, TIER_MID, TIER_CRYST = 0, 1, 2
TIER_NAMES = ["Young", "Mid", "Cryst"]
def mass_tier(M: float) -> int:
    if M < 1.3: return TIER_YOUNG
    if M < 2.0: return TIER_MID
    return TIER_CRYST


# ============================================================================
# Simulator
# ============================================================================
class CRFHybridV21_1:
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

        self.Ncrit = max(2, int(CANONICAL["fII_crit"] * N))   # e.g. 74 for N=500

        self.P          = self._init_P()
        self.X          = self._init_X()
        self._add_spatial_bias()
        self.metric     = [np.eye(dim) for _ in range(N)]
        self.local_time = np.zeros(N)
        self.node_mass  = np.ones(N)
        self.Phi        = np.random.rand(N)*2*np.pi
        self.Psi        = np.random.randn(N)*0.1

        # Audit logs
        self.event_log: list[dict] = []
        self.sweep_summary: list[dict] = []

        # Transition timestamps
        self.tau_lock = None       # first sustained f_II >= f_crit
        self.tau_saturate = None   # first f_II >= 0.9
        self._lock_streak = 0
        self._sat_streak = 0

        self.last_fire_sweep = np.zeros(N, dtype=int)
        self.sweep_counter = 0

    # ----- init -----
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

    # ----- core dynamics (same as V20.5) -----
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

    # ----- event recording -----
    def _record_event(self, i, H_before, H_after, phi_var_i, psi_grad_i,
                      mass_before, T_inter, f_II, regime):
        M = mass_before
        dH = H_after - H_before
        kappa = self.kappa

        bracket = H_after*np.log(1.0 + M + kappa) - H_before*np.log(1.0 + M)
        A_term = H_after/(1.0 + M)
        B_term = np.log(1.0 + M)
        C_term = dH/kappa
        K3_val = 0.5*(H_after + H_before)
        K12_val = self.D0*H_before
        m_norm = M/CANONICAL["phi"]          # m/φ for K6 check
        m_sq_less_m = M*(M - 1.0)             # K6 algebraic form: should → 1
        Sigma_inv = float(np.sum(1.0/(self.P[i] + self.EPS)))
        f12 = (1.0 + phi_var_i)*(1.0 + psi_grad_i)

        self.event_log.append({
            "sweep":       int(self.sweep_counter),
            "node":        int(i),
            "tier":        int(mass_tier(M)),
            "regime":      int(regime),
            "f_II":        float(f_II),
            "M":           float(M),
            "m_norm":      float(m_norm),
            "m_sq_less_m": float(m_sq_less_m),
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

    # ----- main sweep -----
    def sweep(self, sweep_idx):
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
        Omega = self.node_mass - 1.0

        tension, threshold = self._compute_tension_threshold(KL, idx)

        # Compute f_II BEFORE firing to classify regime of this sweep
        n_phase2 = int(np.sum(self.node_mass > 1.3))
        f_II = n_phase2/self.N
        regime = classify_regime(f_II)

        # Update transition timestamps
        if f_II >= CANONICAL["fII_crit"]:
            self._lock_streak += 1
            if self.tau_lock is None and self._lock_streak >= 5:
                self.tau_lock = sweep_idx - 4
        else:
            self._lock_streak = 0

        if f_II >= 0.9:
            self._sat_streak += 1
            if self.tau_saturate is None and self._sat_streak >= 5:
                self.tau_saturate = sweep_idx - 4
        else:
            self._sat_streak = 0

        r_ev = 0
        fire_masses = []
        for i in range(self.N):
            if tension[i] > threshold[i]:
                H_before_i = float(H_P[i])
                mass_i     = float(self.node_mass[i])
                phi_var_i  = float(phi_var[i])
                psi_grad_i = float(psi_grad[i])

                self.P[i] = self._born_resolve(i, idx[i])
                self._metric_leap(i, idx[i], KL)

                T_inter = sweep_idx - self.last_fire_sweep[i]
                self.last_fire_sweep[i] = sweep_idx
                self.local_time[i] += 1
                r_ev += 1

                H_after_i = -float(np.sum(self.P[i]*np.log(self.P[i] + self.EPS)))

                self._record_event(
                    i, H_before_i, H_after_i,
                    phi_var_i, psi_grad_i,
                    mass_i, T_inter, f_II, regime
                )
                fire_masses.append(mass_i)

        if sweep_idx > 0 and sweep_idx % 10 == 0:
            self._sindy_prune()

        ds = self._estimate_ds(idx)

        # Per-sweep summary (WITH regime and f_II)
        sweep_rec = {
            "sweep":         int(sweep_idx),
            "f_II":          float(f_II),
            "regime":        int(regime),
            "N_fire":        int(r_ev),
            "N_concurrent":  int(r_ev),  # same as N_fire (events in this sweep)
            "ds":            float(ds) if not np.isnan(ds) else None,
            "n_phase2":      int(n_phase2),
            "M_pop_mean":    float(np.mean(self.node_mass)),   # population
            "M_fire_mean":   float(np.mean(fire_masses)) if fire_masses else None,
            "M_fire_var":    float(np.var(fire_masses))  if len(fire_masses)>1 else None,
            "M_max":         float(np.max(self.node_mass)),
            "H_mean":        float(np.mean(H_P)),
            "phi_var_mean":  float(np.mean(phi_var)),
            "psi_grad_mean": float(np.mean(psi_grad)),
            "F_mean":        float(np.mean((1.0 + phi_var)*(1.0 + psi_grad))),
        }
        self.sweep_summary.append(sweep_rec)

        return r_ev, ds, f_II, regime


# ============================================================================
# Regime-stratified audit summary
# ============================================================================
def compute_audit_summary(sim: CRFHybridV21_1) -> dict:
    if not sim.event_log:
        return {"error": "no events", "N": sim.N, "seed": sim.seed}

    out = {
        "N":         sim.N,
        "seed":      sim.seed,
        "n_sweeps":  len(sim.sweep_summary),
        "n_events":  len(sim.event_log),
        "tau_lock":      sim.tau_lock,
        "tau_saturate":  sim.tau_saturate,
        "Ncrit":         sim.Ncrit,
        "f_II_crit":     CANONICAL["fII_crit"],
    }

    # Canonical targets
    out["targets"] = {
        "K3_sqrt_ds":      CANONICAL["K3_target"],
        "K6_phi":          CANONICAL["K6_target"],
        "K7_var_m":        CANONICAL["K7_target"],
        "K12_pi_over_2":   CANONICAL["K12_target"],
        "bracket_kappa_ln2": CANONICAL["bracket_target"],
        "beta_K11":        CANONICAL["beta_K11"],
    }

    # Per-regime statistics
    out["by_regime"] = {}
    for r in [REGIME_PRE, REGIME_EARLY, REGIME_BROAD, REGIME_SAT]:
        events_r = [e for e in sim.event_log if e["regime"] == r]
        regime_name = REGIME_NAMES[r]
        n = len(events_r)
        out["by_regime"][regime_name] = {"n_events": n}
        if n == 0:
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

        for key in ["M", "H_before", "H_after", "dH", "bracket",
                    "A_term", "B_term", "C_term", "K3_val", "K12_val",
                    "m_sq_less_m", "f12", "phi_var", "psi_grad",
                    "Sigma_inv", "f_II"]:
            out["by_regime"][regime_name][key] = agg(key)

        # Canonical tests for this regime:
        tests = {}
        M_stats = out["by_regime"][regime_name]["M"]
        bracket_stats = out["by_regime"][regime_name]["bracket"]
        K12_stats = out["by_regime"][regime_name]["K12_val"]
        K3_stats = out["by_regime"][regime_name]["K3_val"]

        if M_stats["mean"] is not None:
            tests["K6_m_fire"] = {
                "measured": M_stats["mean"],
                "target":   CANONICAL["K6_target"],
                "gap_pct":  (M_stats["mean"] - CANONICAL["K6_target"])
                            / CANONICAL["K6_target"] * 100,
            }
            tests["K7_var_m"] = {
                "measured": M_stats["var"],
                "target":   CANONICAL["K7_target"],
                "gap_pct":  (M_stats["var"] - CANONICAL["K7_target"])
                            / CANONICAL["K7_target"] * 100
                            if M_stats["var"] is not None else None,
            }
            # K6 algebraic: m(m-1) = 1
            msqlm = out["by_regime"][regime_name]["m_sq_less_m"]["mean"]
            tests["K6_m_sq_less_m"] = {
                "measured": msqlm,
                "target":   1.0,
                "gap_pct":  (msqlm - 1.0)*100 if msqlm is not None else None,
            }
        if bracket_stats["mean"] is not None:
            tests["bracket"] = {
                "measured": bracket_stats["mean"],
                "target":   CANONICAL["bracket_target"],
                "gap_pct":  (bracket_stats["mean"] - CANONICAL["bracket_target"])
                            / CANONICAL["bracket_target"] * 100,
            }
        if K12_stats["mean"] is not None:
            tests["K12"] = {
                "measured": K12_stats["mean"],
                "target":   CANONICAL["K12_target"],
                "gap_pct":  (K12_stats["mean"] - CANONICAL["K12_target"])
                            / CANONICAL["K12_target"] * 100,
            }
        if K3_stats["mean"] is not None:
            tests["K3"] = {
                "measured": K3_stats["mean"],
                "target":   CANONICAL["K3_target"],
                "gap_pct":  (K3_stats["mean"] - CANONICAL["K3_target"])
                            / CANONICAL["K3_target"] * 100,
            }

        # Factored bracket identity in this regime
        A = out["by_regime"][regime_name]["A_term"]["mean"]
        B = out["by_regime"][regime_name]["B_term"]["mean"]
        C = out["by_regime"][regime_name]["C_term"]["mean"]
        inv_ln2 = 1.0/np.log(2.0)
        if None not in (A, B, C):
            lhs = A + C*B
            tests["factored"] = {
                "A": A, "B": B, "C": C,
                "lhs_mom": lhs,   # mean of means (product-of-means)
                "target":  inv_ln2,
                "gap_pct": (lhs - inv_ln2)/inv_ln2 * 100,
            }
        out["by_regime"][regime_name]["tests"] = tests

    # d_s in each regime (sweep-level, not event-level)
    for r in [REGIME_PRE, REGIME_EARLY, REGIME_BROAD, REGIME_SAT]:
        sweeps_r = [s for s in sim.sweep_summary
                    if s["regime"] == r and s["ds"] is not None]
        regime_name = REGIME_NAMES[r]
        if sweeps_r:
            ds_vals = [s["ds"] for s in sweeps_r]
            out["by_regime"][regime_name]["ds_mean"] = float(np.mean(ds_vals))
            out["by_regime"][regime_name]["ds_std"] = float(np.std(ds_vals))
            out["by_regime"][regime_name]["ds_n"] = len(ds_vals)
            # GeomLock prediction
            n_conc = np.mean([s["N_concurrent"] for s in sweeps_r])
            f_II_mean = np.mean([s["f_II"] for s in sweeps_r])
            out["by_regime"][regime_name]["N_concurrent"] = float(n_conc)
            out["by_regime"][regime_name]["f_II_mean"] = float(f_II_mean)
            if n_conc > 0 and 0 < f_II_mean < 1:
                sigma_pred = 3.0*np.sqrt(f_II_mean*(1-f_II_mean)/n_conc)
                out["by_regime"][regime_name]["sigma_ds_pred_GeomLock"] = float(sigma_pred)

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
    print(f"AUDIT SUMMARY (V21.1) — N={summary['N']}, seed={summary['seed']}")
    print(f"  sweeps={summary['n_sweeps']}, n_events={summary['n_events']}")
    print(f"  tau_lock={summary['tau_lock']}, tau_saturate={summary['tau_saturate']}")
    print(f"  Ncrit={summary['Ncrit']}, f_II_crit={summary['f_II_crit']}")
    print("=" * 78)

    T = summary.get("targets", {})
    print()
    print("Canonical targets (Project Memory):")
    print(f"  K3:  (H_a+H_b)/2 = √ds    = {T.get('K3_sqrt_ds'):.5f}")
    print(f"  K6:  m_fire      = φ      = {T.get('K6_phi'):.5f}")
    print(f"  K7:  Var[m_fire] = κ√ds/φ = {T.get('K7_var_m'):.5f}")
    print(f"  K12: D0·H_b      = π/2    = {T.get('K12_pi_over_2'):.5f}")
    print(f"  bracket          = κ/ln 2 = {T.get('bracket_kappa_ln2'):.5f}")

    for rname in REGIME_NAMES:
        r = summary["by_regime"].get(rname, {})
        n_ev = r.get("n_events", 0)
        print(f"\n--- REGIME: {rname} (n_events={n_ev})")
        if n_ev == 0:
            print("  (no events)")
            continue

        ds_m = r.get("ds_mean")
        ds_s = r.get("ds_std")
        ds_n = r.get("ds_n", 0)
        if ds_m is not None:
            print(f"  d_s mean = {ds_m:.4f} ± {ds_s:.4f}  (n={ds_n} sweeps)")
        fii = r.get("f_II_mean")
        nc = r.get("N_concurrent")
        sigp = r.get("sigma_ds_pred_GeomLock")
        if fii is not None:
            extra = f"  N_concurrent={nc:.1f}" if nc else ""
            extra += f"  σ_ds_pred={sigp:.3f}" if sigp else ""
            print(f"  f_II mean = {fii:.4f}{extra}")

        t = r.get("tests", {})
        def fmt(test, name):
            if name in t and t[name].get("gap_pct") is not None:
                return (f"  {name:<14}: {t[name]['measured']:.5f}  "
                        f"target={t[name]['target']:.5f}  "
                        f"gap={t[name]['gap_pct']:+.3f}%")
            return None
        for n in ["K6_m_fire", "K6_m_sq_less_m", "K7_var_m",
                  "K3", "K12", "bracket"]:
            s = fmt(t, n)
            if s: print(s)

        if "factored" in t:
            f = t["factored"]
            print(f"  factored identity (A + C·B = 1/ln 2):")
            print(f"    A={f['A']:.4f}  B={f['B']:.4f}  C={f['C']:.4f}")
            print(f"    LHS={f['lhs_mom']:.5f}  target={f['target']:.5f}  "
                  f"gap={f['gap_pct']:+.3f}%")

    print("=" * 78)


# ============================================================================
# Single-run driver
# ============================================================================
def run_single(N=500, sweeps=400, seed=42,
               output_dir="./crf_v21_1_out", verbose=True):
    os.makedirs(output_dir, exist_ok=True)
    t0 = time.time()

    if verbose:
        print(f"\n### V21.1 run: N={N}, sweeps={sweeps}, seed={seed}")
        print(f"### Ncrit={int(CANONICAL['fII_crit']*N)}, "
              f"f_II_crit={CANONICAL['fII_crit']}")

    sim = CRFHybridV21_1(N=N, seed=seed)
    print_every = max(1, sweeps//20)

    for s in range(sweeps):
        r_ev, ds, f_II, regime = sim.sweep(s)
        if verbose and s % print_every == 0:
            ds_s = f"{ds:6.3f}" if not np.isnan(ds) else "   NaN"
            reg = REGIME_NAMES[regime][:4]
            print(f"  sw {s:4d} | R={r_ev:3d} | ds={ds_s} | "
                  f"f_II={f_II:.3f} [{reg}] | M_max={np.max(sim.node_mass):.2f}")

    elapsed = time.time() - t0
    if verbose:
        print(f"### done in {elapsed:.1f}s | tau_lock={sim.tau_lock} "
              f"tau_sat={sim.tau_saturate} | events={len(sim.event_log)}")

    summary = compute_audit_summary(sim)
    summary["elapsed_sec"] = elapsed
    summary["sweeps_requested"] = sweeps

    base = f"N{N}_seed{seed}_sw{sweeps}"
    write_events_csv(sim, os.path.join(output_dir, f"events_{base}.csv"))
    write_sweeps_csv(sim, os.path.join(output_dir, f"sweeps_{base}.csv"))
    write_summary_json(summary, os.path.join(output_dir, f"summary_{base}.json"))

    if verbose:
        print_summary(summary)
    return summary


def run_scan(N_list=None, seeds=None, sweeps_per_N=None,
             output_dir="./crf_v21_1_out"):
    if N_list is None:
        N_list = [250, 500, 1000, 2000]
    if seeds is None:
        seeds = [42, 123, 777]
    if sweeps_per_N is None:
        # SHORTER runs — catch the lock window, not over-crystallize
        sweeps_per_N = {
            250:  400,
            500:  400,
            1000: 400,
            2000: 400,
        }

    all_summaries = []
    for N in N_list:
        sw = sweeps_per_N.get(N, 400)
        for seed in seeds:
            print("\n" + "#"*78)
            print(f"# V21.1 SCAN: N={N}, seed={seed}, sweeps={sw}")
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


# ============================================================================
# CLI
# ============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CRF Hybrid V21.1 — lock-window edition")
    parser.add_argument("--N", type=int, default=500)
    parser.add_argument("--sweeps", type=int, default=400)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=str, default="./crf_v21_1_out")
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
