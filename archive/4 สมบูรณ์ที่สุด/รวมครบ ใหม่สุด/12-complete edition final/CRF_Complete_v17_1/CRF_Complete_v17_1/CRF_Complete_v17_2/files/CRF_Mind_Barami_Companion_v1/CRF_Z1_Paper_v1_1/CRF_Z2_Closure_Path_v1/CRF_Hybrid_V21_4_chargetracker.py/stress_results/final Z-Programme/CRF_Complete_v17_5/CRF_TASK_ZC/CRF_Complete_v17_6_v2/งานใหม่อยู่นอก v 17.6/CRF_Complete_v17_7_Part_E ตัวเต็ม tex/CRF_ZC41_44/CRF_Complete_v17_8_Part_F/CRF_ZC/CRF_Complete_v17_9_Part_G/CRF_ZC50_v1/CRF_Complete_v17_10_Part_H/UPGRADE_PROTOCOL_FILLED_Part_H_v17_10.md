# CRF Complete Edition Upgrade Protocol — Part H v17.10 (FILLED)

**Filled by:** Claude session (May 2026)
**Source template:** `CRF_Complete_Edition_Upgrade_Protocol_v1.md`
**Governance:** CUIP v1.1 · Style Guide **v3.3** · Gauge Fix Rule v1.0 · Lexicon Lock v4

---

## SECTION A — Upgrade Identity

| Field | Value |
|---|---|
| **New Part Letter** | `H` |
| **New Version** | `v17.10` |
| **Previous Part** | Part G v17.9 |
| **New Part file** | `CRF_Complete_v17_10_Part_H.tex` |
| **Part number range** | Parts XXXVIII–XL |
| **Part counter offset** | `\setcounter{part}{37}` (continues from XXXVII) |
| **Reason for new session** | New cluster: ZC50–54 cluster (Wald + Spectral + Self-Consistency) |
| **Decisions already locked** | See Section B |

---

## SECTION B — Locked Decisions

| # | Question | Answer | Note |
|---|---|---|---|
| Q1 | New Part structure | 3 sub-parts: Wald Cluster, Spectral Bridge, Cross-Part Map | Mirrors Part G's tri-part structure |
| Q2 | Structural pattern reference | Part G v17.9 (Parts XXXV-XXXVII baseline) | Same overall layout |
| Q3 | Special upgrade pattern (5-component) | **NONE** — no Axiom/foundational object retired in this Part | All gap closures are Z-Programme internal |
| Q4 | Style Guide compliance | **v3.3** (new — created in this session) | layerbox + genealogybox now standardized |
| Q5 | R-Layer Note handling | mandatory per Style Guide v3.3 Section 19 | ZC52, 53, 54 already have it |
| Q6 | Genealogy Map handling | mandatory per Style Guide v3.3 Section 20 | ZC53, 54 already have it; ZC50, 51, 52 do not (predate standardization) |
| Q7 | Macro patch strategy | Centralized via `CRF_v17_10_macro_patch.tex` extending v17.9 | Add layerbox + genealogybox + colors here |

---

## SECTION C — Incoming Documents

### C1. Current state of /mnt/project/

| Part | Version | Lines | Pages | Status |
|---|---|---|---|---|
| Part A | v17.5 | 3,950 | ~55 | stable |
| Part B | v17.5 | 5,941 | ~80 | stable |
| Part C | v17.6 | 14,343 | ~190 | stable |
| Part D | v17.6 | 11,370 | ~155 | stable |
| Part E | v17.7 | 9,058 | 125 | stable |
| Part F | v17.8 | 6,606 | 100 | standalone, 0 errors |
| **Part G** | **v17.9** | **4,286** | **58** | stable (current head) |
| Index | v17.9 | 1,811 | 30 | current |

### C2. New documents to integrate

| File | Lines | Type | Cluster |
|---|---|---|---|
| `CRF_ZC50_v1.tex` | 554 | Physics — Wald Correction (candidate) | Part XXXVIII |
| `CRF_ZC51_v1.tex` | 583 | Physics — Boundary Correction Theorem | Part XXXVIII |
| `CRF_ZC52_v1.tex` | 680 | Physics — ℤ₁₅ Fiedler Exactness | Part XXXIX |
| `CRF_ZC53_v1.tex` | 768 | Physics — Bottleneck Bridge Theorem | Part XXXIX |
| `CRF_ZC54_v1.tex` | 769 | Physics — Wald Self-Consistency Theorem | Part XXXIX |

**Total source: 3,354 lines → expected Part H size: ~3,400–3,800 lines (after strip/demote)**

---

## SECTION D — Pre-Work Audit

### D1. Cross-document dependency network

```
ZC50  ← (no priors; introduces CONJ-ZC50-01)
ZC51  ← ZC50 (extends FIND-ZC50-03, promotes CONJ-ZC50-01 via continuum limit)
ZC52  ← Part B (LEM-Z302), ZC48, ZC42 (gap origin), ZC50
ZC53  ← ZC48 (Lock-Ratio), ZC52 (Fiedler), ZC50 (Wald Identity) — 3-branch convergence
ZC54  ← ZC51 (boundary theorem), ZC50 (Wald Identity), ZC38 (CONJ promoted),
        ZC42 (Wald residual reframed), Part B (T_avg + Jaynes), Part E (K14)
```

**Dependency-safe integration order:** `ZC50 → ZC51 → ZC52 → ZC53 → ZC54` (already in numerical order, which matches dependencies — good)

### D2. Macro conflicts

Pre-checked against v17.9 macro patch:

| Macro | Source | v17.9 patch | Resolution | Method |
|---|---|---|---|---|
| `\eps` | ZC50-54 | already provided | identical | `\providecommand` (idempotent) |
| `\ds`, `\nm` | ZC50-54 | already provided | identical | `\providecommand` |
| `\Tavg` | ZC50, 51, 54 | NOT in v17.9 patch | **NEW** — add to v17.10 patch | `\providecommand` |
| `\Ks` | ZC53, 54 | NOT in v17.9 patch | **NEW** — add to v17.10 patch | `\providecommand` |
| `\lam` | ZC50-54 | NOT in v17.9 patch | **NEW** — add to v17.10 patch | `\providecommand` |
| `\Zth`, `\Zfi`, `\Zft` | ZC53 | NOT in v17.9 patch | **NEW** — add to v17.10 patch | `\providecommand` |
| `\GammaCRF` | ZC54 (likely) | v17.6 provides | identical | `\providecommand` |
| `\tZ` | ZC53 (via `\tZ{3}`, `\tZ{5}`) | v17.9 provides | identical | `\providecommand` |
| `\phitot` | ZC50, 51, 53 | v17.9 provides | identical | `\providecommand` |
| `\layerbox` env | ZC52, 53, 54 | NOT yet centralized | **NEW** — add to v17.10 patch | `\newtcolorbox` (guarded by `\providecommand{\layerboxdefined}` check) |
| `\genealogybox` env | ZC53, 54 | NOT yet centralized | **NEW** — add to v17.10 patch | same |

**Resolution:** Add new macros + tcolorbox environments to `CRF_v17_10_macro_patch.tex` using `\providecommand` and `\@ifundefined` guards. No silent override.

### D3. Figures

Pre-checked: No `\includegraphics` calls in any of ZC50–54 (all 5 papers are pure text/math).
→ Skip figure handling.

### D4. Key gap closures and status changes

| Item | Status before | Status after | Closed by | Note |
|---|---|---|---|---|
| `CONJ-ZC50-01` | New Near-Formal Candidate | Promoted to exact identity | COR-ZC51-01 (continuum limit) → COR-ZC53-02 (mechanism) | Two-step promotion |
| `GAP-ZC52-01` | Open (R_0 bridge to CONJ) | CLOSED | COR-ZC53-01 | Bottleneck Bridge mechanism |
| `CONJ-ZC38-01` | Open (since Part E) | **Promoted to THM-ZC54-01** | ZC54 (Wald Self-Consistency Theorem) | **Major closure** |
| `GAP-ZC42-02` (0.16% Wald) | Inherited by PM-ZC45-01 in Part G | **REFRAMED, not closed** | COR-ZC54-02 (gap decomposition) | Failure Stance: not closing, just reframing |
| `FIND-ZC50-03` (2d_s = n_m+1) | Born in ZC51 as bridge | Exact identity | (registered in ZC51) | Twin-prime/totient bridge |
| `OBS-ZC44-01` (φ(15)=8 bijection) | Open (Part F) | Still open | (no new bridge) | Carries forward |

### D5. Phase Misalignments expected in Part H

| PM ID | Source | Scope |
|---|---|---|
| `PM-ZC50-01` | ZC50 paper (seed-42 outlier) | Wald residual numerical scar |
| `PM-ZC51-01` | ZC51 paper (wrong path) | Initial approach failed before continuum limit found |
| `PM-ZC52-01` | ZC52 paper | Product-correction path that didn't work |
| `PM-ZC53-01` | ZC53 paper (probe-related) | Verify in source |
| `PM-ZC54-01` | ZC54 paper | Verify in source |

### D6. No-Loss Integrity Check

**D6-A. Merge Log** (concept overlaps with existing CRF objects):

| Existing | Incoming | Resolution | Action |
|---|---|---|---|
| `λ·T_avg` Wald formula (Part B Near-Formal) | CONJ-ZC50-01: `λ·T_avg = (n-1)·29/30` | **Extension** (existing form refined with 29/30 factor) | Merged via ZC50 derivedbox |
| `Fiedler value λ_2` (Part B/D) | THM-ZC52-01: `Fiedler_norm(ℤ_15, Z201) = 1/2` exact | **Refinement** (gives exact R_0 form for prior R_max measurement) | Merged — both forms preserved (R_0 exact + R_max measurement) |
| `T_avg + Jaynes` (Part B) | THM-ZC54-01 uses these | **Identical use** | No conflict |
| `K^*` (Part B K-cluster) | LEM-ZC54-01 (K* as δ-chain constant) | **Identical** (formalizes existing object) | No conflict |
| `α_i^R_0 = φ(d_i)/15 · G` (THM-ZC29-01) | Used by LEM-ZC48-01 in ZC53 Branch A | **Identical** | No conflict |

**D6-B. Dual Representation:** No conflicting overwrites → not needed for Part H.

**D6-C. Reconstruction Test:** Will run post-compile.

**D6-D. Anti-Drift Check (pre-compile):**
- [x] No equation rewrites without proof of equivalence
- [x] Symbolic relationships preserved (LEM-ZC54-01 formalizes K*; doesn't change it)
- [x] Asymptotic behavior preserved (continuum limit in ZC51 verified by source)
- [x] Parameter coupling preserved (all derivations within T-canonical gauge)

---

## SECTION E — Part Structure

```
Part H (v17.10)
├── Part XXXVIII: Wald Correction Cluster (ZC50–51)
│      Narrative: candidate → continuum-limit theorem
├── Part XXXIX:  ℤ₁₅ Spectral Bridge & Self-Consistency (ZC52–54)
│      Narrative: spectral root → 3-branch convergence → parameter-free system
└── Part XL:     Cross-Part Connection Map v17.10
       (extends Part XXXVII / v17.9 Map)
```

**Part numbering:**
- Part H starts at Part XXXVIII (Roman numeral 38)
- Continues from Part XXXVII (last in Part G)
- `\setcounter{part}{37}` at file top

---

## SECTION F — Embedding Strategy

**Baseline:** Part G v17.9 (no deviation expected).

1. Strip preamble (documentclass...begin{document}) of each ZC source
2. Strip `\maketitle` of each source
3. Demote sections:
   - `\section` → `\subsection`
   - `\subsection` → `\subsubsection`
   - `\subsubsection` → `\paragraph`
4. Inline-flatten (no `\input{body.tex}`)
5. Macro patch separated as `CRF_v17_10_macro_patch.tex`
6. Cross-Part Connection Map as last sub-Part (delta from v17.9)

**Deviation from baseline:** None planned.

---

## SECTION G — Special Upgrade Sections

**Not applicable for Part H** — no Axiom or foundational object retired in this Part.

All closures are Z-Programme internal (CONJ → THM promotions, GAP → COR closures), which are recorded in standard Master Status Table delta + Cross-Part Connection Map.

---

## SECTION H — Governance Locks (fixed)

- CUIP v1.1 — No Silent Deletion
- **Style Guide v3.3** (new — created this session)
- Gauge Fix Rule v1.0 — T-canonical (d_s=3, n_m=5 exact)
- **CRF Lexicon Lock v4** — เสถียรภาพไม่อิสระ/อิสระ
- Single Volume Stratified
- CRF Failure Stance — PM preserved as scar tissue
- Shadow Council Exclusion
- PWA-1 through PWA-6 binding

---

## SECTION I — Compile Environment

| Setting | Value |
|---|---|
| Engine | `xelatex` (Thai/Pali required) |
| Passes | 3 (TOC + cross-refs) |
| Interaction mode | `-interaction=nonstopmode` |
| Overfull threshold | ≤5pt OK; >10pt MUST fix |
| Blank page check | mandatory |

**Previous baseline:** Part G v17.9 — 58 pages, 0 errors.

---

## SECTION J — Deliverables Checklist

- [ ] `CRF_Complete_v17_10_Part_H.tex` — inline-flatten, single file
- [ ] `CRF_v17_10_macro_patch.tex` — extends v17.9 with new macros + layerbox/genealogybox
- [ ] `CRF_Complete_Index_v17_10.tex` — updated from v17.9
- [ ] `HANDOFF_NOTE_v17_10.md` — filled for next session
- [ ] `CRF_Document_Style_Guide_LaTeX_Version_3_3.md` — already delivered separately

**Note:** PDF compilation deferred until file is ready (current environment has bash tool disabled per filesystem_configuration). User will compile locally.

---

## SECTION K — Work Queue

Status: `0%`

| # | Task | Status | Notes |
|---|---|---|---|
| 1 | Verify all incoming documents complete | [x] | All 5 files present, 3,354 lines total |
| 2 | Create Part structure skeleton | [ ] | |
| 3 | Resolve macro conflicts | [ ] | Add to v17.10 patch |
| 4 | Embed documents verbatim (ZC50→54) | [ ] | |
| 5 | Build special upgrade sections | N/A | None for Part H |
| 6 | Build Cross-Part Connection Map v17.10 delta | [ ] | |
| 7 | Update Master Status Table | [ ] | |
| 8 | Compile + verify (deferred to user) | [ ] | bash disabled here |
| 9 | Update Index v17.9 → v17.10 | [ ] | |
| 10 | Generate all deliverables | [ ] | |
| 11 | Fill HANDOFF_NOTE for next session | [ ] | |

---

## SECTION L — Session Notes

**Style Guide v3.3 created in this session.** Previous v3.2 was Part-A-era; v3.3 syncs to Parts A→G actual usage and standardizes:
- layerbox (from ZC52 experimental form)
- genealogybox (from ZC53 introduction)
- Lexicon Lock v4 (เสถียรภาพไม่อิสระ/อิสระ)
- Multi-Part architecture documentation

**ZC50, ZC51, ZC52 predate Genealogy Map standardization.** They will be embedded as-is (no retroactive Genealogy Map addition) — preserves authenticity. Style Guide v3.3 has backward-compat clause for this.

**Compile deferred:** This session's filesystem has bash disabled, so compile/PDF generation will happen in a follow-up session or on user's local machine. Source files will be fully prepared and ready.

**Major closure expected:** CONJ-ZC38-01 (open since Part E) → THM-ZC54-01. This is the biggest single closure in v17.10.

**Failure Stance preserved:** GAP-ZC42-02 (0.16% Wald) reframed by COR-ZC54-02 but NOT closed. PM-ZC45-01 inheritance chain continues.

---

*Filled: May 2026 for Part H integration*
