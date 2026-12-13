"""
===============================================================================
  CRF V21.4 ChargeTracker — Stress Test
===============================================================================
  Purpose: empirical robustness check before formalizing GAP-Z202a (DW
           dimension decision) in TASK-ZC01.

  Per Council recommendation B → A:
    B = This stress test (now)
    A = TASK-ZC01 DW dimension decision (after, informed by B's data)

  Tests:
    (1) N=500, sweeps=200, 5 seeds × 3 policies = 15 runs
        — Conservation persistence at production scale
        — MI distribution under null (uniform Random) policy
        — χ-map asymmetry empirical signature

    (2) N=500, sweeps=400, Random policy, 1 seed
        — MI convergence vs sample size (detect bias floor)
        — Long-run conservation stability

    (3) Cross-seed variance analysis
        — How much does MI vary across seeds at fixed (N, sweeps)?
        — This sets the noise floor for any future Lagrangian-derived
          MI prediction

  Output:
    /home/claude/v21_4_stress/{run_label}.json — per-run audit
    /home/claude/v21_4_stress/summary.json     — aggregated summary
    /home/claude/v21_4_stress/stress_results.png — visualization

===============================================================================
"""
from __future__ import annotations
import os
import sys
import time
import json
import gc
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
m = importlib.import_module("CRF_Hybrid_V21_4_chargetracker")

OUT_DIR = "/home/claude/v21_4_stress"
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================================
# PART 1: Multi-seed × 3-policy matrix at N=500, sweeps=200
# ============================================================================
SEEDS = [0, 7, 13, 42, 99]
POLICIES = ["spontaneous", "scripted", "random"]
N_PROD = 500
SWEEPS_PROD = 200

def make_scripted_schedule(N: int, sweeps: int, density: float = 0.05) -> list:
    """Generate a deterministic but varied scripted schedule.
    
    Density: fraction of (sweep, node) pairs that get an event.
    Choices cycle through C_4 deterministically — same seed = same schedule.
    """
    rng = np.random.default_rng(seed=12345)   # FIXED, not run seed
    n_events = int(density * sweeps * N * 0.1)   # cap at 10% of (sweep × node)
    schedule = []
    choice_cycle = [m.HANA, m.THITI, m.VISESA, m.NIBBEDHA] * (n_events // 4 + 1)
    for k in range(n_events):
        s = int(rng.integers(low=10, high=sweeps))
        i = int(rng.integers(low=0, high=N))
        c = choice_cycle[k]
        schedule.append((s, i, c))
    # Deduplicate (sweep, node) pairs — keep first occurrence
    seen = set(); deduped = []
    for s, i, c in schedule:
        if (s, i) in seen: continue
        seen.add((s, i)); deduped.append((s, i, c))
    return deduped


def run_one(policy_name: str, seed: int, N: int, sweeps: int) -> dict:
    """Execute a single stress run, return audit dict + timing."""
    if policy_name == "spontaneous":
        policy = None
    elif policy_name == "scripted":
        policy = m.ScriptedPolicy(schedule=make_scripted_schedule(N, sweeps))
    elif policy_name == "random":
        policy = m.RandomPolicy(p_hana=0.25, p_thiti=0.25,
                                 p_visesa=0.25, p_nibbedha=0.25,
                                 rng_seed=seed + 1000)   # offset to vary
    else:
        raise ValueError(f"Unknown policy {policy_name}")

    t0 = time.time()
    sim = m.CRFHybridV21_4(N=N, seed=seed, policy=policy,
                            sigma_crit=0.5, record_full_trajectory=True)
    sim.run(max_sweeps=sweeps, verbose=False)
    elapsed = time.time() - t0

    audit = m.chargetracker_audit(sim)
    audit["meta"] = {
        "policy_name": policy_name, "seed": seed, "N": N,
        "sweeps": sweeps, "elapsed_sec": elapsed,
    }
    # Cleanup heavy state to save memory between runs
    del sim
    gc.collect()
    return audit


def part1_matrix() -> list:
    """Run 5 seeds × 3 policies = 15 runs at N=500, sweeps=200."""
    print(f"\n{'═'*76}")
    print(f"  PART 1: Multi-seed × Policy Matrix")
    print(f"  N={N_PROD}, sweeps={SWEEPS_PROD}, seeds={SEEDS}, policies={POLICIES}")
    print(f"{'═'*76}\n")
    results = []
    total = len(SEEDS) * len(POLICIES)
    k = 0
    for seed in SEEDS:
        for pol in POLICIES:
            k += 1
            label = f"part1_{pol}_seed{seed}"
            print(f"  [{k:2d}/{total}] {label} ... ", end="", flush=True)
            audit = run_one(pol, seed, N_PROD, SWEEPS_PROD)
            audit["meta"]["label"] = label
            with open(os.path.join(OUT_DIR, f"{label}.json"), "w") as f:
                json.dump(audit, f, indent=2, default=str)
            o1ok = audit["O1"]["spontaneous_conservation_holds"]
            o3ok = audit["O3"]["B_consistency_holds"]
            mip = audit["O2"]["O2_MI_pooled"]
            ne  = audit["run_summary"]["n_agentive_events"]
            print(f"{audit['meta']['elapsed_sec']:5.1f}s | "
                  f"O1={'✓' if o1ok else '✗'} O3={'✓' if o3ok else '✗'} | "
                  f"MI_pool={mip:.4f} | events={ne}")
            results.append(audit)
    return results


# ============================================================================
# PART 2: Long-run MI convergence (N=500, sweeps=400, Random policy)
# ============================================================================
def part2_convergence() -> dict:
    """Single long run with snapshots at increasing sweep counts —
    measure how MI estimate converges as sample size grows."""
    print(f"\n{'═'*76}")
    print(f"  PART 2: Long-run MI Convergence")
    print(f"  N=500, sweeps=400, Random policy (uniform C_4)")
    print(f"{'═'*76}\n")

    policy = m.RandomPolicy(rng_seed=12345)
    sim = m.CRFHybridV21_4(N=500, seed=42, policy=policy,
                            sigma_crit=0.5, record_full_trajectory=True)

    snapshot_sweeps = [50, 100, 150, 200, 250, 300, 350, 400]
    snapshot_results = []

    t0 = time.time()
    for k_snap, sw_target in enumerate(snapshot_sweeps):
        # Run from current sweep count up to sw_target
        sw_now = sim.sweep_counter + 1 if sim.sweep_log else 0
        sw_to_run = sw_target - sw_now
        if sw_to_run <= 0:
            continue
        # Continue running additional sweeps
        for s_off in range(sw_now, sw_target):
            sim.sweep(s_off)
        # Compute snapshot
        o2 = m.observable_O2(sim)
        snap = {
            "sweeps_so_far": sw_target,
            "n_agentive":    len(sim.agentive_log),
            "MI_temporal":   o2["O2_MI_temporal"],
            "MI_spatial":    o2["O2_MI_spatial"],
            "MI_pooled":     o2["O2_MI_pooled"],
            "elapsed_sec":   time.time() - t0,
        }
        snapshot_results.append(snap)
        print(f"  sweep={sw_target:3d} | events={snap['n_agentive']:6d} | "
              f"MI_pool={snap['MI_pooled']:.5f} | "
              f"MI_tmp={snap['MI_temporal']:.5f} | "
              f"t={snap['elapsed_sec']:5.1f}s")

    # Final audit
    audit = m.chargetracker_audit(sim)
    audit["snapshot_convergence"] = snapshot_results
    with open(os.path.join(OUT_DIR, "part2_convergence.json"), "w") as f:
        json.dump(audit, f, indent=2, default=str)

    return audit


# ============================================================================
# AGGREGATION + SUMMARY
# ============================================================================
def aggregate(results: list, part2: dict) -> dict:
    """Build a summary across all stress runs."""
    by_pol: dict[str, list[dict]] = {p: [] for p in POLICIES}
    for r in results:
        by_pol[r["meta"]["policy_name"]].append(r)

    summary = {
        "part1": {},
        "part2_convergence": part2.get("snapshot_convergence", []),
    }

    for pol, rs in by_pol.items():
        if not rs:
            continue
        mip   = [r["O2"]["O2_MI_pooled"]     for r in rs]
        mit   = [r["O2"]["O2_MI_temporal"]   for r in rs]
        mis   = [r["O2"]["O2_MI_spatial"]    for r in rs]
        o1ok  = [r["O1"]["spontaneous_conservation_holds"] for r in rs]
        o3ok  = [r["O3"]["B_consistency_holds"] for r in rs]
        ne    = [r["run_summary"]["n_agentive_events"] for r in rs]
        et    = [r["meta"]["elapsed_sec"] for r in rs]
        summary["part1"][pol] = {
            "n_runs":             len(rs),
            "MI_pooled_mean":     float(np.mean(mip)),
            "MI_pooled_std":      float(np.std(mip)),
            "MI_pooled_min":      float(np.min(mip)),
            "MI_pooled_max":      float(np.max(mip)),
            "MI_temporal_mean":   float(np.mean(mit)),
            "MI_temporal_std":    float(np.std(mit)),
            "MI_spatial_mean":    float(np.mean(mis)),
            "MI_spatial_std":     float(np.std(mis)),
            "events_mean":        float(np.mean(ne)),
            "events_std":         float(np.std(ne)),
            "O1_pass_rate":       float(np.mean(o1ok)),
            "O3_pass_rate":       float(np.mean(o3ok)),
            "elapsed_sec_mean":   float(np.mean(et)),
            "elapsed_sec_total":  float(np.sum(et)),
        }

    summary["chi_map_baseline_uniform"] = m._chi_map_intrinsic_mi()
    summary["log2_15"] = float(np.log2(15.0))
    return summary


def print_summary(summary: dict):
    print(f"\n{'═'*76}")
    print(f"  STRESS TEST SUMMARY")
    print(f"{'═'*76}")
    print(f"\nχ-map intrinsic MI baseline (uniform C_4):  "
          f"{summary['chi_map_baseline_uniform']:.4f} bits")
    print(f"Theoretical max log2(15):                   "
          f"{summary['log2_15']:.4f} bits\n")

    print(f"  Part 1 — Multi-seed × Policy Matrix (N={N_PROD}, sweeps={SWEEPS_PROD})")
    print(f"  {'─'*72}")
    print(f"  {'Policy':<14} {'O1 pass':>8} {'O3 pass':>8} "
          f"{'MI_pool µ':>11} {'MI_pool σ':>11} {'events µ':>10}")
    for pol in POLICIES:
        s = summary["part1"][pol]
        print(f"  {pol:<14} {s['O1_pass_rate']:>8.0%} {s['O3_pass_rate']:>8.0%} "
              f"{s['MI_pooled_mean']:>11.5f} {s['MI_pooled_std']:>11.5f} "
              f"{s['events_mean']:>10.0f}")

    print(f"\n  Part 2 — MI Convergence (single long run)")
    print(f"  {'─'*72}")
    print(f"  {'sweeps':>8} {'events':>8} {'MI_temp':>10} "
          f"{'MI_spat':>10} {'MI_pool':>10}")
    for snap in summary.get("part2_convergence", []):
        print(f"  {snap['sweeps_so_far']:>8d} {snap['n_agentive']:>8d} "
              f"{snap['MI_temporal']:>10.5f} {snap['MI_spatial']:>10.5f} "
              f"{snap['MI_pooled']:>10.5f}")
    print()


# ============================================================================
# VISUALIZATION
# ============================================================================
def make_plots(part1_results: list, part2: dict):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(15, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.40, wspace=0.30)

    fig.suptitle("CRF V21.4 ChargeTracker — Stress Test (N=500)\n"
                 "Part 1: 5 seeds × 3 policies = 15 runs at sweeps=200\n"
                 "Part 2: MI convergence at sweeps=400 (single long run)",
                 fontsize=11, fontweight='bold', y=0.99)

    # ── Row 0: MI distributions across seeds (per policy) ────────────────
    pol_colors = {"spontaneous": "#377eb8", "scripted": "#ff7f00", "random": "#4daf4a"}
    policy_results: dict[str, list[dict]] = {p: [] for p in POLICIES}
    for r in part1_results:
        policy_results[r["meta"]["policy_name"]].append(r)

    # MI_pooled scatter
    ax = fig.add_subplot(gs[0, 0])
    for pol_idx, pol in enumerate(POLICIES):
        rs = policy_results[pol]
        ys = [r["O2"]["O2_MI_pooled"] for r in rs]
        xs = [pol_idx + 0.05 * (i - 2) for i in range(len(ys))]
        ax.scatter(xs, ys, color=pol_colors[pol], s=60, alpha=0.8,
                   label=f"{pol} (n={len(rs)})")
    ax.set_xticks(range(len(POLICIES)))
    ax.set_xticklabels(POLICIES)
    ax.set_ylabel("$MI_{pooled}$ (bits)")
    ax.set_title("MI_pooled across seeds\n(per policy)", fontsize=10)
    ax.axhline(m._chi_map_intrinsic_mi(), color='gray', ls='--', lw=0.8,
               label=f"χ-baseline = {m._chi_map_intrinsic_mi():.3f}")
    ax.legend(fontsize=8, loc='upper left')
    ax.grid(alpha=0.3)

    # MI_temporal vs MI_spatial
    ax = fig.add_subplot(gs[0, 1])
    for pol in POLICIES:
        rs = policy_results[pol]
        xs = [r["O2"]["O2_MI_temporal"] for r in rs]
        ys = [r["O2"]["O2_MI_spatial"]  for r in rs]
        ax.scatter(xs, ys, color=pol_colors[pol], s=60, alpha=0.8, label=pol)
    ax.plot([0, 0.5], [0, 0.5], 'k--', lw=0.5, alpha=0.4)
    ax.set_xlabel("$MI_{temporal}$ (bits)")
    ax.set_ylabel("$MI_{spatial}$ (bits)")
    ax.set_title("Temporal vs Spatial MI\n(Spontaneous = 0,0 trivially)", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # Conservation pass rate
    ax = fig.add_subplot(gs[0, 2])
    o1_rates = [np.mean([r["O1"]["spontaneous_conservation_holds"]
                          for r in policy_results[p]]) for p in POLICIES]
    o3_rates = [np.mean([r["O3"]["B_consistency_holds"]
                          for r in policy_results[p]]) for p in POLICIES]
    x = np.arange(len(POLICIES))
    ax.bar(x - 0.2, o1_rates, 0.4, label='$O_1$ (conservation)', color='#377eb8')
    ax.bar(x + 0.2, o3_rates, 0.4, label='$O_3$ (B-lift)', color='#984ea3')
    ax.set_xticks(x)
    ax.set_xticklabels(POLICIES)
    ax.set_ylabel("Pass rate")
    ax.set_ylim(0, 1.1)
    ax.axhline(1.0, color='green', ls=':', lw=0.8, alpha=0.5)
    ax.set_title("Observable pass rates\n(across 5 seeds)", fontsize=10)
    ax.legend(fontsize=8, loc='lower left')
    ax.grid(alpha=0.3, axis='y')

    # ── Row 1: per-seed MI for Random policy (the informative case) ─────
    ax = fig.add_subplot(gs[1, 0])
    rs_random = policy_results["random"]
    seeds_used = [r["meta"]["seed"] for r in rs_random]
    mi_pool   = [r["O2"]["O2_MI_pooled"]   for r in rs_random]
    mi_tmp    = [r["O2"]["O2_MI_temporal"] for r in rs_random]
    mi_sp     = [r["O2"]["O2_MI_spatial"]  for r in rs_random]
    x = np.arange(len(seeds_used))
    width = 0.27
    ax.bar(x - width, mi_pool, width, label='pooled', color='#377eb8')
    ax.bar(x,         mi_tmp,  width, label='temporal', color='#ff7f00')
    ax.bar(x + width, mi_sp,   width, label='spatial', color='#4daf4a')
    ax.set_xticks(x)
    ax.set_xticklabels(seeds_used)
    ax.set_xlabel("seed")
    ax.set_ylabel("MI (bits)")
    ax.set_title("Random policy: MI by seed\n(noise floor, lower = more independent)",
                 fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, axis='y')

    # Total agentive events per seed (sanity)
    ax = fig.add_subplot(gs[1, 1])
    for pol in ["scripted", "random"]:
        rs = policy_results[pol]
        ne = [r["run_summary"]["n_agentive_events"] for r in rs]
        sd = [r["meta"]["seed"] for r in rs]
        ax.plot(sd, ne, 'o-', color=pol_colors[pol], label=pol, ms=8)
    ax.set_xlabel("seed")
    ax.set_ylabel("# Agentive events")
    ax.set_title("Agentive events per run\n(consistency across seeds)",
                 fontsize=10)
    ax.set_yscale('log')
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # χ-map empirical distribution from random runs
    ax = fig.add_subplot(gs[1, 2])
    choice_counts = {c: 0 for c in m.CHOICES_C4}
    for r in policy_results["random"]:
        for c, n in r["agentive_breakdown"]["by_choice"].items():
            choice_counts[c] += n
    total_choices = sum(choice_counts.values())
    fracs = [choice_counts[c] / total_choices for c in m.CHOICES_C4]
    expected = [0.25] * 4
    x = np.arange(len(m.CHOICES_C4))
    ax.bar(x - 0.2, fracs, 0.4, label='observed', color='#4daf4a')
    ax.bar(x + 0.2, expected, 0.4, label='expected (uniform)', color='gray', alpha=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels([c[:5] for c in m.CHOICES_C4])
    ax.set_ylabel("fraction")
    ax.set_title(f"Random-policy choice distribution\n(N={total_choices} events)",
                 fontsize=10)
    ax.axhline(0.25, color='black', ls=':', lw=0.5, alpha=0.5)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, axis='y')

    # ── Row 2: Part 2 convergence + Part 2 long-run validation ──────────
    snaps = part2.get("snapshot_convergence", [])
    if snaps:
        sw      = [s["sweeps_so_far"]   for s in snaps]
        ne      = [s["n_agentive"]      for s in snaps]
        mi_pool = [s["MI_pooled"]       for s in snaps]
        mi_tmp  = [s["MI_temporal"]     for s in snaps]
        mi_sp   = [s["MI_spatial"]      for s in snaps]

        ax = fig.add_subplot(gs[2, 0])
        ax.plot(ne, mi_pool, 'o-', color='#377eb8', label='pooled', ms=8)
        ax.plot(ne, mi_tmp,  's-', color='#ff7f00', label='temporal', ms=8)
        ax.plot(ne, mi_sp,   '^-', color='#4daf4a', label='spatial', ms=8)
        ax.set_xlabel("# Agentive events (cumulative)")
        ax.set_ylabel("MI (bits)")
        ax.set_xscale('log')
        ax.set_title("MI convergence vs sample size\n(uniform Random policy)",
                     fontsize=10)
        ax.axhline(m._chi_map_intrinsic_mi(), color='gray', ls='--', lw=0.8,
                   label=f'χ-baseline {m._chi_map_intrinsic_mi():.3f}')
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3, which='both')

        ax = fig.add_subplot(gs[2, 1])
        ax.plot(sw, mi_pool, 'o-', color='#377eb8', label='pooled', ms=8)
        ax.plot(sw, mi_tmp,  's-', color='#ff7f00', label='temporal', ms=8)
        ax.plot(sw, mi_sp,   '^-', color='#4daf4a', label='spatial', ms=8)
        ax.set_xlabel("sweep")
        ax.set_ylabel("MI (bits)")
        ax.set_title("MI vs sweep count\n(linear scale)",
                     fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3)

    # Summary table panel
    ax = fig.add_subplot(gs[2, 2])
    ax.axis('off')

    # Build summary text
    lines = ["KEY FINDINGS:", ""]
    pol_summaries = []
    for pol in POLICIES:
        rs = policy_results[pol]
        if not rs: continue
        mip = [r["O2"]["O2_MI_pooled"] for r in rs]
        o1 = [r["O1"]["spontaneous_conservation_holds"] for r in rs]
        o3 = [r["O3"]["B_consistency_holds"] for r in rs]
        ne = [r["run_summary"]["n_agentive_events"] for r in rs]
        pol_summaries.append(
            f"{pol:>11}: O1 {sum(o1)}/5  O3 {sum(o3)}/5\n"
            f"             events  µ={np.mean(ne):.0f}  σ={np.std(ne):.0f}\n"
            f"             MI_pool µ={np.mean(mip):.4f} σ={np.std(mip):.4f}"
        )
    lines.extend(pol_summaries)
    lines.append("")
    if snaps:
        lines.append(f"Convergence (N=500, Random):")
        lines.append(f"   sweep 50  → MI_pool={snaps[0]['MI_pooled']:.4f}")
        lines.append(f"   sweep 400 → MI_pool={snaps[-1]['MI_pooled']:.4f}")

    ax.text(0.0, 1.0, '\n'.join(lines), family='monospace', fontsize=8.5,
            verticalalignment='top', transform=ax.transAxes)

    out = os.path.join(OUT_DIR, "stress_results.png")
    plt.savefig(out, dpi=120, bbox_inches='tight')
    print(f"\n  Plot saved: {out}")
    return out


# ============================================================================
# MAIN
# ============================================================================
def main():
    t_global = time.time()
    print("CRF V21.4 ChargeTracker — Stress Test (TASK-ZC02 production scale)")
    print(f"  Output dir: {OUT_DIR}")

    part1_results = part1_matrix()
    part2 = part2_convergence()

    summary = aggregate(part1_results, part2)
    with open(os.path.join(OUT_DIR, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2, default=str)
    print_summary(summary)

    plot_path = make_plots(part1_results, part2)

    elapsed_total = time.time() - t_global
    print(f"\n  Total stress test time: {elapsed_total/60:.1f} min")


if __name__ == "__main__":
    main()
