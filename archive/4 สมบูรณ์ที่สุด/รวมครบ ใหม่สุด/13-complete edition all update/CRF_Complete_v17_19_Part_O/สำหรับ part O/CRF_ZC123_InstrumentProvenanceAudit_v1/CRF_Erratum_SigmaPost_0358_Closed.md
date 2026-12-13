# CRF Erratum & Audit Note — The σ_post = 0.358 Question, Closed Exhaustively
**Scope: ZC123 (FIND-02), ZC124 (RES-01), and CRF V20.6 Standalone (ablation table)**
*June 2026 · Gauge: T-canonical · Instruments: CRF_Hybrid_V20_5 (unmodified) + V20.6 ISO subclass (per V20.6 Standalone Appendix A) · all gates bit-exact*

---

## 0. One-line resolution

σ_post = 0.358 is **a single corrupt table cell** (V20.6 Standalone, ablation
row 1), copied without rerun into the GeomLock lineage and then into ZC123
and ZC124. It is not a converged value (ZC123's reading), not an init-bias
artifact (ZC124's reading), and not a physical floor. The true post-threshold
d_s scatter on every extant build and every seed is **σ ≈ 0.52–0.57**.

## 1. The decisive evidence (reproduction with surgical control)

The V20.6 Standalone ablation table has three rows. Running the **exact**
builds and protocol (seed 42, N=500, post-50%/70% windows):

| Row | Build | Paper σ | Our σ | Match |
|---|---|---|---|---|
| 1 | stock V20.5 (3D init + [:3] metric) | **0.358** | **0.574** (p50) / 0.552 (1000sw) | ✗ 60% off |
| 2 | ISO (8D init + [:3] metric) | 0.543 | **0.5434** (p50) / 0.5463 (p70) | ✓ exact |
| 3 | V20.6 (8D init + full 8D metric) | 0.554 | 0.55 | ✓ |

**The logic is conclusive.** The same script, same seed, same windows
reproduces rows 2 and 3 to all printed decimals (0.5434 vs 0.543; 0.5463 vs
0.546). An instrument that nails two of three rows exactly is correct; the
third row's 60% miss is therefore a property of *that cell*, not of method,
sweep count, or seed.

## 2. Corroboration from the author's own prior papers

- **V20.5 Standalone's own 4-run table** (N∈{500,520,540,555}, 1000 sw):
  σ = 0.518 / 0.527 / 0.487 / 0.545, **mean 0.519** — the V20.6 table's row-1
  value (0.358) contradicts the V20.5 paper itself by the same margin.
- **V20.4 Paper, Path C**: the d_s oscillation amplitude is ≈ 0.5, explicitly
  "damping, a finite-N relaxation, not a fundamental floor." This is
  FIND-ZC124-01 stated a generation earlier — and it sets the scatter scale
  at ~0.5, not 0.36.
- **ISO control, 3 seeds**: σ = 0.519 / 0.543 / 0.568. No seed approaches
  0.358; the init-bias on/off makes no difference (stock 0.55 ≈ ISO 0.54).

## 3. What each document got wrong, and the correction

| Document | Claim about 0.358 | Correction |
|---|---|---|
| **V20.6 Standalone** | ablation row 1: stock V20.5 → σ=0.358 | **Erratum: cell is irreproducible** (true value ~0.55, contradicts V20.5 paper). The *headline* result — mean d_s≈3 across all variants, bias not load-bearing — is **fully reproduced and stands** (means 2.97–3.06 ✓). Only the row-1 σ cell is corrupt. |
| **ZC123 FIND-02** | 0.358 = orphaned converged value, instrument lost | **Update: provenance now closed.** Not a converged value — a corrupt ablation cell. "Instrument lost" → "single corrupt cell, identified, propagated by copy across ≥3 documents." |
| **ZC124 RES-01** | 0.358 = 3D-biased baseline; bias suppresses σ | **Conclusion stands** (0.358 spurious, refuted). **Mechanism refuted**: the biased build gives 0.55, not 0.358; bias does not suppress σ. The cited row-1 was corrupt, so the causal story was built on a bad cell → **PM-ZC124-02**. |

## 4. The init-bias question, settled

ZC124's mechanism required biased→0.358, unbiased→0.54. Measured:

- stock V20.5 (3D-biased init + [:3] metric): σ = 0.55–0.57
- ISO (8D isotropic init + [:3] metric): σ = 0.54
- V20.6 (8D init + full 8D metric): σ = 0.55

**Removing the 3D init-bias changes σ by < 0.02.** Init-bias is not
load-bearing for the scatter (just as V20.6's headline says it is not
load-bearing for the *mean*). The scatter is the finite-N estimator
relaxation (V20.4 Path C, FIND-ZC124-01) — confirmed across all three builds.

## 5. Registrations

- **PM-ZC124-02** (Failure Topology: *causation-from-a-corrupt-cell*): ZC124
  built a mechanism ("init-bias suppresses estimator variance") on V20.6
  ablation row 1 without rerunning it. The row was corrupt; the conclusion
  survived only because it was independently true. Lesson: a cited number
  that anchors a *causal* claim must be reproduced, not just quoted —
  especially when it is the load-bearing contrast in an ablation.
- **PWA-17 case study (now complete)**: 0.358 is the canonical example of a
  GI-tier number propagating across documents (V20.6 → GeomLock lineage →
  ZC123 → ZC124) with no living witness. Every consumer inherited it by
  copy; none reran it until now. The build-hash corollary stands reinforced:
  **a number is only as alive as its last rerun.**
- **V20.6 Standalone erratum** (above): row-1 σ cell; headline result intact.
- **ZC123 FIND-02 status**: amended from "orphan / instrument lost" to
  "corrupt-cell provenance, closed."

## 6. What stands, untouched

The V20.6 headline — spontaneous d_s≈3 from isotropic 8D init, bias not
load-bearing for the mean, SO(8)→SO(3)×SO(5) reading — is **reproduced and
strengthened** (all variant means 2.97–3.06; the ISO control adds three more
seeds confirming it). The two-regime σ box's σ_pre=0.64 half remains
Confirmed-reproduced (separate session). Only one cell and the claims that
leaned on it required correction. No identity value, no R₀ object, and no
master-system-layer claim is affected.

*Filed by Ougit Jarittum. Reproduction: V20.5 (stock) + V20.6 ISO subclass,
3 seeds, rows 2–3 bit-matched to the V20.6 table; row-1 refuted at 60% and
against the V20.5 paper's own 0.519. Data: iso/*.json + v205/*.json archived.
V20.4 Paper read in full this session (Path C: scatter is finite-N relaxation).*
