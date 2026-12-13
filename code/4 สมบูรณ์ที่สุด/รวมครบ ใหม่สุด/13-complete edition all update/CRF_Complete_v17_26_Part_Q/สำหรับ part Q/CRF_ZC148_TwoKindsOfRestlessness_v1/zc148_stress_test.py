"""
ZC148 Homology Bridge — Stress Test Round 2
=============================================
Two extensions requested: (1) push K higher to probe the r->1 boundary,
(2) try a different, better-motivated lift.

STRESS 1 — K-sweep at fire_rate=0 (max coupling, zero disorder): does N_I3
  stay flat all the way to near-total lock (r->0.99+), or is there a
  threshold where it collapses? Pre-registered expectation: N_I3 should
  stay ~0.2 until r is extremely close to 1, because N_I3=0 requires the
  amplitude phases to be EXACTLY equal (a measure-zero corner), not just
  "mostly aligned."

STRESS 2 — Cut-respecting lift: the original scattergun lift (15 amplitudes
  -> 8 nodes via k%8) mixes within-side phase spread with across-cut phase
  spread, which may explain why K1 failed — the signal was diluted by noise
  irrelevant to the cut. n=8 splits NATURALLY as 3+5 (d_s + n_m, matching
  T-canonical). New lift: nodes 0-2 carry the 3 d_s phases, nodes 3-7 carry
  the 5 n_m phases; amplitude(a,b) phase = phi_ds[a] - phi_nm[b] (exactly
  the cut-relative phase). New node-side metric r_pairs = order parameter
  of THESE 15 induced differences directly, rather than generic population
  r. This is the metric that should homologize with N_I3 if anything does.
  Same three-way control structure (physical / shuffle / decouple) applies.
"""
import numpy as np
from zc148_homology_bridge import (
    D_S, N_M, D, N_NODES, N_I3, kuramoto_order, evolve_node_field, corr
)

# ===========================================================================
# STRESS 1: K-sweep toward full lock
# ===========================================================================
def lift_scattergun(phi_nodes, base_mag, node_to_sector):
    phases = phi_nodes[node_to_sector]
    psi = base_mag * np.exp(1j * phases)
    psi = psi / np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

def stress1_k_sweep(seeds, K_values, n_sweeps=800):
    print("=" * 76)
    print("  STRESS 1: K-sweep at fire_rate=0 -- probing the r->1 boundary")
    print("=" * 76)
    print(f"  {'K':>8} {'mean r':>10} {'max r':>10} {'mean N_I3':>12} {'min N_I3':>12}")
    rows = []
    for K in K_values:
        rs, nis = [], []
        for sd in seeds:
            rng = np.random.default_rng(sd)
            omega = rng.normal(0, 0.2, N_NODES)
            base_mag = np.abs(rng.standard_normal(D)) + 0.3
            assign = np.array([k % N_NODES for k in range(D)]); rng.shuffle(assign)
            phi, r_traj = evolve_node_field(omega, K, n_sweeps, fire_rate=0.0, rng=rng)
            r_late = float(np.mean(r_traj[-50:]))
            rho = lift_scattergun(phi, base_mag, assign)
            rs.append(r_late); nis.append(N_I3(rho))
        rows.append((K, np.mean(rs), np.max(rs), np.mean(nis), np.min(nis)))
        print(f"  {K:>8.2f} {np.mean(rs):>10.4f} {np.max(rs):>10.4f} "
              f"{np.mean(nis):>12.4f} {np.min(nis):>12.4f}")
    return rows

# ===========================================================================
# STRESS 2: Cut-respecting lift (natural 3+5=8 split)
# ===========================================================================
def lift_cut(phi_nodes, base_mag):
    """nodes[0:3] -> d_s phases; nodes[3:8] -> n_m phases.
    amplitude(a,b) phase = phi_ds[a] - phi_nm[b]  (the cut-relative phase)."""
    phi_ds = phi_nodes[:D_S]
    phi_nm = phi_nodes[D_S:D_S + N_M]
    phase_grid = phi_ds[:, None] - phi_nm[None, :]      # (3,5)
    phases = phase_grid.reshape(D)                       # row-major = (a,b)
    psi = base_mag * np.exp(1j * phases)
    psi = psi / np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

def r_pairs_metric(phi_nodes):
    phi_ds = phi_nodes[:D_S]
    phi_nm = phi_nodes[D_S:D_S + N_M]
    diffs = (phi_ds[:, None] - phi_nm[None, :]).reshape(-1)
    return float(np.abs(np.mean(np.exp(1j * diffs))))

def run_cut_condition(fire_rate, seed, n_sweeps, K, mode):
    rng = np.random.default_rng(seed)
    omega = rng.normal(0, 0.2, N_NODES)
    base_mag = np.abs(rng.standard_normal(D)) + 0.3
    phi, r_traj = evolve_node_field(omega, K, n_sweeps, fire_rate, rng)
    r_pairs = r_pairs_metric(phi)          # ALWAYS from the true evolved trajectory

    if mode == "physical":
        rho = lift_cut(phi, base_mag)
    elif mode == "shuffle":
        # K2': scramble which physical oscillators feed the d_s/n_m split
        # used to BUILD psi, decoupling it from the split used to compute r_pairs
        perm = rng.permutation(N_NODES)
        rho = lift_cut(phi[perm], base_mag)
    elif mode == "decouple":
        # K3': psi built from fresh independent phases, unrelated to the
        # evolved trajectory that produced r_pairs
        phi_indep = rng.uniform(0, 2*np.pi, N_NODES)
        rho = lift_cut(phi_indep, base_mag)
    else:
        raise ValueError(mode)
    return r_pairs, N_I3(rho)

def stress2_cut_lift(seeds, fire_rates, n_sweeps=400, K=0.3):
    print("\n" + "=" * 76)
    print("  STRESS 2: Cut-respecting lift (3+5=8 natural split)")
    print("=" * 76)
    results = {}
    for mode in ["physical", "shuffle", "decouple"]:
        rp, ni = [], []
        for fr in fire_rates:
            for sd in seeds:
                r, n = run_cut_condition(fr, sd, n_sweeps, K, mode)
                rp.append(r); ni.append(n)
        rp, ni = np.array(rp), np.array(ni)
        c = corr(rp, ni)
        results[mode] = (rp, ni, c)
        print(f"  [{mode:>9}] r_pairs range [{rp.min():.3f},{rp.max():.3f}]  "
              f"N_I3 range [{ni.min():.4f},{ni.max():.4f}]  corr = {c:+.4f}")

    print("\n  --- physical channel: N_I3 by activity level ---")
    print(f"  {'fire_rate':>10} {'mean r_pairs':>13} {'mean N_I3':>12}")
    for fr in fire_rates:
        rp, ni = [], []
        for sd in seeds:
            r, n = run_cut_condition(fr, sd, n_sweeps, K, "physical")
            rp.append(r); ni.append(n)
        print(f"  {fr:>10.2f} {np.mean(rp):>13.4f} {np.mean(ni):>12.4f}")

    c_phys = results["physical"][2]
    c_shuf = results["shuffle"][2]
    c_dec = results["decouple"][2]
    K1 = c_phys < -0.3
    K2 = abs(c_shuf) < 0.15
    K3 = abs(c_dec) < 0.15
    print("\n  VERDICT (cut-respecting lift):")
    print(f"    K1'' directional (physical<-0.3): {'PASS' if K1 else 'FAIL'} ({c_phys:+.4f})")
    print(f"    K2'' weld absent (|shuffle|<0.15): {'PASS' if K2 else 'FAIL'} ({c_shuf:+.4f})")
    print(f"    K3'' not spurious (|decouple|<0.15): {'PASS' if K3 else 'FAIL'} ({c_dec:+.4f})")
    print(f"    ALL PASS: {K1 and K2 and K3}")
    return results

if __name__ == "__main__":
    seeds = list(range(30))
    K_values = [0.1, 0.3, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0]
    stress1_k_sweep(seeds, K_values)

    fire_rates = [0.0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8]
    stress2_cut_lift(seeds, fire_rates)
