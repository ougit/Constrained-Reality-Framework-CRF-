# CRF Complete Edition — Handoff Note v17.12

**Session date:** May 2026
**Scope:** (1) Integrate ZC63 into Part H. (2) Create new Part I from ZC64–75.
**Status:** ✅ BOTH COMPLETE. All deliverables compiled to clean PDF.

---

## Deliverables (in /mnt/user-data/outputs/)

| File | Pages | Compile status |
|---|---|---|
| CRF_Complete_v17_12_Part_H.tex / .pdf | 137 | xelatex, 0 err / 0 undef / 0 overfull>10pt |
| CRF_Complete_v17_12_Part_I.tex / .pdf | 144 | **lualatex**, 0 err / 0 undef / 0 overfull>10pt |
| CRF_Complete_Index_v17_12.tex / .pdf | 34 | xelatex, 0 err / 0 undef / 0 overfull>10pt |
| CRF_v17_12_macro_patch.tex | — | 37 providecommands; shared by Part H & I |

**IMPORTANT — compiler:** Part I MUST be built with **lualatex** (many longtables
exceed pdf/xelatex's `\write` register limit → "No room for a new \write").
Part H and Index compile fine with xelatex.

---

## Part H v17.12 (ZC63 integration)

- ZC63 (Wald Correction Theorem) inserted as **new Part XLII**; the
  Cross-Part Connection Map auto-renumbered to **Part XLIII v17.12**.
- Closes/promotes: CONJ-ZC55-01 → **COR-ZC63-01** (Near-Formal).
  Opens: **GAP-ZC63-01** (TLS-spectral self-consistency) — later closed
  by ZC71 in Part I.
- Strictly additive "v17.12 Delta" added to the map. Reconstruction Test
  passed (DEF/LEM/THM/COR/FIND/GAP-ZC63-01 all present; abstract +
  Genealogy Map + closing poem intact). Growth 9097→9780 lines.

### Latent bugs fixed on first-ever real compile of Part H (all inherited, ZC50–62, NOT ZC63)
Part H v17.11 was never compiled (prior session wrongly believed no xelatex).
- 3 undefined macros `\lam \nZft \Tn` → `\providecommand` in patch.
- 3 malformed-math `\eps_{...}` double-subscripts → `\varepsilon_{...}`.
- 3 raw-underscore typos `CRF\_ZC60_v1.tex` (ZC60/61/62) → escaped.
- 2 overfull R-layer tables (ZC60, ZC59) → `p{}` columns.
→ Recorded as **PM-V17_12-MACRO**.

---

## Part I v17.12 (ZC64–75, NEW VOLUME)

Four thematic clusters + Connection Map, continuing part numbering
(`\setcounter{part}{43}` → first \part = XLIV):

- **Part XLIV** — ZC64–65: Prediction Registry & R-Layer Bridge
- **Part XLV** — ZC66–68: Sector Floor, Sector Ratio, Born-Chain Self-Consistency
- **Part XLVI** — ZC69–71: K14 Exact & Tier-1 Closures (ZC71 closes GAP-ZC63-01)
- **Part XLVII** — ZC72–75: Gravity & ℤ₁₅ Uniqueness Capstone
- **Part XLVIII** — Cross-Part Connection Map (Part I) v17.12

### Second eight-closure event
GAP-ZC66-01, GAP-ZC68-01, GAP-ZC64-01, GAP-ZC69-01, GAP-ZC63-01,
GAP-ZC72-01, CONJ-ZC73-01, GAP-ZC29-02 (at R₀).
- **K14** (F·φ_gold²=4) promoted to **EXACT** (ZC69, 0.000%).
- **Gravity** GAP-ZC29-02 closed at R₀ (ZC72 Vacuum Sector; ZC75 Gravity
  Dimensional Bridge, COR-ZC75-01 algebraic).
- **ℤ₁₅ uniqueness**: COR-ZC74-01 proves 3×5 ladder exclusive (closes CONJ-ZC73-01).

All 12 bodies embedded verbatim (each ships its own Genealogy Map +
R-Layer Note). Reconstruction Test: 19 key atomic units + 12 abstracts +
12 genealogy maps + closing sentence all present.

### Part I integration scars
- **PM-ZC69-SPECTRAL-01** (in source): K14 spectral proof adjacency convention.
- **PM-V17_12-EPSTLS**: ZC68/70 write `\epsTLScan` (ε_can^TLS), ZC71 writes
  `\epsTLS` (ε_TLS). Both preserved; ZC68/70 bodies renamed at embed time.
- **PM-V17_12-NOTATION**: chain defines `\aEM`=α_EM^{R_0}, `\epsEM`=ε_0^{EM},
  `\epscan`=ε_0^{can}, `\swsq`=sin²θ, but ZC64–75 sources define them WITHOUT
  the trailing superscript and write it explicitly in body (→ double-superscript).
  Reconciled via `\renewcommand` block in Part I preamble AFTER `\input{patch}`.
  Chain + sources unmodified (No-Loss). **This override block is Part-I-local.**

---

## Macro chain (closed)
`v17_12 → v17_11 → v17_9 → v17_7 → v17_6` (root; v17_6 restored to project
this session). v17_10 bypassed per v17_11 lineage. v17_12 patch adds:
ZC63 macros (`\Wc \xcan`), 3 latent (`\lam \nZft \Tn`), `\emergencystretch`,
29 Part I source macros (GNow, GRzero, Pnow, Pzero, tnow, epsuniv, agrav,
phigSq, KsSq, … ), and `\epsTLScan`. Part I notation overrides live in the
Part I .tex (not the patch).

---

## ⚠️ OPEN GOVERNANCE FLAG — Shadow Council leak (needs USER decision)
3 inherited mentions in formal Part H .tex (~lines 1075, 1087, 1595:
"The Council session before ZC51/ZC52 pursued…"). Violates Shadow Council
Exclusion but is inherited Failure-Stance scar (NOT from ZC63 or ZC64–75).
NOT deleted (would violate No-Loss). Choose: (a) delete, (b) reword removing
"Council", (c) accept as exception. Does NOT block any deliverable.

---

## Index v17.12
- Added volume-overview rows for **Part H** (XXXVIII–XLIII, ZC50–63) and
  **Part I** (XLIV–XLVIII, ZC64–75). Note: v17.11 index had NO Part H row.
- Added full Part I section (Volume Abstract, Cluster Map, Key Closures).
- Added v17.12 changelog block; updated title/date/footer to v17.12.

## Next steps
- Resolve Shadow Council leak (user decision).
- GAP-ZC65-01 (exact ε₀ fully closed) and running R₁ gravity bridge remain open.
- Edition is now Parts A–I (9 volumes).


---

## Addendum — follow-up session (same May 2026 batch)

Three fixes requested after first delivery:

1. **Shadow Council leak resolved (option B).** The 3 inherited Council
   mentions in Part H (PM-ZC51-01, PM-ZC52-01) were reworded to author
   voice ("An earlier exploration before ZC51/ZC52 pursued…"). Scar
   content is preserved 100% (Failure Stance intact); only the attribution
   changed. Part H recompiled clean (137pp). **No "Council" string remains
   in any formal .tex.**

2. **Part I font/bold fixed.** Root cause: the shared preamble loaded
   fontspec + Latin Modern Roman only inside `\ifxetex`, so under lualatex
   it silently fell back to Computer Modern (different look, no bold/thin
   contrast, no Thai font). Fix: changed the guard to `\iftutex` (true for
   BOTH xelatex and lualatex) and added `\usepackage{morewrites}` so the
   many longtables no longer exhaust the `\write` pool under xelatex.
   **Part I now compiles with xelatex — same engine and identical
   appearance as Part H.** (lualatex still works too.)

3. **Master Z-Programme Status Table added to Part I.** Part I's Connection
   Map previously had only a "Master Closure Table"; it now includes the
   full **Master Z-Programme Status Table — v17.12 Delta (Part I)** in the
   same 3-column form as Part H (status changes / new theorems / new
   corollaries / new registry+defs / new conjectures+open), covering all of
   ZC64–75. A "story in three movements" narrative box (promise → payment →
   capstone) was added to the head of the Connection Map for readability.

**Part I final: xelatex, 145 pages, 0 err / 0 undef / 0 missing-\$ /
0 overfull>10pt.** Reconstruction Test passed (13 abstracts, 12 genealogy
maps, all key atomic units, Master Table, narrative present).

### Build pipeline for Part I (important for future regeneration)
`python3 assemble_partI.py && python3 post_fix.py && xelatex ×3`
- `assemble_partI.py` — builds the volume (now injects the dual-engine font
  block and the single volume ToC + ToC neutralizer).
- `post_fix.py` — applies 10 formatting-only overfull fixes (table column
  widths, three long display-math chains broken into `aligned`). **These
  must be re-applied after every assemble**, since assemble regenerates
  the body from sources.


---

## Addendum 2 — Index improvements (same batch)

User reported Part I "looked missing" from the Index. Diagnosis: it WAS
present, but (a) the Part I `\section` had been inserted out of order
(before Part F/G/H), and (b) the word "Part" is overloaded — the old
foundations volume (Part A) internally labels its running `\part` units
"Part I, II, III…" in Roman numerals, which collides visually with the
new "Part I" = ZC64-75 volume. Council (Index Architecture session)
resolved with four formal changes:

1. **Section order fixed** — Part I section moved to the end (after Part H);
   the index now reads A-B-C-D-E-F-G-H-I, matching the overview table.
2. **Master Navigation Table** — the volume overview was upgraded to a
   5-column table (Volume | Roman parts | ZC papers | Theme | Version)
   covering all 9 volumes, with an explicit ZC-paper column.
3. **Disambiguation note** — a paragraph above the table states plainly
   that "Part I" (the file/volume) vs "Part I" (a Roman-numeral `\part`
   inside Part A) are distinct.
4. **Part XLVIII description** synced to the volume (now mentions the
   "story in three movements" narrative and the Master Z-Programme Status
   Table added to Part I this session).

**Index v17.12 final: xelatex, 35 pages, 0 err / 0 undef / 0 overfull>10pt.**
Note: when editing the nav table, `\part` must be written as literal text
(escaped or quoted) — a bare `\part` control sequence breaks the tabular.
