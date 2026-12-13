# CRF v17.x Integration Queue — POST-v17.1 INTEGRATION

*Pending integration into next CRF_Complete revision (v17.x).*

**Created**: April 2026 (Session: Step D execution)
**Authority**: Tracked under CUIP v1.1 atomic update protocol
**Companion to**: `CRF_Complete_v17_1.tex` (current authoritative base, succeeded v17_0)
**Last update**: April 2026 — Slots 1+2+3 INTEGRATED into v17.1

---

## 0. Purpose

This file records standalone deliverables that have been completed and
verified, but not yet integrated into `CRF_Complete`. The strategy is to
**accumulate multiple completed papers** and integrate them in a single
coherent v17.x release rather than amending the master document piecemeal.

This is consistent with CUIP v1.1 §"STEP 9 — Incremental Safety Loop":
batch related changes to minimise re-audit cost and avoid mid-cycle
inconsistency.

---

## 1. Queue (post-v17.1 integration)

### Slot 1: Noether Z15 Step-D Revision  ✅ INTEGRATED (v17.1)

- **File**: `CRF_Noether_Z15_StepD_revised.tex` (1116 lines, 16-page PDF)
- **Status**: **INTEGRATED into v17.1** as Part XIII §"Noether ℤ₁₅ —
  Paper 4 of the Extended Trilogy (v17.1)"
- **Decision D1 resolved**: Part XIII as Paper 4 (per Queue recommendation)
- **Atomic units registered in v17.1**:
  - DEF-NZ01..02 ✓
  - EQ-NZ01..05 ✓
  - CLM-NZ01..03 ✓
  - CONJ-NZ01 (|ℤ₁₅| = T₅) ✓
  - GAP-NZ01..02 (open); GAP-NZ03 (closed) ✓
  - Z1..Z5 (programme questions) ✓
- **Standalone PDF** remains canonical full source per CLM-AM04.

### Slot 2: Master Status Table — Gauge Column Patch  ✅ INTEGRATED (v17.1)

- **Status**: **APPLIED in v17.1**
- **Resolution**: Both Master Status Table (lines 4818..5232 in v17.1)
  AND Updated Master Status Table v16 (lines 7075..7174 in v17.1) promoted
  from 3-column to 4-column with Gauge ∈ {T, E, CG, GI, T-only}.
- **Final layout**: `p{6.5cm} | p{1.5cm} | p{1.8cm} | p{1.7cm}` = 11.5 cm
  (within Style Guide v3.2 §1 12.5 cm budget).
- **Rows tagged**: 392 data rows. Non-d_s rows default to GI per
  Reclassification Table §7.
- **17 d_s-bearing identities** explicitly tagged per Reclassification
  Table §2 (BetaGamma family → T; K7' → E; FormStructure → T-only;
  shot-noise/ρ → CG; etc.)

### Slot 3: Audit Methodology Paper  ✅ INTEGRATED (v17.1)

- **Files**:
  - `CRF_Audit_Methodology_v1.tex` (1255 lines, 17-page PDF)
  - `CRF_Audit_Methodology_v1.pdf` (437 KB, 17 pages)
  - `CRF_v17_verify_v3.py` (verification script v3, 28 checks, 17 families)
  - `CRF_v17_verify_v3_output.txt` (run log, 26 PASS, 0 real FAIL,
    2 deliberate-FAIL audit-trail per CLM-AM02)
- **Status**: **INTEGRATED into v17.1** via 8-edit bundle
- **Atomic units registered in v17.1**:
  - DEF-AM01..03 ✓
  - EQ-AM01..04 ✓
  - CLM-AM01..04 (CLM-AM03 inserted as standalone section in Part XIV) ✓
  - FIND-AM01..02 ✓
- **8-edit bundle status**:
  1. Notational Note: β_T precision (Part XIV, new section) ✓
  2. Notational Note: ε_EIC overload (Part XIV, new section) ✓
  3. K35 keybox: ε₀ → ε_EIC with FIND-AM02 inline disambiguation ✓
  4. ε₀ disambiguation block (3 readings) added to Canonical Constants ✓
  5. Preamble line 123 errata corrected ✓
  6. Master Status Tables 1+2 → 4-column with Gauge column ✓
  7. Noether StepD: 0.048%→0.0006%, 50×→779× with dual-reading note ✓
  8. CLM-AM03 (numerical integrity) added as standalone section ✓

### Slot 4+: Future Papers  📋 OPEN

Reserved for additional papers user is preparing. With v17.1 complete,
the queue is fresh. Append entries here following the slot template:

- File name + line/page counts
- Status (draft / revised / verified)
- Integration target (which Part of CRF_Complete v17.x)
- Atomic units to register
- Dependencies on prior slots

---

## 2. Integration Trigger (next cycle)

The v17.2 integration session should be triggered when **any one** of:

1. ≥3 papers accumulated in this queue (batch efficiency)
2. User explicitly requests integration ("รวม v17.x ตอนนี้")
3. A new paper introduces conflicts with v17.1 that cannot be resolved
   in standalone form (forces immediate integration)
4. A new finding from running the v3 verification suite against an
   existing identity surfaces (FIND-AM-style discovery)

---

## 3. v17.1 Integration Session — Outcome Summary

| Metric | v17.0 | v17.1 | Delta |
|---|---|---|---|
| .tex lines | 9,141 | 9,698 | +557 |
| .tex bytes | 457,050 | 487,264 | +30,214 |
| PDF pages | 166 | 185 | +19 |
| PDF bytes | 1,273,832 | 1,389,189 | +115,357 |
| Parts | 14 | 14 | 0 |
| Sections | 101 | 105 | +4 |
| Subsections | 202 | 208 | +6 |
| Master Status Table columns | 3 | 4 | +1 |
| Atomic registry items added | — | 18 (NZ01..05, CLM-NZ01..03, CONJ-NZ01, GAP-NZ01..03, Z1..Z5, FIND-AM01..02, CLM-AM03) | +18 |

**No-Loss verification (CUIP STEP 6)**: All 15 spot-check strings from
v17.0 preserved in v17.1. No content removed. The 0.048% figure in
Noether StepD is preserved with dual-reading context (not deleted).

**Reverse Test (CUIP STEP 7)**: 12/12 atomic markers from Slot 1 verified
present in v17.1. 8/8 atomic markers from Slot 3 verified present.
Both Master Status Tables verified 4-column.

**Compile audit (CUIP STEP 8)**: pdflatex pass 1 → 177 pages; pass 2 →
184 pages (ToC expanded); pass 3 → 185 pages converged. 0 errors,
warnings limited to overfull hboxes (largest 49.9pt, comparable to
v17.0 baseline 121pt for the same inherited paragraph).

**Numerical bundle (CLM-AM03 first instance)**:
- `CRF_v17_verify_v3.py` — 28 checks across 17 identity families
- `CRF_v17_verify_v3_output.txt` — 26 PASS, 0 real FAIL,
  2 deliberate-FAIL audit-trail (CLM-AM02 compliant)

---

## 4. CRF_Complete v17.1 PDF Build  ✅ COMPLETE

**Bundle delivered (CLM-AM03 four-file mandatory bundle):**
- `CRF_Complete_v17_1.tex` — 9,698 lines, 487 KB
- `CRF_Complete_v17_1.pdf` — 185 pages, 1.39 MB
- `CRF_v17_verify_v3.py` — companion verification script (carried over)
- `CRF_v17_verify_v3_output.txt` — companion run log (carried over)

---

## 5. File Hygiene

This file (`CRF_v17x_Integration_Queue.md`) should be:
- Updated whenever a new paper is added to the queue
- Read at the start of every CRF session to check accumulated state
- **Slot 1+2+3 entries above are now historical audit-trail.**
  Future v17.2 work appends to Slot 4+.

---

\bigskip
*Governance Note: This queue follows CUIP v1.1 §"STEP 9 — Incremental
Safety Loop" and CRF Style Guide v3.2.*

*Citation: CRF Shadow Council Working Group (2026).
CRF v17.x Integration Queue — Pending Deliverables for Next Master Revision.*
