# CRF_ZC182_BarrierLocusAndTheWiderEye_PreCommit_v1.md
Written 2026-07-20, BEFORE any probe output or new statistic is read.

## PART 1 (GATED): GAP-ZC181-01 — barrier vs locus decomposition
Question: the one-way ratio 0.003 — how much is the sqrt(mass)
barrier, how much is the locus effect (heavy nodes also sit where
tension rarely crosses)?
Instrument: deterministic reproduction of the ZC181 coherence cells
(seeds 7000/7001/7002; determinism audit: total fires must equal
42513/41762/42571 exactly, else STOP), with extended recording:
per-fire (node, sweep, mass); C_i and Omega snapshots every 10 sweeps.
Method (declared): joint exposure over (mass tercile x C tercile)
from snapshots s>=100; each fire assigned its exact mass and the C_i
of the firing node at the nearest snapshot (+-5 sweeps; approximation
declared). Hazard h(m-ter, C-ter) = fires/exposure.
Gates:
  BARRIER-CONFIRM: at the middle C tercile, h(m-T1)/h(m-T3) > 20 in
    every seed. BARRIER-KILL: < 5 in any seed.
  LOCUS-CONFIRM: at the bottom mass tercile, h(C-low)/h(C-high) > 3
    in every seed. LOCUS-KILL: < 1.5 in any seed.
  Else AMBIGUOUS per limb. The two limbs are independent; both can
  confirm (composite mechanism), and the recorded 3x3 table stands
  regardless.

## PART 2 (GATED): H-lead 2 — is the g32 bimodality real?
Data: existing ZC180 coherence g32 cells (seeds 6000/6001/6002),
final_omega. New statistic on old data; gates locked before
computing. Method (declared): fit 1- vs 2-component Gaussian mixture
on ln(Omega), full covariance, 10 restarts, compare BIC.
  TWO-CLASS-CONFIRM: BIC(2) < BIC(1) - 10 in every seed AND the
    lighter/heavier component means differ by > 1.0 in ln units.
  TWO-CLASS-KILL: BIC(2) > BIC(1) - 2 in any seed.
  Else AMBIGUOUS.
  Control (recorded): same test at g8 (expected single class).

## PART 3 (OBSERVATION ANNEX — recorded, no gates, params locked)
Four new cameras, computed in the same reproduction cells:
 A. DIMENSION of the weight graph: first d_s measurement on V21.5.
    Affinity A = exp(-KL/median(KL)); row-normalised walk; return
    probability over t = 4..32 from 40 start nodes; d_s = -2 x slope
    of ln P0 vs ln t. Every 50 sweeps. Recorded trajectory only.
 B. ISLANDS of agreement: nodes with C_i > 0.10 (threshold locked);
    adjacency = mutual-kNN edges among qualifying nodes; connected
    components every 50 sweeps: count, largest size, size of island
    containing each of the 10 final-heaviest nodes (one continent or
    many islands?).
 C. SHORE STABILITY: Spearman rank corr of Omega between s=100 and
    s=540; fraction of nodes in top-quartile C at s=100 that are in
    bottom-quartile C at s=500 (do nodes ever change shores?).
 D. BETA BRIDGE into V21.5: record H(P_i) immediately before and
    after each Born resample (first possibility-ledger observable on
    this engine). Recorded: distribution of dH per fire, by mass
    tercile. NO comparison to V20.x beta values (different engine,
    different ledger; DEF-RN06).
Fences: no particle mapping; no constant matching; E4 cap; findings
in the annex are described, not confirmed; any hypothesis extracted
later gets its own pre-commit.
