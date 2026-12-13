# CRF v17.x Integration Queue

*Pending integration into next CRF_Complete revision (v17.x).*

**Created**: April 2026 (Session: Step D execution)
**Authority**: Tracked under CUIP v1.1 atomic update protocol
**Companion to**: `CRF_Complete_v17_0.tex` (current authoritative base)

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

## 1. Queue (FIFO ordering for integration)

### Slot 1: Noether Z15 Step-D Revision  ✅ READY

- **File**: `CRF_Noether_Z15_StepD_revised.tex` (1116 lines, 16-page PDF)
- **Status**: Complete; compiled clean (0 errors, 1 minor overfull <5pt)
- **Integration target**: Part XIII (extend trilogy from 3 papers to 4) OR
  separate Part XV (Symmetry & Noether Programme)
- **Insert position decision**: **deferred** to integration session.
  Recommendation: Part XIII §"Noether Z15 — Paper 4 of the Extended Trilogy".
  Rationale: the v17.0 preamble already declares "Trilogy ordering: Paper 1
  → Paper 2 → Paper 3" with "Noether Z15 paper deferred to v17.x"
  (line 149-150). Adding it as Paper 4 honours that declared intent.
- **Step-D edits applied**:
  1. Paper-level gauge declaration (T-canonical)
  2. Layer 1 equipartition gauge-tagged
  3. Layer 2 anchor switch via Dual Representation
     (Version A: F/α preserved; Version B: BetaGamma primary)
  4. Gap 3 closed (Silent Gauge Drift, CUIP Failure Mode 7)
  5. Layer 3 (Z₁₅) strengthened — T-canonical justification added
- **Atomic units to register in v17.x integration**:
  - DEF-NZ01..02
  - EQ-NZ01..05
  - CLM-NZ01..03
  - CONJ-NZ01 (|Z₁₅| = T₅)
  - GAP-NZ01..02 (open); GAP-NZ03 (closed)
  - Z1..Z5 (programme questions)

### Slot 2: Master Status Table — Gauge Column Patch  ⚠️ DEFERRED

- **Status**: Required by Gauge Fix Rule v1.0 §10 Action Item 2 and
  v17 Reclassification Table §6, but **not yet applied** to the
  Master Status Table in `CRF_Complete_v17_0.tex` (lines 4732–5154).
- **Discrepancy noted**: The v17.0 preamble (line 123) claims "Master
  Status Table: gauge column added" but the actual table is still
  3-column (Result | Status | Source). This is a Format Drift between
  documentation claim and document content.
- **Patch specification**:
  - Add 4th column "Gauge" with values from {T, E, GI, CG, T-only}
  - 17 d_s-bearing identities re-tagged per Reclassification Table §2
  - Verify column sum ≤ 12.5 cm (Style Guide v3.2 §1) —
    current 7.2+2.2+3.3 = 12.7 cm; need to reduce a column to fit gauge column
  - Suggested new layout:
    `p{6.5cm} | p{1.5cm} | p{2.0cm} | p{2.0cm}` = 12.0 cm
    (Result | Gauge | Status | Source)
- **Integration target**: applied during v17.x build, before adding new content
- **Risk**: low — purely additive, no existing content removed

### Slot 3: Audit Methodology Paper (v17.0 Verification Findings)  ✅ READY

- **Files**:
  - `CRF_Audit_Methodology_v1.tex` (1255 lines, 17-page PDF)
  - `CRF_Audit_Methodology_v1.pdf` (437 KB, 17 pages)
  - `CRF_v17_verify.py` (verification script, 405 lines)
  - `CRF_v17_verify_output.txt` (run log, 11/12 PASS + 1 audit fail)
  - `CRF_v17_Discovery_Notes.md` (preliminary .md notes; superseded by paper)
- **Status**: Complete; compiled clean (0 errors, 0 overfull >5pt)
- **Integration target**: Part XIV (Methodology Programme), as two
  Notational Notes + brief reference to standalone paper
- **Two findings (now fully formalised in standalone paper)**:
  1. **FIND-AM01**: β_T precision truncation. 0.048% gap is correct only
     against 4-digit β_sim with chained roundings; true gap = 0.0006%,
     true tightening ≈ 800× (not 50×)
  2. **FIND-AM02**: ε₀ notational overload in K35. K35 uses ε_EIC
     ≈ 0.0075516147 (= G²/n(n+1) by inversion), not bare 1/n.
     Bare-default scripts fail K35 by ~17×.
- **Atomic units registered**: DEF-AM01..03, EQ-AM01..04, CLM-AM01..04,
  FIND-AM01..02
- **Required edits to v17.x master** (8 listed in paper §8.1):
  1. Add Notational Note for β_T precision (Part XIV)
  2. Add Notational Note for ε_EIC overload (Part XIV)
  3. Replace bare ε₀ → ε_EIC in K35 statement (Part IX)
  4. Add glossary entry for three ε₀ readings (Part I or appendix)
  5. Correct preamble line 123 false claim (errata)
  6. Add Gauge column to Master Status Table (Slot 2 dependency)
  7. Update Noether StepD revised: 0.048% → 0.0006%, 50× → 800×
  8. Add CLM-AM03: numerical integrity in CUIP STEP 6
- **Process recommendation (CLM-AM04)**: standalone-paper-first protocol
  formalised; this paper is the first instance of the protocol applied
  to its own creation

### Slot 4+: Future Papers  📋 PLACEHOLDER

Reserved for additional papers user is preparing. When new deliverables
arrive, append entries here following the slot template:
- File name + line/page counts
- Status (draft / revised / verified)
- Integration target (which Part of CRF_Complete)
- Atomic units to register
- Dependencies on prior slots

---

## 2. Integration Trigger

The v17.x integration session should be triggered when **any one** of:

1. ≥3 papers accumulated in this queue (batch efficiency)
2. User explicitly requests integration ("รวม v17.x ตอนนี้")
3. A new paper introduces conflicts with v17.0 that cannot be resolved
   in standalone form (forces immediate integration)
4. Master Status Table gauge column patch requested independently

---

## 3. Integration Session Workflow (Reference)

When triggered, the integration session must follow CUIP v1.1 STEP 0–10
in full:

1. **STEP 0 — Baseline**: measure v17.0 metrics (lines, sections, pages)
2. **STEP 1 — Atomic Extraction**: list every DEF/EQ/CLM/ASM/CNS to add
3. **STEP 2 — Dependency Map**: resolve cross-references between queued items
4. **STEP 3 — Insert Strategy**: copy v17.0 entire; insert after target sections
5. **STEP 4 — Conflict Resolution**: dual representation if any
6. **STEP 5 — Integration Write**: 3-layer (Clean/Technical/Trace)
7. **STEP 6 — Integrity Check + Master Loss Audit**:
   verify size ≥ baseline, no content removed
8. **STEP 7 — Reverse Test**: each queued source reconstructable from v17.x
9. **STEP 8 — Compile twice + size check**: pdflatex twice, ≥ baseline pages
10. **STEP 9 — Incremental Safety Loop**: re-audit dependencies
11. **STEP 10 — Style Compliance**: longtable, breakable boxes,
    governance note, gauge declaration

---

## 4. Pending Decisions for User

These decisions are deferred to the integration session, not blocked here:

- **D1**: Noether Z15 → Part XIII (as Paper 4) or new Part XV (standalone)?
  - Recommendation: Part XIII (honours v17.0 stated intent at line 149-150)

- **D2**: Master Status Table gauge column patch — separate revision
  (v17.0.1) or bundled with Noether integration (v17.1)?
  - Recommendation: bundled (single re-audit cycle)

- **D3**: Should the v17.0 preamble line 123 be corrected immediately
  ("Master Status Table: gauge column added") to "...gauge column pending
  in v17.1"? Or wait until v17.1 actually applies the patch?
  - Recommendation: wait — the discrepancy is documented here in the
    queue and will self-resolve when v17.1 lands

---

## 5. CRF_Complete v17.0 PDF Build  ⚠️ NOTED

**User report (April 2026)**: `CRF_Complete_v17_0.tex` exists but no PDF has
been generated. The previous session compiled the .tex but apparently did
not produce the PDF deliverable.

**Action**: when v17.x integration session runs, ensure the **Compile +
Final Size Check** step (CUIP STEP 8) produces both .tex AND .pdf.
Optionally: a separate "PDF-only build" session can be requested before
integration, to verify v17.0 compiles cleanly as currently committed.

---

## 6. File Hygiene

This file (`CRF_v17x_Integration_Queue.md`) should be:
- Updated whenever a new paper is added to the queue
- Read at the start of every CRF session to check accumulated state
- Archived (not deleted) once v17.x integration is complete —
  serves as audit trail of what entered v17.x and from which sources

---

\bigskip
*Governance Note: This queue follows CUIP v1.1 §"STEP 9 — Incremental
Safety Loop" and CRF Style Guide v3.2.*

*Citation: CRF Shadow Council Working Group (2026).
CRF v17.x Integration Queue — Pending Deliverables for Next Master Revision.*
