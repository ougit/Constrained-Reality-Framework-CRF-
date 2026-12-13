"""
ke4_v214_probe.py — KE4 numerical arm on the CANONICAL V21.4 engine (verbatim)

PRE-COMMIT (expanded; committed BEFORE any run, per PWA-19):

Engine facts read from source FIRST (PWA-4), governing the design:
  * Canonical firing Born-resolves P (Dirichlet on the 8-simplex) and NEVER
    touches Phi. Phi evolves ONLY by KL-weighted alignment (no noise, no
    omega-spread, no reset). The zc150 reproduction placed the firing
    re-randomisation on the PHASE; the canonical engine places it on P.
    KE4 therefore also adjudicates a mechanism-attribution question.
  * No native C^3(x)C^5 amplitude object exists in V21.4. The DECLARED
    INSTRUMENT LAYER of ZC150/151/152 is reused unchanged: collision-free
    permutation lift of 15 distinct node phases into C^15 with the canonical
    magnitude ensemble. Engine = V21.4 dynamics as-is; instrument = declared
    lift + rho_bar + {trace distance, CCNR, Neg, lambda_min(PT)}.
    This is stated openly: the instrument layer is shared; the DYNAMICS are
    the canonical engine's own.

Panels (all committed now):
  P1 CANONICAL: CRFHybridV21_4(policy=None) as-is, simulator-declared
     parameters at reduced N (constructor parameter; demos use N=200).
     Profiling wall-time (not physics numbers) sets N/seeds/windows within
     compute budget; the chosen set is declared in the output header.
  P2 ALIGN-OFF control: subclass overriding _update_phi to a no-op
     (declared control variant, not a reimplementation). Phi frozen at
     initial random values; all other dynamics untouched.
  P3 WINDOW-SCALING: nested windows from ONE long run per seed,
     W in {W1, 4*W1, 16*W1} post-burn snapshots (PM-ZC152-01 discipline).
  Paired design per seed: A = engine rho_bar; B, C = two independent
     iid-phase nulls, same magnitudes, same sample count. Excess-T uses the
     null-null baseline; signed observables use seed-level 3*sem.

Verdict map (committed now):
  KE4-A  (null at largest W, canonical): the canonical hybrid also leaves
     rho_bar structureless -> second MACHINE domain confirms the absence;
     E4 for the absence claim met at canonical grade.
  KE4-B1 (MEMORY, not selection): structure persists at largest W BUT the
     invariant distributions (CCNR, Neg of rho_bar_A) are statistically
     indistinguishable between CANONICAL and ALIGN-OFF (seed-level, 3*sem)
     -> the canonical phase face is non-mixing; the "structure" is
     initial-condition memory, NOT a dynamically selected pattern. The
     absence-of-SELECTION claim survives; but "relaxes to the structureless
     measure" is then a property of the REPRODUCTION's phase-reset, not of
     the canonical engine -> major mechanism-attribution finding + scar
     candidate for the ZC148-mechanism reading.
  KE4-B2 (SELECTION): canonical differs from align-off with consistent sign
     across seeds (3*sem) at largest W -> the alignment dynamics MOVES the
     ensemble somewhere specific: live selector candidate in the canonical
     stack; the FIND-ZC152-02 three-clause falsifier is then applied to it
     in a follow-up with its own pre-commit.
  Any mixed/ambiguous pattern -> recorded OBS with the ambiguity stated;
     no post-hoc reclassification.

No numbers below this line were known when this header was written.
"""
import time
import numpy as np
import importlib.util, sys, shutil, os

# ---- canonical modules under the names V21_4 expects (verbatim files) ----
shutil.copyfile('CRF_Hybrid_V21_3.py', 'V21_3.py')
spec = importlib.util.spec_from_file_location(
    "V21_4", "CRF_Hybrid_V21_4_chargetracker.py")
V214 = importlib.util.module_from_spec(spec)
sys.modules["V21_4"] = V214
spec.loader.exec_module(V214)
CRFHybridV21_4 = V214.CRFHybridV21_4

# ---- declared instrument layer (identical to ZC152) ----
DS, NM, D = 3, 5, 15

def negativity(rho):
    r = rho.reshape(DS, NM, DS, NM)
    rpt = r.transpose(0, 3, 2, 1).reshape(D, D)
    ev = np.linalg.eigvalsh((rpt + rpt.conj().T) / 2)
    return float((np.abs(ev).sum() - 1) / 2)

def realign_ccnr(rho):
    Rm = rho.reshape(DS, NM, DS, NM).transpose(0, 2, 1, 3).reshape(DS*DS, NM*NM)
    return float(np.linalg.svd(Rm, compute_uv=False).sum())

def pt_lambda_min(rho):
    r = rho.reshape(DS, NM, DS, NM).transpose(0, 3, 2, 1).reshape(D, D)
    return float(np.linalg.eigvalsh((r + r.conj().T) / 2).min())

def trace_dist(r1, r2):
    return float(np.abs(np.linalg.eigvalsh(r1 - r2)).sum() / 2)

def dm_from_phases(phases, mags):
    psi = mags * np.exp(1j * phases)
    psi = psi / np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

MAGFUN = lambda r: np.abs(r.normal(1, 0.3, D)) + 0.1   # canonical ensemble

# ---- align-off control variant (declared; no-op phase update only) ----
class V214AlignOff(CRFHybridV21_4):
    def _update_phi(self, KL, idx):
        pass   # Phi frozen; every other canonical mechanism untouched

def run_engine(cls, seed, n_sweeps, N, k):
    sim = cls(N=N, k=k, seed=seed, policy=None,
              record_full_trajectory=False)
    snaps = []
    for s in range(n_sweeps):
        sim.sweep(s)
        snaps.append(sim.Phi.copy())
    return np.array(snaps)

def rho_bars_for_windows(phisnaps, burn, windows, seed):
    """A per window (nested from one run) + paired nulls B, C per window."""
    rng = np.random.default_rng(880_000 + seed)
    mags = MAGFUN(rng)
    lift = rng.permutation(phisnaps.shape[1])[:D]       # collision-free
    out = {}
    rng2 = np.random.default_rng(990_000 + seed)
    for W in windows:
        seg = phisnaps[burn:burn + W]
        A = np.zeros((D, D), complex)
        for row in seg:
            A += dm_from_phases(row[lift], mags)
        A /= len(seg)
        B = sum(dm_from_phases(rng2.uniform(0, 2*np.pi, D), mags)
                for _ in range(len(seg))) / len(seg)
        C = sum(dm_from_phases(rng2.uniform(0, 2*np.pi, D), mags)
                for _ in range(len(seg))) / len(seg)
        out[W] = (A, B, C)
    return out

def panel(cls, label, seeds, N, k, burn, windows):
    n_sweeps = burn + max(windows)
    per_window = {W: {"exT": [], "dC": [], "dN": [], "dL": [],
                      "Cabs": [], "Nabs": []} for W in windows}
    t0 = time.time()
    for s in range(seeds):
        snaps = run_engine(cls, 30_000 + s, n_sweeps, N, k)
        trio = rho_bars_for_windows(snaps, burn, windows, s)
        for W, (A, B, C) in trio.items():
            d = per_window[W]
            d["exT"].append(trace_dist(A, B) - trace_dist(C, B))
            d["dC"].append(realign_ccnr(A) - realign_ccnr(B))
            d["dN"].append(negativity(A) - negativity(B))
            d["dL"].append(pt_lambda_min(A) - pt_lambda_min(B))
            d["Cabs"].append(realign_ccnr(A))
            d["Nabs"].append(negativity(A))
    print(f"  == {label} ==  ({time.time()-t0:.0f}s, seeds={seeds})")
    res = {}
    for W in windows:
        d = per_window[W]
        line = []
        for nm in ("exT", "dC", "dN", "dL"):
            v = np.array(d[nm]); m, e = v.mean(), v.std(ddof=1)/np.sqrt(len(v))
            line.append(f"{nm}={m:+.5f}±{e:.5f}[{'DEF' if abs(m) > 3*e else 'null'}]")
        print(f"    W={W:5d}: " + " | ".join(line))
        res[W] = {nm: (float(np.mean(d[nm])),
                       float(np.std(d[nm], ddof=1)/np.sqrt(len(d[nm]))))
                  for nm in d}
    return res

if __name__ == "__main__":
    pass  # driven externally after profiling
