"""
CRF_Hybrid_V23_0_SectorBridge.py
=================================
Engine version V23.0 "Sector Bridge" — LEVEL A (Canonical), ratified by
the author July 2026 under Manifest v2.3 Rule 8-bis (registry row 7;
criteria 1-5: see CRF_V23_Promotion_C1_Report_v1.md, incl. PM-C1-01 scar).
Frozen: dynamics changes prohibited; evolution by branching only.
V21.5 is NOT superseded (baseline/comparand, No-Loss).
[History below preserved verbatim from the level-B era:]
Engine version V23.0 "Sector Bridge" — LEVEL B (Experimental) under
[July 2026, C1 probe session: output-only addition record='omega_nodes'
 (per-node Omega at snap sweeps; consumes no RNG); BRIDGE-1 re-verified
 PASS after the addition, both mass laws, this container.]
Manifest v2.3 Rule 8-bis. NOT canonical. Outputs are capped at
OBS-with-fence until promotion (five criteria + author ratification).

Named for THM-ZC114-01 (The Sector Bridge), the structural license for
face-resolved dynamics.

LINEAGE (PWA-4)
---------------
- Dynamics: verbatim from CRF_Hybrid_V21_5_LoopRestored.py (ratified A),
  which is itself the zc170_tau/V21.3 lineage + the V18 coherence bridge.
- Architecture philosophy: CRF_Hybrid_V21_4_chargetracker.py (ratified A,
  charge face) — strictly additive default, separate RNG concerns,
  declared "what this engine cannot test".

DECLARED DIFFS vs V21.5 (Rule 8-bis criterion 4 — the complete list)
--------------------------------------------------------------------
1. topology='flat' (DEFAULT): ZERO dynamics diff. The sweep loop is
   line-for-line V21.5 and consumes the RNG stream in the identical
   order. Face observables are deterministic functions of state and
   draw nothing. Output must be BIT-IDENTICAL to V21.5 (BRIDGE-1).
2. topology='crt': exactly ONE dynamics site differs — the Born
   resolution of a firing node:
     V21.5 : P[i] = Dirichlet((tgt + eps0)/eps0)          [one 8-dim draw]
     V23   : per-face draws
             p3 = Dirichlet((tgt3/T3 + eps0)/eps0)        [3-dim draw]
             p5 = Dirichlet((tgt5/T5 + eps0)/eps0)        [5-dim draw]
             P[i] = concat(W3 * p3, W5 * p5)
     with the face weights (W3, W5) set by crt_transfer:
       'neighbor' : (W3,W5) = (T3,T5) from tgt — cross-face flow at
                    R-events follows the neighbourhood mean (canonical-like)
       'conserve' : (W3,W5) = node's OWN pre-fire face weights — face
                    weight is a conserved charge at R-events. This is the
                    P-space analogue of V21.4's Spontaneous-mode dQ = 0.
   Nothing else differs. Phase law, firing rule, mass laws, noise
   injection: untouched.

STRUCTURAL FENCE — THE TWO STRUCTURES (do not conflate; sigma_Omega species)
----------------------------------------------------------------------------
This engine implements the ADDITIVE face partition of the n = 8 P-dims:
    dims 0..2  -> space face  (d_s = 3)
    dims 3..7  -> matter face (n_m = 5)     (3 + 5 = 8)
This is NOT the multiplicative CRT isomorphism
    C[Z_15] ~ C[Z_3] (x) C[Z_5]             (3 x 5 = 15),
which lives at the GROUP level and is already carried, correctly, by the
node-level charges (Q_3, Q_5) of V21.4. The two structures are related
through phi(15) = 8 = n but are different mathematical objects. Any claim
that welds one to the other without a derivation is a category transplant
(the sigma_Omega scar species) and is fenced out of this engine's outputs.
Nothing here hard-codes phi(15) as a cost, weight, or coupling: face
structure enters only through the partition of indices and the resolution
site above. Whatever cross-face behaviour appears is MEASURED, not imposed.

BUILT-IN FALSIFIERS (all deterministic; reported every run)
-----------------------------------------------------------
F1  MI_dom(3;5): mutual information (bits) between argmax of the space
    face and argmax of the matter face across nodes (3x5 contingency —
    the P-space mirror of V21.4's O_2, FIND-DC02 noise floor 0.003 bits).
    Fence: flat-mode MI is the null; crt-mode MI is read against it, never
    against zero.
F2  KL chain-rule decomposition (exact identity):
      KL(P_i||P_j) = KL_fw + W3_i*KL(p3_i||p3_j) + W5_i*KL(p5_i||p5_j)
    reported as mean shares (cross-face share = KL_fw share).
F3  Face-weight drift: mean |dW3| per R-event, per mode. In 'conserve'
    this must be 0 by construction (self-check, PWA-24); in 'neighbor'
    and 'flat' it is a measured rate.

WHAT THIS ENGINE CANNOT TEST (V21.4 §5.4 style)
-----------------------------------------------
- It cannot show that the 3+5 partition is PREFERRED: the partition is
  chosen by index convention, and in flat mode all 8 dims are exchangeable
  — any measured face asymmetry in flat mode is a finite-size/seed effect
  by symmetry, and is reported only as an instrument null.
- It cannot derive cross-face coupling costs (phi(15) or otherwise); it
  can only measure cross-face shares under each declared mode.
- Level B: no output of this engine may be promoted past OBS-with-fence,
  and no value it produces may be matched to corpus constants on
  numerical proximity (DEF-RN06).

STANDING PROTOCOL (inherited, mandatory)
----------------------------------------
- DEF-ZC175-01: r0 recorded per run; condition on it in timing analyses.
- PWA-30: no small fixed seed sets across N-scans; legacy {12345,999,777}
  is a known shared fingerprint.
- PWA-19/24: pre-commit kill conditions; audit instrument before reading.

CONSTANT PROVENANCE (Manifest v2.3 Reference Policy item 5)
-----------------------------------------------------------
- d_s = 3, n_m = 5, n = 8 (the 3+5 index partition below): INHERITED from a
  closed result. d_s = 3 is a crystallised dynamical outcome, not a parameter:
  pre-ZC GeomLock / NodeLifecycle v3 / Isotropic8D lineage -> re-confirmed
  ZC123 and V20.6 (headline 3D emergence re-run and standing; only the V20.6
  sigma cell was corrupt, see V20_6_Erratum_v1) -> independently locked
  cross-domain by the Trinity of 21 (Z_15 pairing count = Killing-form entries
  of so(3,1) = complexity weight w_1 = 21 at d_s = 3, and at no neighbouring
  dimension; ZC136 two-window identity). Downstream tools INHERIT it; a tool
  that re-derives it each run would be re-opening a closed result. PWA-23
  forbids testing structural claims at d_s != 3 (dynamically unproducible).
  Scar: PM-V23-01 (this constant was once misread as a fed-in parameter).
- EPS0 = |I_EFF - ln2|, D0, KAPPA: inherited verbatim from V21.5 (ratified A);
  unchanged here by construction (BRIDGE-1).
- Face weights (W3, W5): NOT constants — measured per node, per mode.
  Nothing in this engine hard-codes phi(15) as a cost, weight, or coupling.

BRIDGE PROTOCOL (pre-committed before first run of this file)
-------------------------------------------------------------
BRIDGE-1 (kill): run(topology='flat') must be BIT-IDENTICAL to
  V21_5.run() for (N=100, k=20, gain=8, seed=2000, budget=400), both
  mass_laws: r0 equal, fano_neff equal, final_omega max|diff| == 0.0,
  omega_snaps equal. Any nonzero diff => this file FAILS and may not be
  used for anything until repaired.
SMOKE-CRT: both crt_transfer modes complete without error and report
  F1/F2/F3. No claims.

API
---
run(N, k, gain, seed, budget, mass_law='count'|'coherence',
    topology='flat'|'crt', crt_transfer='neighbor'|'conserve',
    record=('r0','omega','fires','faces'))
"""
import numpy as np

EPS   = 1e-8
LN2   = np.log(2)
I_EFF = 0.7007
EPS0  = abs(I_EFF - LN2)
D0    = 0.9403
KAPPA = 0.15

# Face partition by index convention (see STRUCTURAL FENCE above).
F3_SL = slice(0, 3)   # space face  (d_s = 3 dims)
F5_SL = slice(3, 8)   # matter face (n_m = 5 dims)


# ---------------------------------------------------------------------------
# Deterministic face observables (consume NO randomness — BRIDGE-1 safety)
# ---------------------------------------------------------------------------
def _mi_dom_bits(P):
    """F1: MI (bits) between argmax(space face) and argmax(matter face)."""
    a = np.argmax(P[:, F3_SL], axis=1)          # 3 states
    b = np.argmax(P[:, F5_SL], axis=1)          # 5 states
    N = len(a)
    joint = np.zeros((3, 5))
    for i in range(N):
        joint[a[i], b[i]] += 1.0
    joint /= N
    pa = joint.sum(axis=1, keepdims=True)
    pb = joint.sum(axis=0, keepdims=True)
    with np.errstate(divide='ignore', invalid='ignore'):
        t = joint * np.log2(joint / (pa @ pb))
    return float(np.nansum(t))


def _kl_shares(P, idx):
    """F2: mean shares of the exact chain-rule KL decomposition over the
    k-NN graph edges (i -> its neighbours). Returns (fw, f3, f5) shares."""
    W3 = P[:, F3_SL].sum(axis=1)
    W5 = 1.0 - W3
    p3 = P[:, F3_SL] / np.maximum(W3[:, None], EPS)
    p5 = P[:, F5_SL] / np.maximum(W5[:, None], EPS)
    tot_fw = tot_3 = tot_5 = 0.0
    n_edges = 0
    for i in range(P.shape[0]):
        for j in idx[i]:
            kfw = (W3[i] * np.log((W3[i] + EPS) / (W3[j] + EPS))
                   + W5[i] * np.log((W5[i] + EPS) / (W5[j] + EPS)))
            k3 = float(np.sum(p3[i] * np.log((p3[i] + EPS) / (p3[j] + EPS))))
            k5 = float(np.sum(p5[i] * np.log((p5[i] + EPS) / (p5[j] + EPS))))
            tot_fw += max(kfw, 0.0)
            tot_3  += W3[i] * max(k3, 0.0)
            tot_5  += W5[i] * max(k5, 0.0)
            n_edges += 1
    tot = tot_fw + tot_3 + tot_5
    if tot <= 0:
        return (0.0, 0.0, 0.0)
    return (tot_fw / tot, tot_3 / tot, tot_5 / tot)


# ---------------------------------------------------------------------------
def run(N, k, gain, seed, budget, mass_law='count',
        topology='flat', crt_transfer='neighbor',
        record=('r0', 'omega', 'fires', 'faces'),
        omega_snap_sweeps=(50, 100, 200, 399),
        face_snap_sweeps=(0, 50, 100, 200, 399)):
    """topology='flat': line-for-line V21.5 (BIT-IDENTICAL, BRIDGE-1).
    topology='crt'   : the ONE declared resolution-site diff (see header).
    """
    assert topology in ('flat', 'crt')
    assert crt_transfer in ('neighbor', 'conserve')
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    r0 = float(abs(np.mean(np.exp(1j * Phi))))          # DEF-ZC175-01
    w = np.zeros(N)
    lt = np.zeros(N)
    rows = np.arange(N)[:, None]
    fire_times = [[] for _ in range(N)] if 'fires' in record else None
    omega_snaps = {}
    face_snaps = {}
    fw_drift_sum, fw_drift_n = 0.0, 0            # F3 accumulator

    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]
        dPhi = Phi[idx] - Phi[:, None]

        if mass_law == 'coherence':
            w += np.maximum(np.sum(np.cos(dPhi) * Knb, axis=1), 0.0)
            mass = 1.0 + KAPPA * w
        else:
            mass = 1.0 + KAPPA * lt

        # face snapshot BEFORE this sweep's noise/fires, on first sweep only;
        # later snapshots taken at end of sweep (deterministic, no RNG use)
        if 'faces' in record and s == 0 and 0 in face_snap_sweeps:
            face_snaps[0] = {
                "W3_mean": float(P[:, F3_SL].sum(axis=1).mean()),
                "W3_std":  float(P[:, F3_SL].sum(axis=1).std()),
                "MI_dom_bits": _mi_dom_bits(P),
                "kl_shares_fw_f3_f5": _kl_shares(P, idx),
            }

        Phi = (Phi + gain * 0.05 * np.mean(
            Knb * np.sin(dPhi), axis=1)) % (2 * np.pi)

        P += EPS0 * rng.normal(size=(N, dim))
        P = np.maximum(P, EPS); P /= P.sum(axis=1, keepdims=True)

        klm = Knb.mean(axis=1)
        tension = np.mean(Knb * np.sqrt(mass[idx]), axis=1)
        fire = tension > (1 - np.exp(-klm / D0)) * np.sqrt(mass)
        for i in np.where(fire)[0]:
            tgt = P[idx[i]].mean(axis=0)
            if topology == 'flat':
                # --- verbatim V21.5 resolution (one 8-dim draw) ---
                P[i] = np.maximum(rng.dirichlet((tgt + EPS0) / EPS0), EPS)
            else:
                # --- V23 crt resolution: the ONE declared diff site ---
                W3_old = float(P[i, F3_SL].sum())
                T3 = float(tgt[F3_SL].sum()); T5 = 1.0 - T3
                if crt_transfer == 'neighbor':
                    W3n, W5n = T3, T5
                else:  # 'conserve': face weight is a conserved charge
                    W3n, W5n = W3_old, 1.0 - W3_old
                t3 = tgt[F3_SL] / max(T3, EPS)
                t5 = tgt[F5_SL] / max(T5, EPS)
                p3 = rng.dirichlet((t3 + EPS0) / EPS0)
                p5 = rng.dirichlet((t5 + EPS0) / EPS0)
                P[i, F3_SL] = np.maximum(W3n * p3, EPS)
                P[i, F5_SL] = np.maximum(W5n * p5, EPS)
                P[i] /= P[i].sum()
                fw_drift_sum += abs(float(P[i, F3_SL].sum()) - W3_old)
                fw_drift_n += 1
            lt[i] += 1
            if fire_times is not None:
                fire_times[i].append(s)

        if 'omega' in record and s in omega_snap_sweeps:
            Om = mass - 1.0
            omega_snaps[s] = {"mean": float(Om.mean()),
                              "std": float(Om.std()),
                              "cv": float(Om.std() / Om.mean())
                                    if Om.mean() > 0 else 0.0}
            # C1-probe addition (July 2026): per-node Omega, OUTPUT-ONLY,
            # consumes no RNG — BRIDGE-1 re-verified after this addition.
            if 'omega_nodes' in record:
                omega_snaps[s]["nodes"] = Om.tolist()
        if 'faces' in record and s in face_snap_sweeps and s != 0:
            face_snaps[s] = {
                "W3_mean": float(P[:, F3_SL].sum(axis=1).mean()),
                "W3_std":  float(P[:, F3_SL].sum(axis=1).std()),
                "MI_dom_bits": _mi_dom_bits(P),
                "kl_shares_fw_f3_f5": _kl_shares(P, idx),
            }

    out = {"N": N, "k": k, "gain": gain, "seed": seed,
           "mass_law": mass_law, "budget": budget,
           "engine": "V23.0-SectorBridge", "level": "B",
           "topology": topology,
           "crt_transfer": crt_transfer if topology == 'crt' else None,
           "mean_neff": float(np.mean(lt)),
           "fano_neff": float(np.var(lt) / np.mean(lt))
                        if np.mean(lt) > 0 else 0.0,
           "final_omega": (mass - 1.0).tolist()}
    if 'r0' in record:
        out["r0"] = r0
    if 'omega' in record:
        out["omega_snaps"] = omega_snaps
    if fire_times is not None:
        out["fire_times"] = fire_times
    if 'faces' in record:
        out["face_snaps"] = face_snaps
        out["fw_drift_per_fire"] = (fw_drift_sum / fw_drift_n
                                    if fw_drift_n else 0.0)
        # per-node final face weight (deterministic, output-only; consumes
        # no RNG — BRIDGE-1 unaffected, re-verified after this addition)
        out["final_W3"] = P[:, F3_SL].sum(axis=1).tolist()
    return out


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "V21_5", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "CRF_Hybrid_V21_5_LoopRestored.py"))
    V21_5 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(V21_5)

    print("=" * 72)
    print("BRIDGE-1 (kill pre-committed): flat mode must be BIT-IDENTICAL")
    print("to V21.5 at (N=100, k=20, gain=8, seed=2000, budget=400).")
    print("=" * 72)
    bridge_pass = True
    for law in ("count", "coherence"):
        a = V21_5.run(100, 20, 8, 2000, 400, mass_law=law)
        b = run(100, 20, 8, 2000, 400, mass_law=law, topology='flat')
        d_om = max(abs(x - y) for x, y in zip(a["final_omega"],
                                              b["final_omega"]))
        same = (a["r0"] == b["r0"]
                and a["fano_neff"] == b["fano_neff"]
                and d_om == 0.0
                and all(a["omega_snaps"][s] == b["omega_snaps"][s]
                        for s in a["omega_snaps"]))
        print(f"  {law:9s}: r0 {'==' if a['r0']==b['r0'] else '!='}  "
              f"fano {'==' if a['fano_neff']==b['fano_neff'] else '!='}  "
              f"max|dOmega|={d_om:.1e}  -> "
              f"{'IDENTICAL' if same else 'FAIL'}")
        bridge_pass &= same
    print(f"\nBRIDGE-1 VERDICT: {'PASS' if bridge_pass else 'KILL'}")
    if not bridge_pass:
        sys.exit("V23.0 fails BRIDGE-1 — file may not be used until repaired.")

    print()
    print("=" * 72)
    print("SMOKE-CRT (no claims; level B; falsifiers reported only)")
    print("=" * 72)
    flat = run(100, 20, 8, 2000, 400, mass_law='count', topology='flat')
    fs = flat["face_snaps"][399]
    print(f"  flat null    : W3={fs['W3_mean']:.4f}+-{fs['W3_std']:.4f}  "
          f"MI={fs['MI_dom_bits']:.4f} bits  "
          f"KL shares fw/f3/f5={tuple(round(x,3) for x in fs['kl_shares_fw_f3_f5'])}")
    for mode in ("neighbor", "conserve"):
        r = run(100, 20, 8, 2000, 400, mass_law='count',
                topology='crt', crt_transfer=mode)
        fs = r["face_snaps"][399]
        print(f"  crt/{mode:8s}: W3={fs['W3_mean']:.4f}+-{fs['W3_std']:.4f}  "
              f"MI={fs['MI_dom_bits']:.4f} bits  "
              f"KL shares fw/f3/f5={tuple(round(x,3) for x in fs['kl_shares_fw_f3_f5'])}  "
              f"|dW3|/fire={r['fw_drift_per_fire']:.2e}  "
              f"Fano={r['fano_neff']:.3f}")
    print("\n(F3 self-check, PWA-24: crt/conserve must show |dW3|/fire ~ 0.)")
