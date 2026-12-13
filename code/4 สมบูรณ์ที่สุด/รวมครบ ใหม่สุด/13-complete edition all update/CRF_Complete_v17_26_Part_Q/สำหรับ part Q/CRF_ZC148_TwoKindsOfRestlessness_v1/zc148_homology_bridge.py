"""
===============================================================================
  ZC148 Homology Bridge — node-phase de-sync  <->  sector-phase de-sync
===============================================================================
  TASK: test whether the node-population de-sync (Kuramoto r, OBS-ZC123-02)
  and the sector-phase de-sync (N_I3 on C^3 (x) C^5, ZC141/ZC147) share a
  generator, i.e. whether the ZC147 homology (PM-ZC147-02) can lift from
  structural resemblance to E4 second-domain identity.

  This is the ONE legitimate line (per council): we do NOT hand-set a
  phase-selection law. We take the corpus's own node dynamics (alignment
  flow + firing-driven re-randomisation, OBS-ZC123-02) UNTOUCHED, build the
  sector state FROM the node phases via a fixed, declared lift, and ask
  whether de-sync on the node side produces N_I3 on the sector side.

  --------------------------------------------------------------------------
  PRE-COMMITTED KILL-CONDITIONS (PWA-19 — declared before any number seen):
    K1. No directional correlation: if node de-sync (low r) does NOT track
        high N_I3 systematically (need negative corr(r, N_I3), |corr|
        meaningful, consistent across seeds) -> homology DIES.
    K2. Weld artifact: if a NEUTRAL lift (shuffle node->sector assignment,
        destroying the physical correspondence) reproduces the SAME
        correlation, the correlation was planted by our construction, not
        by shared structure -> DIES.
    K3. Decouple survival: if the relationship persists when node dynamics
        and sector phase are made independent (phase-scrambled control),
        it is spurious -> DIES.
    PASS = negative corr present under the physical lift (K1 ok),
           ABSENT under neutral-shuffle lift (K2 ok),
           ABSENT under decoupled control (K3 ok).
  --------------------------------------------------------------------------

  Provenance (read in source, PWA-4):
    - OBS-ZC123-02 (Part O): Phi-update is pure alignment flow; only
      disordering source is firing-driven re-randomisation; de-sync is
      R-activity-maintained. r = |(1/n) sum_m e^{i Phi_m}|, n=8.
      K_c = (2/pi) sigma_Omega ~ 0.064. corr(K_eff/K_c, r) = -0.905.
    - ZC141 (zc141_main.py): N_I3(rho) = N(rho) - N(Re rho) on C^3 (x) C^5.
      real state -> N_I3 = 0 exactly; complex -> N_I3 > 0.
    - ZC147: generative tool = relative phase across the d_s|n_m cut;
      uniform phase -> 0; the cut is necessary; homology to node de-sync
      held at PM-ZC147-02 (structural, not identity).

  Gauge: T-canonical (d_s=3, n_m=5, D=15, n=8).
  CRF-Specific Lock: not touched. numpy-only, standalone (no V21_3 dep).
===============================================================================
"""
from __future__ import annotations
import numpy as np

# ---- T-canonical constants -------------------------------------------------
D_S, N_M, D = 3, 5, 15          # sector dims: C^3 (x) C^5 = C^15
N_NODES = 8                      # n = 8 phase oscillators (Kuramoto field)

# ===========================================================================
#  SECTOR SIDE  (ZC141 machinery, reproduced numpy-only)
# ===========================================================================
def pt_neg(rho, dA=D_S, dB=N_M):
    """Negativity via partial transpose on factor B (the n_m=5 sector)."""
    R = rho.reshape(dA, dB, dA, dB).transpose(0, 3, 2, 1).reshape(dA*dB, dA*dB)
    ev = np.linalg.eigvalsh((R + R.conj().T) / 2)
    return float(np.sum(np.abs(ev[ev < 0])))

def Re_layer(rho):
    """What the REAL generative layer can store (ZC141)."""
    return (rho + rho.conj()) / 2

def N_I3(rho):
    """I_3-irreducible negativity (ZC141). real rho -> 0 exactly."""
    return pt_neg(rho) - pt_neg(Re_layer(rho))

# ===========================================================================
#  NODE SIDE  (OBS-ZC123-02 dynamics, reproduced faithfully)
# ===========================================================================
def kuramoto_order(phi):
    """r = |(1/n) sum_m e^{i phi_m}|  -- how synchronised the population is."""
    return float(np.abs(np.mean(np.exp(1j * phi))))

def evolve_node_field(omega, K, n_sweeps, fire_rate, rng, dt=0.05):
    """
    Corpus node dynamics (OBS-ZC123-02):
      Phi-update = pure alignment flow (Kuramoto coupling K),
      the ONLY disordering source = firing-driven re-randomisation.
    fire_rate scales the R-event activity. High fire_rate keeps the field
    de-synced (possibility regime); low fire_rate lets it order by default.
    Returns final phi and the trajectory of r.
    """
    n = len(omega)
    phi = rng.uniform(0, 2*np.pi, n)
    r_traj = []
    for _ in range(n_sweeps):
        # alignment flow (Kuramoto)
        z = np.mean(np.exp(1j * phi))
        r = np.abs(z); psi = np.angle(z)
        phi = phi + dt * (omega + K * r * np.sin(psi - phi))
        # firing-driven re-randomisation (the sole disorder source)
        n_fire = rng.poisson(fire_rate * n)
        if n_fire > 0:
            idx = rng.choice(n, size=min(n_fire, n), replace=False)
            phi[idx] = rng.uniform(0, 2*np.pi, len(idx))
        phi = np.mod(phi, 2*np.pi)
        r_traj.append(kuramoto_order(phi))
    return np.mod(phi, 2*np.pi), np.array(r_traj)

# ===========================================================================
#  THE LIFT  node phases (n=8)  -->  sector state on C^3 (x) C^5
# ===========================================================================
# The n=8 node field is the I_3-eigenspace dimension (ZC147: 8-dim I_3 split).
# We lift the 8 node phases onto the D=15 sector amplitudes via a FIXED,
# DECLARED map: amplitude magnitudes come from a seed-fixed real template
# (so the *only* thing the node field controls is PHASE). This isolates the
# question: does node-phase de-sync induce sector-phase relativity (N_I3)?

def lift_physical(phi_nodes, base_mag, node_to_sector):
    """
    Physical lift: sector amplitude k gets phase = phi of its assigned node.
    Two sector amplitudes assigned to DIFFERENT nodes carry a RELATIVE phase
    exactly when those nodes are out of sync. This is the homology channel.
    """
    phases = phi_nodes[node_to_sector]         # length-15 phase vector
    psi = base_mag * np.exp(1j * phases)
    psi = psi / np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

def make_node_to_sector(rng):
    """Assign each of 15 sector amplitudes to one of 8 nodes. Fixed per run.
    Spread across d_s and n_m so the cut sees multiple nodes on each side."""
    # deterministic-ish spread: ensures both factors sample several nodes
    assign = np.array([k % N_NODES for k in range(D)])
    rng.shuffle(assign)
    return assign

# ===========================================================================
#  EXPERIMENT
# ===========================================================================
def run_condition(fire_rate, seed, n_sweeps=400, K=0.3, lift="physical"):
    """One run: evolve node field at a given activity level, lift to sector,
    measure (mean late-era r, N_I3)."""
    rng = np.random.default_rng(seed)
    sigma_Omega = 0.2
    omega = rng.normal(0, sigma_Omega, N_NODES)
    base_mag = np.abs(rng.standard_normal(D)) + 0.3   # fixed magnitude template
    node_to_sector = make_node_to_sector(rng)

    phi, r_traj = evolve_node_field(omega, K, n_sweeps, fire_rate, rng)
    r_late = float(np.mean(r_traj[-100:]))            # settled order parameter

    if lift == "physical":
        rho = lift_physical(phi, base_mag, node_to_sector)
    elif lift == "shuffle":
        # K2 control: destroy node->sector correspondence AFTER evolution
        shuffled = node_to_sector.copy(); rng.shuffle(shuffled)
        rho = lift_physical(phi, base_mag, shuffled)
    elif lift == "decouple":
        # K3 control: replace evolved phases with fresh independent phases
        phi_indep = rng.uniform(0, 2*np.pi, N_NODES)
        rho = lift_physical(phi_indep, base_mag, node_to_sector)
    else:
        raise ValueError(lift)

    return r_late, N_I3(rho)

def sweep_activity(lift, seeds, fire_rates):
    """Across fire_rates (activity levels) and seeds, collect (r, N_I3)."""
    rs, nis = [], []
    for fr in fire_rates:
        for sd in seeds:
            r, ni = run_condition(fr, seed=sd, lift=lift)
            rs.append(r); nis.append(ni)
    return np.array(rs), np.array(nis)

def corr(a, b):
    if np.std(a) < 1e-12 or np.std(b) < 1e-12:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])

# ===========================================================================
#  MAIN
# ===========================================================================
def main():
    print("=" * 76)
    print("  ZC148 Homology Bridge  —  node-desync (r)  vs  sector N_I3")
    print("  E4 second-domain test for PM-ZC147-02  (T-canonical d_s=3,n_m=5,n=8)")
    print("=" * 76)

    seeds = list(range(30))
    # activity ladder: high fire_rate = de-synced (possibility), low = ordered
    fire_rates = [0.0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8]

    print("\n--- CONDITION 1: PHYSICAL lift (the homology channel) ---")
    r_phys, ni_phys = sweep_activity("physical", seeds, fire_rates)
    c_phys = corr(r_phys, ni_phys)
    print(f"  samples: {len(r_phys)}")
    print(f"  r range:    [{r_phys.min():.3f}, {r_phys.max():.3f}]")
    print(f"  N_I3 range: [{ni_phys.min():.4f}, {ni_phys.max():.4f}]")
    print(f"  corr(r, N_I3) = {c_phys:+.4f}   <-- want NEGATIVE (desync->N_I3)")

    print("\n--- CONDITION 2: SHUFFLE lift (K2 weld control) ---")
    print("     node->sector map scrambled AFTER evolution; if corr survives,")
    print("     it was planted by construction, not shared structure.")
    r_shuf, ni_shuf = sweep_activity("shuffle", seeds, fire_rates)
    c_shuf = corr(r_shuf, ni_shuf)
    print(f"  corr(r, N_I3) = {c_shuf:+.4f}   <-- want ~0 (weld absent)")

    print("\n--- CONDITION 3: DECOUPLE lift (K3 spurious control) ---")
    print("     sector phases replaced by fresh independent phases; node")
    print("     dynamics and sector phase made independent.")
    r_dec, ni_dec = sweep_activity("decouple", seeds, fire_rates)
    c_dec = corr(r_dec, ni_dec)
    print(f"  corr(r, N_I3) = {c_dec:+.4f}   <-- want ~0 (not spurious)")

    # binned means for the physical channel (readability)
    print("\n--- Physical channel: N_I3 by activity level (mean over seeds) ---")
    print(f"  {'fire_rate':>10} {'mean r':>10} {'mean N_I3':>12}")
    for fr in fire_rates:
        rr, nn = [], []
        for sd in seeds:
            r, ni = run_condition(fr, seed=sd, lift="physical")
            rr.append(r); nn.append(ni)
        print(f"  {fr:>10.2f} {np.mean(rr):>10.3f} {np.mean(nn):>12.4f}")

    # ---- verdict against pre-committed kill-conditions --------------------
    print("\n" + "=" * 76)
    print("  VERDICT (against pre-committed kill-conditions)")
    print("=" * 76)
    K1 = c_phys < -0.3
    K2 = abs(c_shuf) < 0.15
    K3 = abs(c_dec) < 0.15
    print(f"  K1  directional corr present (physical corr<-0.3): "
          f"{'PASS' if K1 else 'FAIL'}  ({c_phys:+.4f})")
    print(f"  K2  weld absent under shuffle (|corr|<0.15):       "
          f"{'PASS' if K2 else 'FAIL'}  ({c_shuf:+.4f})")
    print(f"  K3  not spurious under decouple (|corr|<0.15):     "
          f"{'PASS' if K3 else 'FAIL'}  ({c_dec:+.4f})")
    allpass = K1 and K2 and K3
    print("-" * 76)
    if allpass:
        print("  RESULT: E4 second-domain SUPPORTED. Node de-sync and sector")
        print("  de-sync share a directional generator that survives both")
        print("  controls. PM-ZC147-02 homology can advance toward identity.")
    else:
        print("  RESULT: E4 second-domain NOT met. Homology remains structural")
        print("  resemblance (PM-ZC147-02 stands). This is a sharp negative")
        print("  result, itself a positive finding.")
    print("=" * 76)
    return dict(c_phys=c_phys, c_shuf=c_shuf, c_dec=c_dec,
                K1=K1, K2=K2, K3=K3, allpass=allpass)

if __name__ == "__main__":
    main()
