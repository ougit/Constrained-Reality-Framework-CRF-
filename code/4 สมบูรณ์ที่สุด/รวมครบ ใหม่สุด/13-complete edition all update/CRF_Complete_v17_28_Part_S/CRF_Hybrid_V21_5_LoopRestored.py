"""
CRF_Hybrid_V21_5_LoopRestored.py
=================================
Engine version V21.5 — RATIFIED by the author (governance batch, July 2026).

ENGINE SELECTION RULE (Manifest rule 8):
  phase-face timing (tau_sync, sync thresholds, order-parameter work)
      -> V21.3 / the zc170_tau wrapper family (canonical baseline; every
         result ZC123-ZC176 is measured on this family)
  census / mass-face work (Omega distribution, node histories, speciation)
      -> V21.5 with mass_law='coherence'
  ALWAYS report which mass_law was used. ZC176 established that the two
  laws invert every census statistic (Fano 0.03 vs ~140; feedback -0.6 vs
  +0.85), so an unlabelled census number is unreadable.
  V21.3 is NOT superseded: it is the canonical baseline V21.5 is compared
  against, and the reference for all prior corpus results.

WHAT THIS IS
------------
The arc's canonical measurement wrapper (zc170_tau family / V21.3 lineage)
with the V18-style Phi->mass coherence bridge RESTORED as a switchable
mass law, plus the instrumentation used in ZC176. This is the engine that
produced OBS-ZC176-01/-02 (the sub-Poisson census and its inversion) and
is the designated instrument for HYP-ZC176-01 (the mass-face shadow of
a(N,g)) and for any "ask the masses" spectrum program.

PROVENANCE (PWA-4)
------------------
- Dynamics lines are verbatim from zc171_loop.run (the ZC171 probe source,
  recovered from CRF_ZC171_ZC172_research_code_v1.zip), which is itself
  the zc170_tau wrapper + the one-line coherence mass law.
- The coherence law is the V18 architecture per HYP-ZC171-01:
      w[i] += max(0, sum_j cos(Phi_j - Phi_i) * D_KL_ij)
      mass  = 1 + kappa * w
  vs canonical:
      mass  = 1 + kappa * local_time
- NOTHING else differs between the two laws (single-line difference,
  preserved here as the mass_law switch).

STANDING PROTOCOL (mandatory for probes on this engine)
-------------------------------------------------------
- DEF-ZC175-01: record r0 (initial order parameter) per run and condition
  on it in any phase-timing analysis.
- PWA-30: never reuse a small fixed seed set across an N-scan; scale seed
  count with the resolution sought (legacy set {12345,999,777} is a known
  shared fingerprint).
- PWA-19/24: pre-commit kill conditions before probes; audit instrument
  sampling times (steady-era, not sweep 0) before reading results.
- DEF-RN06: no measured value from this engine may be matched to corpus
  constants or natural constants on numerical proximity.

CONSTANTS (canonical, unchanged)
--------------------------------
eps0 = |0.7007 - ln 2| = 0.0075528...   (EIC)
D0   = 0.9403                            (theta-formula scale)
kappa = 0.15                             (mass step / coherence gain)
k    = 20 nearest neighbours (D_KL graph)
Phase law: Phi_i += gain * 0.05 * mean_nb( KL_ij * sin(Phi_j - Phi_i) )
Firing:    tension_i = mean_nb( KL_ij * sqrt(mass_j) )
           fires iff tension_i > (1 - exp(-<KL>_nb / D0)) * sqrt(mass_i)
Born:      P_i ~ Dirichlet( (mean_nb P + eps0) / eps0 )

API
---
run(N, k, gain, seed, budget, mass_law='count'|'coherence',
    record=('r0','omega','fires','rtrace'))
returns dict with requested records + summary metrics.
"""
import numpy as np

EPS   = 1e-8
LN2   = np.log(2)
I_EFF = 0.7007
EPS0  = abs(I_EFF - LN2)
D0    = 0.9403
KAPPA = 0.15


def run(N, k, gain, seed, budget, mass_law='count',
        record=('r0', 'omega', 'fires'), omega_snap_sweeps=(50, 100, 200, 399)):
    """Canonical dynamics verbatim; mass_law switches the ONE differing line.

    mass_law='count'     : mass = 1 + kappa * local_time   (V20.3+/V21.x)
    mass_law='coherence' : mass = 1 + kappa * w,  w accumulating
                           max(0, sum cos(dPhi)*KL)        (V18 bridge)
    """
    rng = np.random.default_rng(seed)
    dim = 8
    P = rng.random((N, dim)); P /= P.sum(axis=1, keepdims=True)
    Phi = rng.random(N) * 2 * np.pi
    r0 = float(abs(np.mean(np.exp(1j * Phi))))          # DEF-ZC175-01
    w = np.zeros(N)          # coherence accumulator (V18 interference)
    lt = np.zeros(N)         # event counter
    rows = np.arange(N)[:, None]
    fire_times = [[] for _ in range(N)] if 'fires' in record else None
    rtrace = [] if 'rtrace' in record else None
    omega_snaps = {}

    for s in range(budget):
        lP = np.log(P + EPS)
        H = (P * lP).sum(axis=1)
        KL = np.maximum(H[:, None] - P @ lP.T, 0)
        np.fill_diagonal(KL, 0)
        Ki = KL.copy(); np.fill_diagonal(Ki, np.inf)
        idx = np.argpartition(Ki, k, axis=1)[:, :k]
        Knb = KL[rows, idx]
        dPhi = Phi[idx] - Phi[:, None]

        # ---- the ONE line that differs between the two mass laws ----
        if mass_law == 'coherence':
            w += np.maximum(np.sum(np.cos(dPhi) * Knb, axis=1), 0.0)
            mass = 1.0 + KAPPA * w
        else:
            mass = 1.0 + KAPPA * lt

        Phi = (Phi + gain * 0.05 * np.mean(
            Knb * np.sin(dPhi), axis=1)) % (2 * np.pi)

        P += EPS0 * rng.normal(size=(N, dim))
        P = np.maximum(P, EPS); P /= P.sum(axis=1, keepdims=True)

        klm = Knb.mean(axis=1)
        tension = np.mean(Knb * np.sqrt(mass[idx]), axis=1)
        fire = tension > (1 - np.exp(-klm / D0)) * np.sqrt(mass)
        for i in np.where(fire)[0]:
            tgt = P[idx[i]].mean(axis=0)
            P[i] = np.maximum(rng.dirichlet((tgt + EPS0) / EPS0), EPS)
            lt[i] += 1
            if fire_times is not None:
                fire_times[i].append(s)

        if rtrace is not None:
            rtrace.append(float(abs(np.mean(np.exp(1j * Phi)))))
        if 'omega' in record and s in omega_snap_sweeps:
            Om = mass - 1.0
            omega_snaps[s] = {"mean": float(Om.mean()),
                              "std": float(Om.std()),
                              "cv": float(Om.std() / Om.mean())
                                    if Om.mean() > 0 else 0.0}

    out = {"N": N, "k": k, "gain": gain, "seed": seed,
           "mass_law": mass_law, "budget": budget,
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
    if rtrace is not None:
        out["rtrace"] = rtrace
    return out


if __name__ == "__main__":
    # smoke test: reproduce the ZC176 headline numbers at N=100
    for law in ("count", "coherence"):
        r = run(100, 20, 8, 2000, 400, mass_law=law)
        print(f"{law:9s}: Fano={r['fano_neff']:.3f} "
              f"CV(Om,399)={r['omega_snaps'][399]['cv']:.3f} r0={r['r0']:.4f}")
