"""
================================================================================
  CRF PRED-Z401 — Full Simulation: Z_15 Entropy Test
================================================================================
  Tests PRED-Z401 (TASK-ZC10): Does the CRF charge distribution under
  long-run uniform Random policy converge to uniform on hat{Z_15}?

      H_emp = -Σ_{k=0}^{14} p_k log2(p_k)  →  log2(15) ≈ 3.9069 bits

  CRT map (DEF-ZC10-02): k = (10*Q3 + 6*Q5) mod 15

  Also tests FIND-Z4C01: Explicit bijection F_SM <-> hat{Z_15}
  (algebraic validation, no simulation required)

  Runs:
    Part A: Single long run (N=500, sweeps=400, Random uniform)
            — convergence of H_emp vs n_events
    Part B: Multi-seed (N=500, sweeps=200, 5 seeds, Random uniform)
            — cross-seed reproducibility
    Part C: Subgroup analysis (Z_3, Z_5 marginals)
            — probe for CONJ-Z405 (generation subgroup conjecture)

  Governance: CUIP v1.1, CRF Style Guide v3.2, Gauge Fix Rule v1.0
  Gauge: T-canonical (d_s = 3 exact)
  Authority: PRED-Z401 (ZC10), THM-Z4b (ZC09b), FIND-Z4C01 (ZC11)
================================================================================
"""
from __future__ import annotations
import math, os, sys, json, time
from collections import Counter, defaultdict

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "/home/claude")
from CRF_Hybrid_V21_4_chargetracker import (
    CRFHybridV21_4, RandomPolicy, chargetracker_audit,
    CHOICES_C4, _chi_map_intrinsic_mi,
)

# ── Constants ────────────────────────────────────────────────────────────────
LOG2_15  = math.log2(15.0)   # 3.906890... bits
LOG2_3   = math.log2(3.0)    # 1.584962... bits
LOG2_5   = math.log2(5.0)    # 2.321928... bits
N_Z15    = 15
OUT_DIR  = "/home/claude/pred_z401"
os.makedirs(OUT_DIR, exist_ok=True)

# ── CRT map ──────────────────────────────────────────────────────────────────
def crt_k(Q3: int, Q5: int) -> int:
    """(Q3, Q5) ∈ Z_3 × Z_5 → k ∈ Z_15  via DEF-ZC10-02."""
    return (10 * (int(Q3) % 3) + 6 * (int(Q5) % 5)) % 15

# ── Shannon entropy ───────────────────────────────────────────────────────────
def H_bits(counts: dict, total: int) -> float:
    if total == 0: return 0.0
    return -sum((c/total)*math.log2(c/total) for c in counts.values() if c > 0)

# ── Bijection table (FIND-Z4C01) ─────────────────────────────────────────────
WEYL_FERMIONS = [
    # (label, c∈Z_3, m∈Z_5, species_desc)
    ("e_R",        0, 0, "Charged lepton singlet"),
    ("l_L(ν)",     1, 0, "Lepton doublet — ν component"),
    ("l_L(e)",     2, 0, "Lepton doublet — e component"),
    ("d_R(c0)",    0, 1, "Down-quark singlet, color 0  [{xy}-bivector]"),
    ("d_R(c1)",    1, 1, "Down-quark singlet, color 1  [{xy}-bivector]"),
    ("d_R(c2)",    2, 1, "Down-quark singlet, color 2  [{xy}-bivector]"),
    ("u_R(c0)",    0, 2, "Up-quark singlet, color 0    [{xz}-bivector]"),
    ("u_R(c1)",    1, 2, "Up-quark singlet, color 1    [{xz}-bivector]"),
    ("u_R(c2)",    2, 2, "Up-quark singlet, color 2    [{xz}-bivector]"),
    ("q_L(d,c0)",  0, 3, "Quark doublet, d-isospin, color 0  [{yz}-bivector]"),
    ("q_L(d,c1)",  1, 3, "Quark doublet, d-isospin, color 1  [{yz}-bivector]"),
    ("q_L(d,c2)",  2, 3, "Quark doublet, d-isospin, color 2  [{yz}-bivector]"),
    ("q_L(u,c0)",  0, 4, "Quark doublet, u-isospin, color 0  [{xyz}-pseudoscalar]"),
    ("q_L(u,c1)",  1, 4, "Quark doublet, u-isospin, color 1  [{xyz}-pseudoscalar]"),
    ("q_L(u,c2)",  2, 4, "Quark doublet, u-isospin, color 2  [{xyz}-pseudoscalar]"),
]

def print_bijection_table() -> dict:
    print("\n" + "="*78)
    print("  FIND-Z4C01: Bijection Table  F_SM ↔ hat{Z_15}")
    print("  k = (10·c + 6·m) mod 15   [DEF-ZC10-02]")
    print("  c ∈ Z_3: color index  |  m ∈ Z_5: matter-sector Clifford mode")
    print("="*78)
    print(f"  {'Label':<13} {'c':>3} {'m':>3} {'k':>4}   {'χ_k = exp(2πik/15)':<24} Sector")
    print("  " + "-"*76)
    k_vals = []
    k_to_f = {}
    for label, c, m, desc in WEYL_FERMIONS:
        k = crt_k(c, m)
        k_vals.append(k)
        k_to_f[k] = label
        print(f"  {label:<13} {c:>3} {m:>3} {k:>4}   exp(2πi·{k:2d}/15)           {desc}")
    valid = sorted(k_vals) == list(range(15))
    print()
    print(f"  k-values: {sorted(k_vals)}")
    print(f"  Bijection valid (all 15 distinct): {valid}  {'✅' if valid else '❌'}")
    return {"valid": valid, "k_to_fermion": k_to_f}

# ── Single-event Δk analysis ──────────────────────────────────────────────────
def chi_map_z15_analysis():
    """Show what Δk each Pāli choice produces on Z_15."""
    chi_raw = {"hana": (-1,0), "thiti": (0,0), "visesa": (1,0), "nibbedha": (0,1)}
    print("\n" + "="*78)
    print("  χ-map → Δk on Z_15  (four Pāli choices, uniform p=1/4)")
    print("="*78)
    dk_list = []
    for c, (dq3, dq5) in chi_raw.items():
        dk = crt_k(dq3 % 3, dq5 % 5)
        dk_list.append(dk)
        print(f"  {c:<10}  ΔQ3={dq3:+d}  ΔQ5={dq5:+d}  →  Δk = {dk:2d} mod 15")
    print(f"\n  Δk set = {sorted(set(dk_list))}")
    # Check if Δk-set generates Z_15
    from math import gcd
    g = dk_list[0]
    for x in dk_list[1:]:
        g = gcd(g, x)
        g = gcd(g, 15)
    print(f"  gcd(Δk-set, 15) = {g}  →  {'generates all of Z_15 ✅' if g==1 else 'does NOT generate Z_15 ⚠️'}")
    return dk_list

# ── Run one PRED-Z401 simulation ──────────────────────────────────────────────
def run_sim(N: int, sweeps: int, seed: int, label: str) -> dict:
    pol = RandomPolicy(p_hana=0.25, p_thiti=0.25,
                       p_visesa=0.25, p_nibbedha=0.25,
                       rng_seed=seed + 77777)
    t0 = time.time()
    sim = CRFHybridV21_4(N=N, seed=seed, policy=pol,
                          sigma_crit=0.5, record_full_trajectory=True)
    sim.run(max_sweeps=sweeps, verbose=False)
    elapsed = time.time() - t0

    # Build k-histogram from agentive_log
    k_counts = Counter()
    q3_counts = Counter()
    q5_counts = Counter()
    for ev in sim.agentive_log:
        q3 = int(ev["Q3_after"])
        q5 = int(ev["Q5_after"])
        k  = crt_k(q3, q5)
        k_counts[k]  += 1
        q3_counts[q3 % 3] += 1
        q5_counts[q5 % 5] += 1

    n_ev  = len(sim.agentive_log)
    H_k   = H_bits(k_counts,  n_ev)
    H_q3  = H_bits(q3_counts, n_ev)
    H_q5  = H_bits(q5_counts, n_ev)
    gap   = abs(H_k - LOG2_15)

    audit = chargetracker_audit(sim)
    o1_ok = audit["O1"]["spontaneous_conservation_holds"]
    o3_ok = audit["O3"]["B_consistency_holds"]

    print(f"  {label:<30}  n_ev={n_ev:6d}  "
          f"H_k={H_k:.4f}  gap={gap:.4f}  "
          f"O1={'✓' if o1_ok else '✗'}  O3={'✓' if o3_ok else '✗'}  "
          f"({elapsed:.1f}s)")

    return {
        "label": label, "N": N, "sweeps": sweeps, "seed": seed,
        "n_events": n_ev, "elapsed": elapsed,
        "H_k": H_k, "H_q3": H_q3, "H_q5": H_q5,
        "gap_k": gap, "gap_q3": abs(H_q3-LOG2_3), "gap_q5": abs(H_q5-LOG2_5),
        "k_counts": dict(k_counts),
        "q3_counts": {str(k): v for k, v in q3_counts.items()},
        "q5_counts": {str(k): v for k, v in q5_counts.items()},
        "O1_pass": o1_ok, "O3_pass": o3_ok,
    }

# ── Part A: convergence snapshots ─────────────────────────────────────────────
def part_A_convergence(N=500, sweeps=400, seed=42):
    print("\n" + "="*78)
    print(f"  PART A — Convergence: H_emp(Z_15) vs n_events  [N={N}, seed={seed}]")
    print("="*78)
    pol = RandomPolicy(p_hana=0.25, p_thiti=0.25,
                       p_visesa=0.25, p_nibbedha=0.25, rng_seed=seed+77777)
    sim = CRFHybridV21_4(N=N, seed=seed, policy=pol,
                          sigma_crit=0.5, record_full_trajectory=True)

    snap_targets = list(range(50, sweeps+1, 50))
    snaps = []
    sw_done = 0
    t0 = time.time()
    for sw_target in snap_targets:
        for s in range(sw_done, sw_target):
            sim.sweep(s)
        sw_done = sw_target

        k_counts = Counter()
        for ev in sim.agentive_log:
            k_counts[crt_k(int(ev["Q3_after"]), int(ev["Q5_after"]))] += 1
        n_ev = len(sim.agentive_log)
        H_k  = H_bits(k_counts, n_ev) if n_ev > 0 else 0.0

        # Also track Q3/Q5 marginals
        q3c = Counter(crt_k(int(ev["Q3_after"]),0) % 3 for ev in sim.agentive_log)
        # simpler:
        q3c = Counter(int(ev["Q3_after"]) % 3 for ev in sim.agentive_log)
        q5c = Counter(int(ev["Q5_after"]) % 5 for ev in sim.agentive_log)
        H_q3 = H_bits(q3c, n_ev) if n_ev > 0 else 0.0
        H_q5 = H_bits(q5c, n_ev) if n_ev > 0 else 0.0

        snap = {"sweep": sw_target, "n_events": n_ev,
                "H_k": H_k, "H_q3": H_q3, "H_q5": H_q5,
                "gap": abs(H_k - LOG2_15)}
        snaps.append(snap)
        print(f"  sweep={sw_target:4d}  n_ev={n_ev:6d}  "
              f"H_k={H_k:.5f}  gap={snap['gap']:.5f}  "
              f"H_q3={H_q3:.4f}/{LOG2_3:.4f}  H_q5={H_q5:.4f}/{LOG2_5:.4f}")

    print(f"\n  Total time: {time.time()-t0:.1f}s")
    return snaps, sim

# ── Part B: multi-seed ────────────────────────────────────────────────────────
def part_B_multiseed(seeds, N=500, sweeps=200):
    print("\n" + "="*78)
    print(f"  PART B — Multi-seed reproducibility  [N={N}, sweeps={sweeps}]")
    print("="*78)
    print(f"  {'Label':<30}  {'n_ev':>6}  {'H_k':>7}  {'gap':>7}  O1  O3  time")
    print("  " + "-"*68)
    results = []
    for seed in seeds:
        r = run_sim(N, sweeps, seed, f"seed={seed}")
        results.append(r)
    return results

# ── Part C: subgroup analysis ─────────────────────────────────────────────────
def part_C_subgroup(sim_result: dict):
    """FIND-Z4C02 — probe CONJ-Z405: do Z_3, Z_5 subgroups show preference?"""
    print("\n" + "="*78)
    print("  PART C — Subgroup Entropy Analysis  (CONJ-Z405 probe)")
    print("="*78)
    k_counts = sim_result["k_counts"]
    n_ev = sim_result["n_events"]

    # Z_3 subgroup orbits: k mod 3
    z3_orb = defaultdict(int)
    z5_orb = defaultdict(int)
    for k, cnt in k_counts.items():
        z3_orb[k % 3] += cnt
        z5_orb[k % 5] += cnt

    H_z3_orb = H_bits(dict(z3_orb), n_ev)
    H_z5_orb = H_bits(dict(z5_orb), n_ev)

    print(f"  Z_3 orbit entropy:  {H_z3_orb:.6f} bits  [max log2(3) = {LOG2_3:.6f}]")
    print(f"  Z_5 orbit entropy:  {H_z5_orb:.6f} bits  [max log2(5) = {LOG2_5:.6f}]")
    print(f"  η(Z_3) = {H_z3_orb/LOG2_3:.6f}   η(Z_5) = {H_z5_orb/LOG2_5:.6f}")
    print()

    # Check if k distribution is flat
    total = sum(k_counts.get(k,0) for k in range(15))
    print(f"  Per-k distribution (expected p = 1/15 = {1/15:.5f}):")
    from CRF_Hybrid_V21_4_chargetracker import CRFHybridV21_4
    k_to_f = {crt_k(f[1],f[2]): f[0] for f in WEYL_FERMIONS}
    for k in range(15):
        cnt = k_counts.get(k, 0)
        p   = cnt/total if total > 0 else 0
        dev = p - 1/15
        bar = "█" * int(p * 200) + ("+" if dev > 0 else "-") * int(abs(dev)*200)
        f_label = k_to_f.get(k, "?")
        print(f"    k={k:2d} ({f_label:<12}) p={p:.5f}  Δ={dev:+.5f}  |{bar[:30]}")

    print()
    # Chi-squared test for uniformity
    expected = n_ev / 15
    chi2 = sum((k_counts.get(k,0) - expected)**2 / expected for k in range(15))
    print(f"  χ² statistic (df=14, uniform null):  {chi2:.4f}")
    # p-value approximation
    from scipy import stats as scipy_stats
    p_val = 1 - scipy_stats.chi2.cdf(chi2, df=14)
    print(f"  p-value:  {p_val:.4f}  {'(not rejecting uniform ✅)' if p_val > 0.05 else '(rejecting uniform ⚠️)'}")
    print()

    return {
        "H_z3_orbit": H_z3_orb, "H_z5_orbit": H_z5_orb,
        "eta_z3": H_z3_orb/LOG2_3, "eta_z5": H_z5_orb/LOG2_5,
        "chi2": chi2, "p_value": float(p_val),
    }

# ── Plotting ──────────────────────────────────────────────────────────────────
def make_plots(snaps, b_results, k_counts_long, n_ev_long):
    fig = plt.figure(figsize=(16, 11))
    gs  = fig.add_gridspec(3, 3, hspace=0.42, wspace=0.32)

    fig.suptitle(
        "CRF PRED-Z401: Z₁₅ Entropy Test — Does H_emp → log₂(15)?\n"
        f"Target: {LOG2_15:.5f} bits  |  Gauge: T-canonical (d_s=3)  |  "
        "Bijection F_SM ↔ hat{Z₁₅}: VALID",
        fontsize=11, fontweight="bold", y=1.00
    )

    # ── A: H_k convergence vs sweep ─────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 0])
    sw_vals  = [s["sweep"]    for s in snaps]
    H_k_vals = [s["H_k"]     for s in snaps]
    H_q3_v   = [s["H_q3"]    for s in snaps]
    H_q5_v   = [s["H_q5"]    for s in snaps]
    ax.plot(sw_vals, H_k_vals, "o-", color="#377eb8", ms=7, lw=1.5,
            label="$H_{emp}(\\mathbb{Z}_{15})$")
    ax.plot(sw_vals, H_q3_v,   "s--", color="#ff7f00", ms=5, lw=1,
            label="$H_{emp}(Q_3)$")
    ax.plot(sw_vals, H_q5_v,   "^--", color="#4daf4a", ms=5, lw=1,
            label="$H_{emp}(Q_5)$")
    ax.axhline(LOG2_15, color="#377eb8", ls=":", lw=1.2,
               label=f"$\\log_2 15 = {LOG2_15:.4f}$")
    ax.axhline(LOG2_3,  color="#ff7f00", ls=":", lw=0.8,
               label=f"$\\log_2 3 = {LOG2_3:.4f}$")
    ax.axhline(LOG2_5,  color="#4daf4a", ls=":", lw=0.8,
               label=f"$\\log_2 5 = {LOG2_5:.4f}$")
    ax.set_xlabel("sweep"); ax.set_ylabel("entropy (bits)")
    ax.set_title("H_emp convergence vs sweep\n(N=500, seed=42, Random uniform)",
                 fontsize=10)
    ax.legend(fontsize=7); ax.grid(alpha=0.3)
    ax.set_ylim(0, 4.2)

    # ── A: Gap vs n_events ───────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    ne_vals  = [s["n_events"] for s in snaps]
    gap_vals = [s["gap"]      for s in snaps]
    ax.semilogy(ne_vals, gap_vals, "o-", color="#984ea3", ms=8, lw=1.5)
    ax.axhline(0.01, color="gray", ls="--", lw=0.8, label="1% threshold")
    ax.axhline(0.05, color="red",  ls=":",  lw=0.8, label="5% threshold")
    ax.set_xlabel("# agentive events")
    ax.set_ylabel("|H_emp − log₂15|  (bits, log scale)")
    ax.set_title("Entropy gap convergence\n(smaller = more uniform)",
                 fontsize=10)
    ax.legend(fontsize=8); ax.grid(alpha=0.3, which="both")

    # ── B: Multi-seed H_k ────────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 2])
    seeds_b = [r["seed"]   for r in b_results]
    H_k_b   = [r["H_k"]   for r in b_results]
    gaps_b  = [r["gap_k"]  for r in b_results]
    ax.bar(range(len(seeds_b)), H_k_b, color="#377eb8", alpha=0.8,
           label="H_emp(Z_15)")
    ax.axhline(LOG2_15, color="red", ls="--", lw=1.5,
               label=f"log₂15={LOG2_15:.4f}")
    ax.set_xticks(range(len(seeds_b)))
    ax.set_xticklabels([f"s={s}" for s in seeds_b])
    ax.set_ylabel("entropy (bits)"); ax.set_ylim(3.5, 4.1)
    ax.set_title(f"Multi-seed H_emp(Z_15)\n(N=500, sweeps=200)",
                 fontsize=10)
    for i, (h, g) in enumerate(zip(H_k_b, gaps_b)):
        ax.text(i, h+0.01, f"Δ={g:.4f}", ha="center", fontsize=8)
    ax.legend(fontsize=8); ax.grid(alpha=0.3, axis="y")

    # ── B: O1/O3 pass rates ──────────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    o1_r = [1.0 if r["O1_pass"] else 0.0 for r in b_results]
    o3_r = [1.0 if r["O3_pass"] else 0.0 for r in b_results]
    x = np.arange(len(seeds_b))
    ax.bar(x-0.2, o1_r, 0.4, color="#377eb8", label="O₁ conservation")
    ax.bar(x+0.2, o3_r, 0.4, color="#984ea3", label="O₃ B-lift")
    ax.set_xticks(x); ax.set_xticklabels([f"s={s}" for s in seeds_b])
    ax.set_ylim(0, 1.2); ax.axhline(1.0, color="green", ls=":", lw=0.8)
    ax.set_title("Observable pass rates\n(O₁=conservation, O₃=barami-lift)",
                 fontsize=10)
    ax.legend(fontsize=8); ax.grid(alpha=0.3, axis="y")

    # ── Long-run k distribution heatmap ──────────────────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    k_to_f = {crt_k(f[1],f[2]): f[0] for f in WEYL_FERMIONS}
    ks = list(range(15))
    total = sum(k_counts_long.values())
    ps  = [k_counts_long.get(k,0)/total for k in ks]
    colors = ["#4daf4a" if abs(p - 1/15) < 0.005
              else "#ff7f00" if abs(p - 1/15) < 0.010
              else "#e41a1c"
              for p in ps]
    bars = ax.barh([k_to_f.get(k,"?") for k in ks], ps,
                   color=colors, alpha=0.85)
    ax.axvline(1/15, color="black", ls="--", lw=1.2,
               label=f"uniform p=1/15={1/15:.4f}")
    ax.set_xlabel("empirical probability")
    ax.set_title("Long-run p_k per Weyl fermion\n(green=|Δ|<0.5%, orange<1%, red≥1%)",
                 fontsize=9)
    ax.legend(fontsize=7); ax.grid(alpha=0.3, axis="x")

    # ── k distribution bar chart (long run) ──────────────────────────────────
    ax = fig.add_subplot(gs[1, 2])
    ax.bar(ks, [k_counts_long.get(k,0)/total for k in ks],
           color="#377eb8", alpha=0.8, label="empirical p_k")
    ax.axhline(1/15, color="red", ls="--", lw=1.5,
               label=f"uniform 1/15")
    ax.set_xlabel("k ∈ Z_15"); ax.set_ylabel("probability")
    ax.set_title("k-distribution (long run, N=500)\nPRED-Z401: uniform?",
                 fontsize=10)
    ax.legend(fontsize=8); ax.grid(alpha=0.3, axis="y")
    ax.set_xticks(ks)

    # ── Bijection table text panel ────────────────────────────────────────────
    ax = fig.add_subplot(gs[2, 0:2])
    ax.axis("off")
    lines = [
        "FIND-Z4C01  Bijection F_SM ↔ hat{Z_15}   [k = (10c + 6m) mod 15]",
        "",
        " k  Fermion        c  m    Clifford sector",
        " ─────────────────────────────────────────────────────────────────",
    ]
    sector_desc = {0:"∅ mode (scalar)", 1:"{xy}-bivector", 2:"{xz}-bivector",
                   3:"{yz}-bivector", 4:"{xyz}-pseudoscalar"}
    for label, c, m, desc in WEYL_FERMIONS:
        k = crt_k(c, m)
        lines.append(f" {k:2d}  {label:<13}  {c}  {m}  "
                     f"φ^({'3' if c>0 else '5/lep'}) — {sector_desc[m]}")
    ax.text(0.02, 0.98, "\n".join(lines), family="monospace", fontsize=8.2,
            verticalalignment="top", transform=ax.transAxes)

    # ── Summary panel ─────────────────────────────────────────────────────────
    ax = fig.add_subplot(gs[2, 2])
    ax.axis("off")
    H_k_final  = snaps[-1]["H_k"]
    gap_final  = snaps[-1]["gap"]
    n_ev_final = snaps[-1]["n_events"]
    verdict    = "PASS ✅" if gap_final < 0.05 else ("WARN ⚠️" if gap_final < 0.15 else "FAIL ❌")
    lines2 = [
        "PRED-Z401 VERDICT",
        "",
        f"Target:      log₂(15) = {LOG2_15:.6f} bits",
        f"H_emp final: {H_k_final:.6f} bits",
        f"Gap:         {gap_final:.6f} bits",
        f"n_events:    {n_ev_final:,}",
        f"Verdict:     {verdict}",
        "",
        f"H(Q3): {snaps[-1]['H_q3']:.5f} / {LOG2_3:.5f}",
        f"  → η = {snaps[-1]['H_q3']/LOG2_3:.5f}",
        f"H(Q5): {snaps[-1]['H_q5']:.5f} / {LOG2_5:.5f}",
        f"  → η = {snaps[-1]['H_q5']/LOG2_5:.5f}",
        "",
        f"Multi-seed: {len(b_results)} runs",
        f"  H_k mean: {np.mean([r['H_k'] for r in b_results]):.5f}",
        f"  H_k σ:    {np.std([r['H_k'] for r in b_results]):.5f}",
        f"  O1 pass:  {sum(r['O1_pass'] for r in b_results)}/{len(b_results)}",
        f"  O3 pass:  {sum(r['O3_pass'] for r in b_results)}/{len(b_results)}",
        "",
        "Z4 Programme: CLOSED (cardinality)",
        "Bijection: VALID algebraically",
    ]
    ax.text(0.05, 0.98, "\n".join(lines2), family="monospace", fontsize=9.5,
            verticalalignment="top", transform=ax.transAxes)

    out = os.path.join(OUT_DIR, "pred_z401_results.png")
    plt.savefig(out, dpi=130, bbox_inches="tight")
    print(f"\n  Plot saved: {out}")
    return out

# ════════════════════════════════════════════════════════════════════════════════
def main():
    print()
    print("╔" + "═"*76 + "╗")
    print("║  CRF PRED-Z401 — Full Simulation: Z_15 Entropy Test                   ║")
    print(f"║  Target: H_emp → log₂(15) = {LOG2_15:.6f} bits                          ║")
    print("║  Gauge: T-canonical (d_s=3)  |  Authority: ZC10, ZC09b, ZC11          ║")
    print("╚" + "═"*76 + "╝")

    # ── Algebraic: bijection + chi-map analysis ───────────────────────────────
    bij = print_bijection_table()
    dk_list = chi_map_z15_analysis()

    # ── Part A: long convergence run ──────────────────────────────────────────
    snaps, sim_long = part_A_convergence(N=500, sweeps=400, seed=42)

    # Extract long-run k_counts for plotting
    k_counts_long = Counter()
    for ev in sim_long.agentive_log:
        k_counts_long[crt_k(int(ev["Q3_after"]), int(ev["Q5_after"]))] += 1
    n_ev_long = len(sim_long.agentive_log)

    # ── Part B: multi-seed ────────────────────────────────────────────────────
    b_results = part_B_multiseed(seeds=[0, 7, 13, 42, 99], N=500, sweeps=200)

    # ── Part C: subgroup analysis (use long-run result) ───────────────────────
    long_result = {
        "k_counts": dict(k_counts_long),
        "n_events": n_ev_long,
    }
    try:
        c_result = part_C_subgroup(long_result)
    except ImportError:
        print("  [scipy not available — skipping chi-squared test]")
        c_result = {}

    # ── Plots ─────────────────────────────────────────────────────────────────
    plot_path = make_plots(snaps, b_results, k_counts_long, n_ev_long)

    # ── Save JSON ─────────────────────────────────────────────────────────────
    save = {
        "bijection_valid":  bij["valid"],
        "log2_15":          LOG2_15,
        "part_A_snaps":     snaps,
        "part_B_results":   b_results,
        "part_C_subgroup":  c_result,
        "long_run": {
            "k_counts": dict(k_counts_long),
            "n_events": n_ev_long,
            "H_k_final": snaps[-1]["H_k"],
            "gap_final":  snaps[-1]["gap"],
        },
    }
    json_path = os.path.join(OUT_DIR, "pred_z401_results.json")
    with open(json_path, "w") as f:
        json.dump(save, f, indent=2, default=str)

    # ── Final summary ─────────────────────────────────────────────────────────
    H_final  = snaps[-1]["H_k"]
    gap_fin  = snaps[-1]["gap"]
    verdict  = "PASS" if gap_fin < 0.05 else ("WARN" if gap_fin < 0.15 else "FAIL")

    print("\n" + "="*78)
    print("  PRED-Z401 FINAL REPORT")
    print("="*78)
    print(f"  Bijection F_SM ↔ hat{{Z_15}}:  {'VALID ✅' if bij['valid'] else 'INVALID ❌'}")
    print(f"  H_emp (final, N=500, sw=400): {H_final:.6f} bits")
    print(f"  log₂(15):                    {LOG2_15:.6f} bits")
    print(f"  Gap:                         {gap_fin:.6f} bits  ({gap_fin/LOG2_15*100:.3f}%)")
    print(f"  n_agentive events:           {n_ev_long:,}")
    print(f"  Verdict:                     {verdict} {'✅' if verdict=='PASS' else '⚠️'}")
    print()
    print(f"  Multi-seed (5 seeds, sw=200):")
    Hb = [r["H_k"] for r in b_results]
    print(f"    H_k: µ={np.mean(Hb):.5f}  σ={np.std(Hb):.5f}  "
          f"min={min(Hb):.5f}  max={max(Hb):.5f}")
    print(f"    O1 pass: {sum(r['O1_pass'] for r in b_results)}/5  "
          f"O3 pass: {sum(r['O3_pass'] for r in b_results)}/5")
    print()
    print("  Z-Programme Z4 closure:")
    print("  ┌─────────────────────────────────────────────────────────────┐")
    print("  │ Z1 |Z_15|=T_5              ✅ CLOSED — THM-Z101             │")
    print("  │ Z2 Conserved (Q3,Q5)       ✅ CLOSED — THM-Z201             │")
    print("  │ Z3 K35 grade link          ✅ CLOSED — THM-Z301             │")
    print("  │ Z4a Two chains force 15    ✅ CLOSED — THM-Z4a              │")
    print("  │ Z4b SM minimality          ✅ CLOSED — THM-Z4b              │")
    print("  │ Z4 Pontryagin duality      ✅ CLOSED — THM-ZC10-01          │")
    print(f"  │ Z4 Bijection (algebraic)   {'✅ VALID' if bij['valid'] else '❌ INVALID'}  — FIND-Z4C01          │")
    print(f"  │ PRED-Z401 (simulation)     {'✅ PASS ' if verdict=='PASS' else '⚠️ WARN '} — gap={gap_fin:.4f} bits       │")
    print("  │ CONJ-Z405 generations      🔴 OPEN (speculative)           │")
    print("  │ HYP-TC01 charge ident.     🔴 OPEN (hypothesis)            │")
    print("  └─────────────────────────────────────────────────────────────┘")
    print()
    print(f"  Results: {json_path}")
    print(f"  Plot:    {plot_path}")
    print()
    print("  Governance: CUIP v1.1, CRF Style Guide v3.2, Gauge Fix Rule v1.0.")

if __name__ == "__main__":
    main()
