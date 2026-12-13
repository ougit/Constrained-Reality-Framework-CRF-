# CRF Unified Integration Protocol (CUIP v1.1)

*For every update of CRF_Complete — combining safeguards against Content Shrink, Semantic Drift, and Format Drift*

---

## Global Rule
CRF_Complete must fully replace every original source 100% without opening the source file.  
Both **size ≥ baseline**, **meaning preserved**, and **format consistent** are mandatory.

---

## Workflow (applies to every new or updated section)

### STEP 0 — Baseline & Source Tagging
- Measure baseline metrics: chars, lines, sections, boxes, tables, equations, PDF pages.
- Record values → new output must be ≥ in all metrics.
- Tag source: file, section, version → prevent origin loss.

### STEP 1 — Atomic Extraction
- Break new content into **atomic units** only:
  - Definition_i, Equation_i, Claim_i, Assumption_i, Constraint_i
- Do not merge or rewrite.

### STEP 2 — Dependency Mapping
- Each unit must include dependency list (Depends on: DEF-03, EQ-01, …).
- Build skeleton of CRF_Complete.

### STEP 3 — Insert Strategy
- Copy entire base version first.
- Insert new content at specified position (INSERT AFTER …).
- Never delete or shorten existing sections.
- If concept overlaps → use **merge mode** (identical / extended / conflicting).

### STEP 4 — Conflict Resolution
- If conflict → apply **dual representation**:
  - Version A (old), Version B (new), with usage conditions.
- Never delete the original.

### STEP 5 — Integration Write
- Must include 3 layers:
  1. Clean Layer (readable)
  2. Technical Layer (complete & precise)
  3. Trace Layer (source + mapping)

### STEP 6 — Integrity Check + Master Loss Audit
- Run integrity check → all metrics ≥ baseline.
- Audit: mark source section as preserved / transformed / split / not included (with reason).

### STEP 7 — Reverse Test
- Verify CRF_Complete can reconstruct the original section exactly.
- If not → FAIL.

### STEP 8 — Compile & Final Size Check
- Compile PDF twice.
- Ensure pages ≥ baseline.
- Report delta for all metrics.

### STEP 9 — Incremental Safety Loop
- After insert → audit → re-check dependencies → run consistency scan.
- Check for: duplicate definitions, conflicting equations, broken dependencies.

### STEP 10 — Style Compliance Check (NEW v1.1)
- Verify compliance with **CRF Style Guide v3.0**:
  - Box usage limited to derivedbox, formalbox, openqbox, keybox.
  - Notation matches canonical table.
  - Master Status Table uses longtable with correct arraystretch.
  - Closing sentence format present.
  - Governance Note included.

---

## CRF-Specific Lock
Do not alter:
- ds definition
- scaling law
- phase structure
- invariants
- normalization form  
→ Any change must raise **[CRITICAL CHANGE FLAG]**

---

## Failure Modes
1. Content Shrink → fix with baseline metrics.
2. Definition Drift → fix with ID (DEF-01).
3. Silent Override → fix with merge log.
4. Equation Mutation → lock symbolic form + checksum/hash.
5. Dependency Collapse → fix with mapping + audit.
6. Format Drift → fix with Style Compliance Check.

---

## Governance Note (NEW v1.1)
Every document updated under CUIP must include:

% Governance Note: This document follows CUIP v1.1 and CRF Style Guide v3.0

---

## Insight
CUIP v1.1 unifies **quantitative safeguards** (Update Protocol), **qualitative safeguards** (CMIP v1.1), and **format safeguards** (Style Guide v3.0).  
It prevents *loss of content*, *distortion of meaning*, and *format inconsistency*.  
CRF_Complete becomes a **single source of truth**: reproducible, auditable, and safe to evolve.