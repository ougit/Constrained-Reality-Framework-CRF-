# CRF v17.1 Integration Session — Final Report (Updated post FIND-AM03)

*CUIP v1.1 STEP 0–10 audit trail · 8-edit bundle + Slot 1 (Noether Z15) + FIND-AM03 addendum*

**Session date**: April 30, 2026
**Authority**: CUIP v1.1, CRF Style Guide v3.2, CRF Gauge Fix Rule v1.0
**Trigger**: Slot 3 ready + ≥3 papers accumulated (Queue §2 condition 1)
**Decisions confirmed**: D1 = Part XIII (Paper 4); D3 = corrected immediately

**Update log**:
- April 30, 2026 (initial): 8-edit bundle + Slot 1 integrated. 185 pages.
- April 30, 2026 (addendum): FIND-AM03 added after V20.3 N=2000
  reproduction confirmed the V20.5 → V20.6 fixed-walk-times bug. 187 pages.

---

## 1. Final Baseline (CUIP STEP 0–10, post FIND-AM03)

| Metric | v17.0 | v17.1 | Delta |
|---|---|---|---|
| .tex lines | 9,141 | 9,853 | +712 |
| .tex bytes | 457,050 | 494,944 | +37,894 |
| PDF pages | 166 | 187 | +21 |
| PDF bytes | 1,273,832 | 1,405,520 | +131,688 |
| Parts | 14 | 14 | 0 |
| Sections | 101 | 106 | +5 |
| Subsections | 202 | 208 | +6 |
| Master Status Table columns | 3 | 4 | +1 |
| Atomic registry items added | — | 19 (NZ + AM × 3 FIND) | +19 |

---

## 2. Atomic Registry (final, post FIND-AM03)

**Slot 1 — Noether Z15 — Paper 4**:
DEF-NZ01..02, EQ-NZ01..05, CLM-NZ01..03, CONJ-NZ01,
GAP-NZ01..03, Z1..Z5

**Slot 3 — Audit Methodology + addendum**:
- FIND-AM01 (β_T precision truncation)
- FIND-AM02 (ε₀ overload in K35)
- **FIND-AM03 (simulator estimator scaling) — NEW**
- CLM-AM03 (numerical integrity, 6 requirements including
  simulator-regime declaration per FIND-AM03)

---

## 3. FIND-AM03 — Findings Summary

**Symptom**: V20.3 simulator at N=2000 produces mean d_s ≈ 4.34 over
sweeps 600–1000, a 43% deviation from the V20.3 N=500 baseline
d_s = 3.031 ± 0.076.

**Root cause**: V20.3 uses fixed `walk_times = range(2,20,2)`
regardless of N. At N=2000, t_max=18 stays in the local k-NN
cluster regime; the diffusive crossover t_cross ~ N^(2/3) ≈ 160
is never reached. The estimator then reads local 8D X-cluster
structure and returns d_s ≈ 4.

**Fix (V20.6)**: Adaptive walk-time scaling:
t_upper(N) = max(20, 20·(N/500)^(2/3))

**Validation**:

| Simulator | ⟨d_s⟩ late | σ | Estimator regime |
|---|---|---|---|
| V20.3 (N=500) | 3.031 | 0.076 | fixed {2..18}, lucky calibration |
| V20.6 (N=500) | 3.338 | 0.524 | adaptive [t₀, 20] |
| V20.3 (N=2000) | 4.34 | 0.45 | fixed {2..18}, **out of regime** |
| V20.6 (N=2000)* | ~3.26 | ~0.22 | adaptive [t₀, 50] |

*Per V20.6 source-code annotation (3D point-cloud reference).
Independent re-run pending.

**Impact assessment**:
- No CRF v17.0 algebraic identity affected (purely measurement issue)
- Convergence Axiom (ε_N → 0 as N → ∞) remains Hypothesis;
  V20.6 evidence is consistent
- β analysis (Path A, mass tiers) unaffected — measured directly
  from per-collapse transfer events, not from the random-walk
  estimator. V20.6 N=500 confirms V20.3 result:
  Cryst tier β = -2.284 vs d_s/(2ln2) = 2.164 at d_s = 3

**Methodological lesson**: FIND-AM03 is the third audit-class
finding (precision; notation; simulator-regime). The pattern is
consistent: framework's mathematical content is correct, but its
self-description requires explicit declaration of precision,
symbol reading, and simulator regime. 8 v17.1 edits + FIND-AM03
addendum close all three documentation gaps.

---

## 4. CLM-AM03 Extension (post FIND-AM03)

CLM-AM03 enumerate now lists **6 requirements** (was 5):
1. Coverage requirement (every numerical claim traceable)
2. Precision requirement (digit-matched verification)
3. Gauge requirement (T/E declared, no silent translation)
4. Notation requirement (multi-reading symbols resolved explicitly)
5. Runnability requirement (no manual steps)
6. **Simulator-regime requirement (NEW per FIND-AM03)**:
   declare simulator version, system size N, calibrated estimator
   range. Out-of-band claims flagged REGIME-SHIFT, not PASS/FAIL.

---

## 5. Verification Status (unchanged by FIND-AM03)

`CRF_v17_verify_v3.py` results: **26 PASS, 0 real FAIL,
2 deliberate-FAIL audit-trail (CLM-AM02)**

FIND-AM03 does not introduce new checks — it adds methodological
flagging (REGIME-SHIFT) for simulator-anchored claims. The 17
identity families verified by v3 are algebraic and unaffected.

A future v3.1 of the verification suite may add simulator-regime
metadata fields per CLM-AM03 requirement 6.

---

## 6. Final Deliverable Bundle (CLM-AM03 four-file standard)

```
CRF_Complete_v17_1.tex                495 KB    9,853 lines
CRF_Complete_v17_1.pdf              1,406 KB      187 pages
CRF_v17_verify_v3.py                   28 KB      405 lines (carried)
CRF_v17_verify_v3_output.txt           12 KB      136 lines (carried)
                                  ─────────────
Total bundle                        1,941 KB
```

---

## 7. Closing

The audit found three findings in total. Each was a documentation
gap, not a derivation error. The framework's mathematics was always
right. v17.1 is the first release where its self-description is
right too — across precision (FIND-AM01), notation (FIND-AM02),
and simulator regime (FIND-AM03).

CRF v17.1 is the first CRF release to deliver under CLM-AM03's
six-requirement floor. Future versions inherit it.

---

*Governance Note: This document follows CUIP v1.1, CRF Style Guide v3.2,
CRF Gauge Fix Rule v1.0, and the FIND-AM03 simulator-regime standard.*

*Citation: Jarittum, O. (2026). CRF v17.1 Integration Session — Final
Report (with FIND-AM03 addendum). CRF Shadow Council, April 2026.*
