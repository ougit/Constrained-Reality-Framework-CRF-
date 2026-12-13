"""
===============================================================================
  CRF Hybrid V21.4 — Charge Tracker Extension (TASK-ZC02 of Z2 Closure Path v1)
===============================================================================
  Implements DEF-ZC01 of CRF_Z2_Closure_Path_v1.tex.

  Tracks the Z₁₅-charge pair (Q_3, Q_5) and barami quantity B per node,
  per sweep, in accordance with PROP-Z201 of CRF_Z2_Paper_v1_1.tex.

  Three observables computed:
    O_1: ∑_cycle ΔQ_a (mod a)        — Spontaneous-mode conservation residue
    O_2: I(Q_3; Q_5)                 — Mutual information (Dynamic CRT test)
    O_3: B(t) − #{nibbedha events}   — Barami-lift consistency check

  Two MI flavours:
    MI_temporal: per-node, across-sweep (Lagrangian-level test of CONJ-Z201)
    MI_spatial:  per-sweep, across-node (lattice correlation diagnostic)

  Charge dynamics:
    • Spontaneous mode (default): every V21.3 fire is a Noether-respecting
      event. Charges (Q_3, Q_5) DO NOT update. ΔQ_a = 0.
      This is the cleanest empirical test of CONJ-Z201: conservation between
      Agentive events should hold trivially.
    • Agentive mode: when triggered explicitly via the choice policy, the
      χ-map (DEF-Z205 of Z2 v1.1) is applied:
        hāna     → ΔQ_3 = -1, ΔQ_5 = 0
        ṭhiti    → ΔQ_3 =  0, ΔQ_5 = 0
        visesa   → ΔQ_3 = +1, ΔQ_5 = 0
        nibbedha → ΔQ_3 =  0, ΔQ_5 = +1   (and B += 1 in universal cover)

  Choice policy (interface):
    • Default: deterministic scripted sequence (reproducibility-first).
    • Optional: random-with-declared-probabilities.

  Σ-tracking:
    • Per-node integrated stress accumulator. Rises when the node's
      tension exceeds threshold but does NOT fire (latent burden).
    • When Σ_i > Σ_crit, the node is eligible for an Agentive event in
      the next sweep (subject to the active policy).

  Limits (per Z2 Closure Path §5.4, "What T-Sim Cannot Test"):
    • Cannot probe the Agentive-mode jump rule itself (the rule is enacted
      by the simulator, not derived from physical state).
    • Cannot derive that no FEP objective produces the four-way decision.
    • Provides empirical evidence for Spontaneous conservation and
      cross-coupling detection only.

  Governance:
    • CUIP v1.1 (no Silent Override; all design choices declared).
    • CRF Style Guide v3.2 inapplicable (this is code, not a paper).
    • Gauge: T-canonical (d_s = 3 exact). Charges Q_3, Q_5 are
      integer-valued mod 3 and mod 5 respectively.
    • CRF-Specific Lock: NOT modified. V21.3 base class behavior is
      preserved exactly; charge tracking is a strictly additive overlay.

  Builds on:
    • CRF_Hybrid_V21_3.py (V21.3 base class, unmodified)
    • CRF_Z2_Paper_v1_1.tex (PROP-Z201, DEF-Z204, DEF-Z205, DEF-Z206)
    • CRF_Z2_Closure_Path_v1.tex (DEF-ZC01, EQ-ZC02, EQ-ZC03, EQ-ZC04)
===============================================================================
"""

from __future__ import annotations
import json
import os
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Optional

import numpy as np

# Import V21.3 base — preserves all canonical constants, sweep logic, etc.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from V21_3 import (
    CRFHybridV21_3, CANONICAL, ACT_NAMES, MAT_NAMES,
    ACT_CRIT, MAT_MATURE,
)


# ============================================================================
# CHOICE SET (DEF-MB03 of CRF_Mind_Barami_Companion_v1.tex; DEF-Z205 of
# CRF_Z2_Paper_v1_1.tex)
# ============================================================================
HANA, THITI, VISESA, NIBBEDHA = "hana", "thiti", "visesa", "nibbedha"
CHOICES_C4 = (HANA, THITI, VISESA, NIBBEDHA)

# χ-map: choice → (ΔQ_3 mod 3, ΔQ_5 mod 5).
# Per DEF-Z205 of Z2 v1.1: nibbedha is the canonical generator of Z_5;
# all others act trivially on Z_5. Three of four act non-trivially on Z_3.
CHI_MAP: dict[str, tuple[int, int]] = {
    HANA:     (-1, 0),
    THITI:    ( 0, 0),
    VISESA:   (+1, 0),
    NIBBEDHA: ( 0, +1),
}


# ============================================================================
# Σ-CONSTRAINT THRESHOLD
# ============================================================================
# Σ_crit chosen as same numerical scale as δ-event threshold of V21.3
# (i.e., when latent stress accumulated equals one V21.3 firing's worth
# of un-resolved tension).  Default = 1.0 in tension units.
SIGMA_CRIT_DEFAULT = 1.0


# ============================================================================
# CHOICE POLICIES
# ============================================================================
@dataclass
class ScriptedPolicy:
    """Deterministic scripted choice sequence (default; reproducibility-first).
    
    The policy is a list of (sweep, node_id, choice) triples; the simulator
    fires an Agentive event for the listed (sweep, node) pair with the listed
    choice, regardless of Σ-state. If sweep is reached without a scripted
    event for the eligible node, no Agentive event fires.
    
    This is the canonical "we enact CLM-Z202, we do not test it" mode.
    """
    schedule: list[tuple[int, int, str]] = field(default_factory=list)

    def get_choice(self, sweep: int, node: int,
                   sigma: np.ndarray, sigma_crit: float) -> Optional[str]:
        for s, n, c in self.schedule:
            if s == sweep and n == node:
                if c not in CHI_MAP:
                    raise ValueError(f"Unknown choice '{c}' at sweep={s} node={n}; "
                                     f"must be one of {CHOICES_C4}")
                return c
        return None


@dataclass
class RandomPolicy:
    """Random-with-declared-probabilities Agentive policy.
    
    Triggered when σ_i > σ_crit. Choice drawn from CHOICES_C4 with
    declared probabilities. Defaults are uniform (1/4 each) but the
    user MUST declare them — uniform is not "no policy", it is a policy.
    """
    p_hana:     float = 0.25
    p_thiti:    float = 0.25
    p_visesa:   float = 0.25
    p_nibbedha: float = 0.25
    rng_seed:   int   = 42

    def __post_init__(self):
        s = self.p_hana + self.p_thiti + self.p_visesa + self.p_nibbedha
        if abs(s - 1.0) > 1e-9:
            raise ValueError(f"RandomPolicy probabilities must sum to 1.0; got {s}")
        self._rng = np.random.default_rng(self.rng_seed)

    def get_choice(self, sweep: int, node: int,
                   sigma: np.ndarray, sigma_crit: float) -> Optional[str]:
        if sigma[node] <= sigma_crit:
            return None
        u = self._rng.random()
        cum = self.p_hana
        if u < cum: return HANA
        cum += self.p_thiti
        if u < cum: return THITI
        cum += self.p_visesa
        if u < cum: return VISESA
        return NIBBEDHA


# ============================================================================
# CRFHybridV21_4 — V21.3 + Charge Tracking
# ============================================================================
class CRFHybridV21_4(CRFHybridV21_3):
    """V21.3 base + (Q_3, Q_5, B) per-node tracking and three-observable suite.
    
    Inherits all V21.3 dynamics unchanged. Adds:
        self.Q3, self.Q5  — per-node charge state (mod 3, mod 5)
        self.B            — per-node barami (universal cover Z_≥0)
        self.Sigma        — per-node integrated stress accumulator
        self.charge_log   — per-sweep snapshot of (Q3, Q5, B) for each node
        self.agentive_log — every Agentive δ-event with (sweep, node, choice)
    """

    def __init__(self,
                 N: int = 500,
                 dim: int = 8,
                 k: int = 20,
                 seed: int = 42,
                 hb_perturb_interval: int = 0,
                 hb_perturb_delta: float = 0.05,
                 # Z2 charge tracker arguments:
                 policy: Optional[Any] = None,
                 sigma_crit: float = SIGMA_CRIT_DEFAULT,
                 sigma_decay: float = 0.0,
                 record_full_trajectory: bool = True):
        """
        Parameters
        ----------
        policy : ScriptedPolicy or RandomPolicy or None
            Choice policy for Agentive events. None = no Agentive events
            ever fire (Spontaneous-only run; cleanest CONJ-Z201 test).
        sigma_crit : float
            Σ-constraint threshold for Agentive eligibility (RandomPolicy only).
        sigma_decay : float
            Per-sweep decay applied to Σ accumulator. 0 = no decay (latent
            burden is permanent). Small positive value models gradual relief.
        record_full_trajectory : bool
            If True, record (Q3, Q5, B) for every node at every sweep
            (memory ~ N × max_sweeps × 3 ints).  Default True; set False
            for very long runs.
        """
        super().__init__(N=N, dim=dim, k=k, seed=seed,
                         hb_perturb_interval=hb_perturb_interval,
                         hb_perturb_delta=hb_perturb_delta)

        # ── Charge state (per-node) ───────────────────────────────────
        self.Q3 = np.zeros(self.N, dtype=np.int8)   # mod 3
        self.Q5 = np.zeros(self.N, dtype=np.int8)   # mod 5
        self.B  = np.zeros(self.N, dtype=np.int64)  # universal cover

        # ── Σ-constraint accumulator ──────────────────────────────────
        self.Sigma = np.zeros(self.N, dtype=np.float64)
        self.sigma_crit  = float(sigma_crit)
        self.sigma_decay = float(sigma_decay)

        # ── Choice policy ─────────────────────────────────────────────
        self.policy = policy   # may be None (Spontaneous-only mode)

        # ── Logs ──────────────────────────────────────────────────────
        self.charge_log:    list[dict] = []   # per-sweep snapshot
        self.agentive_log:  list[dict] = []   # every Agentive event
        self.record_full = bool(record_full_trajectory)

        # ── Trajectory arrays (for temporal MI; allocated lazily) ─────
        # Shape (max_sweeps_seen, N) for each charge.
        self._traj_Q3:   list[np.ndarray] = []
        self._traj_Q5:   list[np.ndarray] = []
        self._traj_B:    list[np.ndarray] = []

    # ────────────────────────────────────────────────
    # Override sweep() — adds charge-tracking AFTER V21.3 sweep completes
    # ────────────────────────────────────────────────
    def sweep(self, sweep_idx: int):
        # Run base V21.3 sweep — Q-charges DO NOT enter V21.3 dynamics
        # (CRF-Specific Lock preserved).
        result = super().sweep(sweep_idx)
        N_fire, ds, concurrent_frac, act_regime, mat_regime = result

        # Identify which nodes fired this sweep (from event_log tail)
        fires_this_sweep = {ev["node"] for ev in self.event_log
                            if ev["sweep"] == sweep_idx}

        # ── Σ-accumulator update ──────────────────────────────────────
        # For each node that did NOT fire despite eligibility (tension
        # near threshold), accumulate latent burden.
        # Approximate proxy: use cumulative Phase-2 mass excess as Σ proxy
        # (this is one of several reasonable choices declared in DEF-ZC01).
        mass_excess = np.maximum(self.node_mass - 1.0, 0.0)
        self.Sigma += mass_excess
        if self.sigma_decay > 0.0:
            self.Sigma *= (1.0 - self.sigma_decay)

        # ── Apply Agentive events from policy ─────────────────────────
        n_agentive = 0
        if self.policy is not None:
            for i in range(self.N):
                choice = self.policy.get_choice(sweep_idx, i,
                                                 self.Sigma, self.sigma_crit)
                if choice is None:
                    continue
                self._apply_agentive_event(sweep_idx, i, choice,
                                            act_regime, mat_regime)
                n_agentive += 1

        # ── Snapshot charges this sweep ───────────────────────────────
        if self.record_full:
            self._traj_Q3.append(self.Q3.copy())
            self._traj_Q5.append(self.Q5.copy())
            self._traj_B.append(self.B.copy())

        # Per-sweep summary
        self.charge_log.append({
            "sweep":         int(sweep_idx),
            "N_fire":        int(N_fire),
            "n_agentive":    int(n_agentive),
            "Q3_sum":        int(self.Q3.sum() % 3),
            "Q5_sum":        int(self.Q5.sum() % 5),
            "B_total":       int(self.B.sum()),
            "B_max":         int(self.B.max()),
            "Sigma_max":     float(self.Sigma.max()),
            "Sigma_mean":    float(self.Sigma.mean()),
            "n_eligible":    int((self.Sigma > self.sigma_crit).sum()),
        })

        return result

    # ────────────────────────────────────────────────
    # Apply χ at one Agentive event
    # ────────────────────────────────────────────────
    def _apply_agentive_event(self, sweep_idx: int, node_i: int,
                               choice: str,
                               act_regime: int, mat_regime: int):
        if choice not in CHI_MAP:
            raise ValueError(f"Invalid choice {choice!r}; must be one of {CHOICES_C4}")

        dQ3, dQ5 = CHI_MAP[choice]

        # Apply χ in modular arithmetic
        old_Q3 = int(self.Q3[node_i])
        old_Q5 = int(self.Q5[node_i])
        old_B  = int(self.B[node_i])

        new_Q3 = (old_Q3 + dQ3) % 3
        new_Q5 = (old_Q5 + dQ5) % 5
        # Barami: lift to universal cover. Per DEF-Z206 of Z2 v1.1,
        # χ̃_5(nibbedha) = +1, all others = 0.
        new_B  = old_B + (1 if choice == NIBBEDHA else 0)

        self.Q3[node_i] = new_Q3
        self.Q5[node_i] = new_Q5
        self.B[node_i]  = new_B

        # Reset Σ for this node — the latent burden was discharged
        old_sigma = float(self.Sigma[node_i])
        self.Sigma[node_i] = 0.0

        self.agentive_log.append({
            "sweep":    int(sweep_idx),
            "node":     int(node_i),
            "choice":   choice,
            "act_name": ACT_NAMES[act_regime],
            "mat_name": MAT_NAMES[mat_regime],
            "Q3_before": old_Q3, "Q3_after": new_Q3,
            "Q5_before": old_Q5, "Q5_after": new_Q5,
            "B_before":  old_B,  "B_after":  new_B,
            "dQ3":     int(dQ3),
            "dQ5":     int(dQ5),
            "Sigma_at_event": old_sigma,
        })


# ============================================================================
# THREE OBSERVABLES (EQ-ZC02, EQ-ZC03, EQ-ZC04 of CRF_Z2_Closure_Path_v1.tex)
# ============================================================================
def observable_O1(sim: CRFHybridV21_4) -> dict:
    """O_1 = ∑_cycle ΔQ_a (mod a) over inter-Agentive-event windows.
    
    Returns the maximum residual deviation from 0 (mod a) for each charge,
    over all closed Spontaneous-mode windows. PROP-Z201 predicts ≡ 0.
    
    Window convention: a window is the open-closed interval (s_event, s_next_event],
    BUT we examine sweeps strictly between events — i.e., post-event-jump
    state through pre-next-event state, EXCLUDING the next event sweep
    itself (where the next jump occurs).
    """
    if not sim._traj_Q3:
        return {"O1_Q3_max_residue": None, "O1_Q5_max_residue": None,
                "n_windows": 0, "note": "no trajectory recorded"}

    # Build event-time set per node from agentive_log
    agentive_by_node: dict[int, list[int]] = {}
    for ev in sim.agentive_log:
        agentive_by_node.setdefault(ev["node"], []).append(ev["sweep"])

    Q3_traj = np.array(sim._traj_Q3)   # shape (n_sweeps, N)
    Q5_traj = np.array(sim._traj_Q5)
    n_sw, N = Q3_traj.shape

    Q3_max_res = 0
    Q5_max_res = 0
    n_windows  = 0

    for i in range(N):
        events = sorted(agentive_by_node.get(i, []))
        # Window 0: sweeps [0, first_event - 1] (before first event; pure
        # Spontaneous, charges should be at initial value 0)
        # Window k (k≥1): sweeps [event_{k-1}, event_k - 1]
        #                  (post-jump state through pre-next-jump state)
        # Final window: sweeps [last_event, n_sw - 1] (post-last-jump tail)
        boundaries = []
        if not events:
            boundaries = [(0, n_sw - 1)]
        else:
            # Pre-first window
            if events[0] > 0:
                boundaries.append((0, events[0] - 1))
            # Between events: from event_k (post-jump) through event_{k+1}-1
            for k in range(len(events)):
                start = events[k]
                end = events[k + 1] - 1 if k + 1 < len(events) else n_sw - 1
                if end >= start:
                    boundaries.append((start, end))

        for (lo, hi) in boundaries:
            if hi <= lo:
                continue   # zero-or-one-sweep window has no inter-sweep change
            seg_Q3 = Q3_traj[lo:hi + 1, i]
            seg_Q5 = Q5_traj[lo:hi + 1, i]
            # Conservation: Q must be CONSTANT inside the window.
            # Residue = max - min (in modular distance, not arithmetic).
            r3 = int(seg_Q3.max() - seg_Q3.min())
            r5 = int(seg_Q5.max() - seg_Q5.min())
            Q3_max_res = max(Q3_max_res, r3)
            Q5_max_res = max(Q5_max_res, r5)
            n_windows += 1

    return {
        "O1_Q3_max_residue": int(Q3_max_res),
        "O1_Q5_max_residue": int(Q5_max_res),
        "n_windows": int(n_windows),
        "spontaneous_conservation_holds": (Q3_max_res == 0 and Q5_max_res == 0),
    }


def _mutual_information_2d(samples_a: np.ndarray, samples_b: np.ndarray,
                           n_a: int, n_b: int,
                           miller_madow: bool = True) -> float:
    """Compute I(A; B) for two discrete random variables with known supports.
    
    Uses plug-in estimator with optional Miller-Madow bias correction.
    """
    samples_a = np.asarray(samples_a, dtype=np.int64).ravel()
    samples_b = np.asarray(samples_b, dtype=np.int64).ravel()
    if samples_a.size != samples_b.size:
        raise ValueError("MI: sample arrays must have equal length")
    n_total = samples_a.size
    if n_total < 2:
        return 0.0

    joint = np.zeros((n_a, n_b), dtype=np.float64)
    for a, b in zip(samples_a, samples_b):
        joint[a % n_a, b % n_b] += 1.0
    joint /= n_total

    p_a = joint.sum(axis=1)
    p_b = joint.sum(axis=0)

    mi = 0.0
    for i in range(n_a):
        if p_a[i] <= 0:
            continue
        for j in range(n_b):
            if p_b[j] <= 0 or joint[i, j] <= 0:
                continue
            mi += joint[i, j] * np.log2(joint[i, j] / (p_a[i] * p_b[j]))

    if miller_madow:
        # MM correction: -(K - 1) / (2 * N * ln2) where K = #non-empty cells
        K = int(np.count_nonzero(joint > 1e-12))
        K_a = int(np.count_nonzero(p_a > 1e-12))
        K_b = int(np.count_nonzero(p_b > 1e-12))
        mm = (K - K_a - K_b + 1) / (2.0 * n_total * np.log(2.0))
        mi += mm

    return float(max(mi, 0.0))   # MI is non-negative; clip numerical noise


def observable_O2(sim: CRFHybridV21_4) -> dict:
    """O_2 = MI(Q_3; Q_5).
    
    IMPORTANT INTERPRETIVE CAVEAT (per CRF_Z2_Closure_Path_v1 §5.4):
    -------------------------------------------------------------
    In this simulator, MI(Q_3; Q_5) measures the joint distribution
    induced by the *choice policy* applied to the χ-map, NOT the
    Lagrangian dynamics. Specifically:
    
      • Spontaneous-only run (policy=None): MI = 0 trivially (charges
        never change, joint = product of point masses at 0).
      • Scripted policy: MI reflects the correlation structure of the
        chosen schedule (which nodes get which choices when), not the
        physics.
      • Random policy with declared independent uniform draws over
        C_4: MI on a single node ~ MI of (χ_3(c), χ_5(c)) where
        c ~ Uniform(C_4). This measures the χ-map's intrinsic asymmetry,
        NOT cross-coupling in the Lagrangian.
    
    What MI here CAN diagnose:
      • Implementation bugs (e.g. χ-map miswiring would shift the
        baseline MI of a given policy).
      • χ-map asymmetry: under uniform random C_4, MI > 0 reflects
        the body-mind asymmetry encoded in DEF-Z205 (CLM-Z205 of Z2 v1.1).
    
    What MI here CANNOT diagnose:
      • Whether L_2 factorizes as L_2^(3) + L_2^(5) (CONJ-Z201).
        That requires inspecting the action, not the simulator output.
    
    Three flavours computed:
      MI_temporal: per-node, across-sweep
      MI_spatial:  per-sweep, across-node
      MI_pooled:   over all (node, sweep) samples
    
    The "dynamic_crt_supported" flag is a HEURISTIC — it warns when MI
    is unusually high relative to the χ-map baseline. It does NOT
    constitute a proof of Dynamic CRT.
    """
    if not sim._traj_Q3:
        return {"O2_MI_temporal": None, "O2_MI_spatial": None,
                "O2_MI_pooled": None, "note": "no trajectory recorded"}

    Q3_traj = np.array(sim._traj_Q3)   # shape (n_sweeps, N)
    Q5_traj = np.array(sim._traj_Q5)
    n_sw, N = Q3_traj.shape

    # MI_temporal: average per-node MI across sweep dimension
    mi_temp_per_node = []
    for i in range(N):
        seg_Q3 = Q3_traj[:, i]
        seg_Q5 = Q5_traj[:, i]
        if len(np.unique(seg_Q3)) < 2 and len(np.unique(seg_Q5)) < 2:
            continue   # degenerate: no info either way
        mi_i = _mutual_information_2d(seg_Q3, seg_Q5, 3, 5)
        mi_temp_per_node.append(mi_i)
    mi_temporal = float(np.mean(mi_temp_per_node)) if mi_temp_per_node else 0.0

    # MI_spatial: per-sweep MI across node dimension, averaged over sweeps
    mi_spat_per_sweep = []
    for s in range(n_sw):
        snap_Q3 = Q3_traj[s, :]
        snap_Q5 = Q5_traj[s, :]
        if len(np.unique(snap_Q3)) < 2 and len(np.unique(snap_Q5)) < 2:
            continue
        mi_s = _mutual_information_2d(snap_Q3, snap_Q5, 3, 5)
        mi_spat_per_sweep.append(mi_s)
    mi_spatial = float(np.mean(mi_spat_per_sweep)) if mi_spat_per_sweep else 0.0

    # MI_pooled: all samples flattened
    mi_pooled = _mutual_information_2d(Q3_traj.ravel(), Q5_traj.ravel(), 3, 5)

    # χ-map intrinsic MI baseline (uniform-policy expectation):
    # Under uniform C_4 draws, after one event each:
    #   χ_3 distribution: -1 (1/4), 0 (2/4), +1 (1/4)
    #   χ_5 distribution:  0 (3/4), +1 (1/4)
    # MI(χ_3; χ_5) over single-event marginals:
    chi_baseline = _chi_map_intrinsic_mi()

    return {
        "O2_MI_temporal":     mi_temporal,
        "O2_MI_spatial":      mi_spatial,
        "O2_MI_pooled":       float(mi_pooled),
        "n_temporal_samples": len(mi_temp_per_node),
        "n_spatial_samples":  len(mi_spat_per_sweep),
        "log2_15_max":        float(np.log2(15.0)),
        "chi_map_baseline_uniform": chi_baseline,
        "dynamic_crt_supported": (
            "INDETERMINATE — MI here is policy-driven, not "
            "Lagrangian-driven. See observable_O2 docstring."
        ),
    }


def _chi_map_intrinsic_mi() -> float:
    """Compute MI(χ_3(c); χ_5(c)) under c ~ Uniform(C_4).
    
    This is the baseline MI an uncorrelated uniform policy will produce
    after a single event per node.
    """
    chi3_dist = np.zeros(3, dtype=float)
    chi5_dist = np.zeros(5, dtype=float)
    joint = np.zeros((3, 5), dtype=float)
    for c in CHOICES_C4:
        d3, d5 = CHI_MAP[c]
        i3 = d3 % 3
        i5 = d5 % 5
        joint[i3, i5] += 0.25
        chi3_dist[i3] += 0.25
        chi5_dist[i5] += 0.25
    mi = 0.0
    for i in range(3):
        for j in range(5):
            if joint[i, j] > 0 and chi3_dist[i] > 0 and chi5_dist[j] > 0:
                mi += joint[i, j] * np.log2(
                    joint[i, j] / (chi3_dist[i] * chi5_dist[j])
                )
    return float(mi)


def observable_O3(sim: CRFHybridV21_4) -> dict:
    """O_3 = B(t) − #{nibbedha events at s ≤ t}.
    
    Per DEF-Z206 of Z2 v1.1, B is the cumulative count of nibbedha choices
    at each node. This observable is identically 0 by definition; it serves
    as an implementation consistency check (guard against accumulator bugs).
    """
    if not sim._traj_B:
        return {"O3_max_deviation": None, "B_consistency_holds": None,
                "note": "no trajectory recorded"}

    B_traj = np.array(sim._traj_B)   # shape (n_sweeps, N)
    n_sw, N = B_traj.shape

    # For each node, count nibbedha events from agentive_log up to each sweep
    nibbedha_count = np.zeros((n_sw, N), dtype=np.int64)
    nibbedha_events_by_node: dict[int, list[int]] = {}
    for ev in sim.agentive_log:
        if ev["choice"] == NIBBEDHA:
            nibbedha_events_by_node.setdefault(ev["node"], []).append(ev["sweep"])

    for i in range(N):
        events = sorted(nibbedha_events_by_node.get(i, []))
        for s in range(n_sw):
            nibbedha_count[s, i] = sum(1 for e in events if e <= s)

    deviation = B_traj - nibbedha_count
    max_dev   = int(np.max(np.abs(deviation)))
    return {
        "O3_max_deviation":     max_dev,
        "B_consistency_holds":  (max_dev == 0),
        "total_nibbedha_events": sum(len(v) for v in nibbedha_events_by_node.values()),
    }


# ============================================================================
# AUDIT REPORT
# ============================================================================
def chargetracker_audit(sim: CRFHybridV21_4) -> dict:
    """Compile the full Z2 charge-tracker audit for one run."""
    return {
        "run_summary": {
            "N":                 sim.N,
            "n_sweeps":          sim.sweep_counter + 1,
            "policy":            type(sim.policy).__name__ if sim.policy else "None",
            "n_agentive_events": len(sim.agentive_log),
            "n_fires_total":     len(sim.event_log),
            "Q3_total_mod3":     int(sim.Q3.sum() % 3),
            "Q5_total_mod5":     int(sim.Q5.sum() % 5),
            "B_total":           int(sim.B.sum()),
            "B_max":             int(sim.B.max()),
        },
        "O1": observable_O1(sim),
        "O2": observable_O2(sim),
        "O3": observable_O3(sim),
        "agentive_breakdown": _agentive_breakdown(sim),
    }


def _agentive_breakdown(sim: CRFHybridV21_4) -> dict:
    counts = {c: 0 for c in CHOICES_C4}
    for ev in sim.agentive_log:
        counts[ev["choice"]] += 1
    return {"by_choice": counts, "total": len(sim.agentive_log)}


def print_audit(audit: dict):
    print("\n" + "═" * 76)
    print("  CRF V21.4 ChargeTracker — Audit Report")
    print("═" * 76)

    rs = audit["run_summary"]
    print(f"\n  Run summary:")
    print(f"    N = {rs['N']}, sweeps = {rs['n_sweeps']}")
    print(f"    Policy: {rs['policy']}")
    print(f"    V21.3 fires (Spontaneous): {rs['n_fires_total']}")
    print(f"    Agentive δ-events:         {rs['n_agentive_events']}")
    print(f"    Charge totals: Q3={rs['Q3_total_mod3']} (mod 3), "
          f"Q5={rs['Q5_total_mod5']} (mod 5), B={rs['B_total']} "
          f"(max per node {rs['B_max']})")

    if rs["n_agentive_events"] > 0:
        ab = audit["agentive_breakdown"]["by_choice"]
        print(f"    Agentive by choice: hāna={ab[HANA]}, ṭhiti={ab[THITI]}, "
              f"visesa={ab[VISESA]}, nibbedha={ab[NIBBEDHA]}")

    o1 = audit["O1"]
    print(f"\n  O_1 — Spontaneous conservation residue (PROP-Z201):")
    print(f"    Inter-event windows examined: {o1.get('n_windows', 0)}")
    print(f"    max ΔQ_3 deviation (mod 3):   {o1.get('O1_Q3_max_residue')}")
    print(f"    max ΔQ_5 deviation (mod 5):   {o1.get('O1_Q5_max_residue')}")
    holds = o1.get("spontaneous_conservation_holds")
    flag  = "✅ PASS" if holds else "❌ FAIL"
    print(f"    Conservation holds: {flag}")

    o2 = audit["O2"]
    print(f"\n  O_2 — Charge mutual information I(Q_3; Q_5):")
    print(f"    INTERPRETIVE NOTE: MI here measures χ-map application")
    print(f"    induced by the choice policy, NOT Lagrangian dynamics.")
    print(f"    See observable_O2 docstring for full caveat.")
    if o2.get("O2_MI_temporal") is not None:
        print(f"    MI_temporal (per-node, across sweep): "
              f"{o2['O2_MI_temporal']:.6f} bits")
    if o2.get("O2_MI_spatial") is not None:
        print(f"    MI_spatial  (per-sweep, across node): "
              f"{o2['O2_MI_spatial']:.6f} bits")
    if o2.get("O2_MI_pooled") is not None:
        print(f"    MI_pooled   (all samples):            "
              f"{o2['O2_MI_pooled']:.6f} bits")
    if o2.get("chi_map_baseline_uniform") is not None:
        print(f"    χ-map intrinsic MI (uniform C_4):     "
              f"{o2['chi_map_baseline_uniform']:.6f} bits")
    print(f"    Theoretical max log2(15) = {np.log2(15):.4f} bits")
    print(f"    Dynamic CRT status from O_2: "
          f"{o2.get('dynamic_crt_supported', 'N/A')}")

    o3 = audit["O3"]
    print(f"\n  O_3 — Barami-lift consistency:")
    print(f"    max |B − #nibbedha|: {o3.get('O3_max_deviation')}")
    holds = o3.get("B_consistency_holds")
    if holds is not None:
        flag = "✅ PASS" if holds else "❌ FAIL (implementation bug)"
        print(f"    B-lift identity:  {flag}")

    print("\n" + "═" * 76)


# ============================================================================
# JSON / CSV writers
# ============================================================================
def write_charge_log_json(sim: CRFHybridV21_4, path: str):
    out = {
        "charge_log":    sim.charge_log,
        "agentive_log":  sim.agentive_log,
        "final_state": {
            "Q3": sim.Q3.tolist(),
            "Q5": sim.Q5.tolist(),
            "B":  sim.B.tolist(),
            "Sigma": sim.Sigma.tolist(),
        },
    }
    with open(path, "w") as f:
        json.dump(out, f, indent=2, default=str)


def write_audit_json(audit: dict, path: str):
    with open(path, "w") as f:
        json.dump(audit, f, indent=2, default=str)


# ============================================================================
# DEMO RUNNERS
# ============================================================================
def demo_spontaneous_only(N: int = 200, sweeps: int = 100, seed: int = 42):
    """Spontaneous-mode-only run: no Agentive events. PROP-Z201 predicts
    Q_3 and Q_5 stay at 0 throughout (initial values), MI = 0 trivially.
    
    This is the baseline integrity check: charge tracking must not introduce
    artifacts in the Spontaneous-only regime.
    """
    print(f"\n→ Running Spontaneous-only demo (N={N}, sweeps={sweeps}, seed={seed})")
    sim = CRFHybridV21_4(N=N, seed=seed, policy=None)
    sim.run(max_sweeps=sweeps, verbose=False)
    audit = chargetracker_audit(sim)
    print_audit(audit)
    return sim, audit


def demo_scripted_agentive(N: int = 200, sweeps: int = 100, seed: int = 42):
    """Scripted Agentive demo: a deterministic sequence of choices on a few
    nodes. Tests χ-map application, B accumulation, and MI calculation.
    """
    print(f"\n→ Running Scripted Agentive demo (N={N}, sweeps={sweeps}, seed={seed})")
    schedule = [
        # (sweep, node, choice)
        (10, 0, NIBBEDHA),  (10, 1, VISESA),    (10, 2, HANA),    (10, 3, THITI),
        (20, 0, VISESA),    (20, 1, NIBBEDHA),  (20, 2, NIBBEDHA),(20, 3, HANA),
        (30, 0, NIBBEDHA),  (30, 1, NIBBEDHA),  (30, 2, VISESA),  (30, 3, VISESA),
        (40, 0, HANA),      (40, 1, VISESA),    (40, 2, NIBBEDHA),(40, 3, NIBBEDHA),
        (50, 0, NIBBEDHA),  (50, 1, NIBBEDHA),  (50, 2, NIBBEDHA),(50, 3, NIBBEDHA),
        (60, 0, THITI),     (60, 1, HANA),      (60, 2, VISESA),  (60, 3, NIBBEDHA),
        (70, 0, VISESA),    (70, 1, NIBBEDHA),  (70, 2, HANA),    (70, 3, VISESA),
        (80, 0, NIBBEDHA),  (80, 1, VISESA),    (80, 2, NIBBEDHA),(80, 3, HANA),
    ]
    policy = ScriptedPolicy(schedule=schedule)
    sim = CRFHybridV21_4(N=N, seed=seed, policy=policy)
    sim.run(max_sweeps=sweeps, verbose=False)
    audit = chargetracker_audit(sim)
    print_audit(audit)
    return sim, audit


def demo_random_agentive(N: int = 200, sweeps: int = 100, seed: int = 42):
    """Random Agentive demo: per-node choices drawn from RandomPolicy when
    Σ > Σ_crit. Larger sample size → better MI estimates; useful for
    exploring CONJ-Z201 empirically.
    """
    print(f"\n→ Running Random Agentive demo (N={N}, sweeps={sweeps}, seed={seed})")
    policy = RandomPolicy(p_hana=0.25, p_thiti=0.25,
                           p_visesa=0.25, p_nibbedha=0.25,
                           rng_seed=seed)
    sim = CRFHybridV21_4(N=N, seed=seed, policy=policy,
                         sigma_crit=0.5)
    sim.run(max_sweeps=sweeps, verbose=False)
    audit = chargetracker_audit(sim)
    print_audit(audit)
    return sim, audit


# ============================================================================
# MAIN
# ============================================================================
def main():
    print("CRF Hybrid V21.4 — ChargeTracker Extension")
    print("Implements TASK-ZC02 of CRF_Z2_Closure_Path_v1.tex")
    print("Building on CRF_Z2_Paper_v1_1.tex (PROP-Z201)")
    print()

    t0 = time.time()
    sim_a, audit_a = demo_spontaneous_only(N=100, sweeps=80, seed=42)
    sim_b, audit_b = demo_scripted_agentive(N=100, sweeps=90, seed=42)
    sim_c, audit_c = demo_random_agentive(N=100, sweeps=120, seed=42)
    elapsed = time.time() - t0

    print(f"\n  Total demo time: {elapsed:.1f}s")

    # Save audit JSONs
    out_dir = os.path.dirname(os.path.abspath(__file__))
    write_audit_json(audit_a, os.path.join(out_dir, "v21_4_audit_spontaneous.json"))
    write_audit_json(audit_b, os.path.join(out_dir, "v21_4_audit_scripted.json"))
    write_audit_json(audit_c, os.path.join(out_dir, "v21_4_audit_random.json"))
    print(f"  Audits written to {out_dir}/v21_4_audit_*.json")


if __name__ == "__main__":
    main()
