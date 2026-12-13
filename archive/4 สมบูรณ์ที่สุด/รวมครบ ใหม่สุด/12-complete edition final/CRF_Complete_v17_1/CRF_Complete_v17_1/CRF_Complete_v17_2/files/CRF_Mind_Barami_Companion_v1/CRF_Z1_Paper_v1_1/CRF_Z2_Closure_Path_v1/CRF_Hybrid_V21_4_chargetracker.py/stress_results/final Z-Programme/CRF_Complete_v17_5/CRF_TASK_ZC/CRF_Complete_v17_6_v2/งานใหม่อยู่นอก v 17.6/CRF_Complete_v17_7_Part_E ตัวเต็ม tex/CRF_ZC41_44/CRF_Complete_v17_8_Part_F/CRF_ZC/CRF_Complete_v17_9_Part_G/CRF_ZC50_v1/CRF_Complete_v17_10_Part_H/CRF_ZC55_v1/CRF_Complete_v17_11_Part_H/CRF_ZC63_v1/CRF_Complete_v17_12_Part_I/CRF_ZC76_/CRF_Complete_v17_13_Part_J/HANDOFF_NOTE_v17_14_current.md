# HANDOFF — CURRENT STATE (supersedes HANDOFF_NOTE_v17_13_ZC81_audit.md)

**Date:** June 2026
**Supersedes:** `HANDOFF_NOTE_v17_13_ZC81_audit.md` (that note is PRE-re-embed; its Section 3 plan is now DONE, and its Section 2 mis-states COR-ZC67-01 — see ε ground truth below. Do not start a session from the old note.)

---

## 0. READ FIRST — ε GROUND TRUTH (this is the loop-breaker)

Multiple sessions looped on the ε floor values. The apparent contradiction is NOT real. Memorize this:

**COR-ZC67-01 is ONE exact identity:** √(ε_EM·ε_W) = ε_base (sector factors C_EM/C_W cancel). It evaluates to a *different number on each layer's input pair*:

| input pair | √(ε_EM·ε_W) = | 
|---|---|
| ZC66/67 defined pair (ε_can base; 0.007446, 0.007655) | **ε_can = 0.007550** |
| ZC70/81/82 defined pair (ε_univ base; 0.007494, 0.007703–0.007705) | **ε_univ = 0.007599** |
| observed/empirical pair | **ε_SC = 0.007605** (ZC68: "0.007605 = COR-ZC67-01, identical"; +0.08% above ε_univ = ZC71 two-layer) |

- **COR-ZC67-01's headline value (ZC67/Part I, exact) = ε_can = 0.007550.** It is NOT ε_SC and NOT ε_univ. (The old audit note's "COR-ZC67-01 = ε_SC = 0.007605" is WRONG — that mis-attribution caused the loop.)
- The three values are **intentionally distinct** (different input pairs), not rounding drift, not a contradiction.
- **ε_W = 0.007703** in ZC70/71/Part I is the exact defined value — CORRECT. Some papers show 0.007705; same quantity, precision difference. A prior AI nearly destroyed correct work trying to "fix" 0.007703 → do NOT touch it.

**ZC66–69 are audited and correct. ZC81/82 are correct.** Do NOT "reconcile" the ε values, do NOT open an audit, do NOT edit COR-ZC67-01 lines. If a conflict seems present, you are reading one identity as three values — re-read this section.

Full reference: `CRF_epsilon_glossary_v2.md`. In-document guards: the boxed "ε FLOOR VALUES — VERIFIED CONSISTENT — DO NOT RECONCILE" notice in Part J (head of Cross-Part Connection Map) and in the Index (Quick-Reference Pack), plus `[DO-NOT-RECONCILE]` source comments at every COR-ZC67-01 line.

---

## 1. DONE (this work is complete — do not redo)

- **ZC81 v2 + ZC82 v2 re-embedded into Part J**, verbatim (headings demoted one level). COR-ZC81-02 → PM-ZC81-RETRACT-01; COR-ZC82-02 → PM-ZC82-RETRACT-02. Core THM/FIND/COR-01 of both intact. Both registered in the Cross-Part PM Registry (Delta).
- **Part J:** `CRF_Complete_v17_13_Part_J` — **96 pages, 0 undef / 0 missing-char / 0 err** (XeLaTeX, 3 passes). Includes the ε anti-hole box + DO-NOT-RECONCILE comments.
- **Index → v17.14:** `CRF_Complete_Index_v17_14` — 48 pages, clean. ZC81/82 entries updated for retractions; ε anti-hole box added to Quick-Reference Pack; version bumped with changelog. (This is an Index-level update over the unchanged v17.13 Part J file.)
- **Macro chain consolidated:** `CRF_v17_14_macro_patch.tex` — single self-contained file flattening v17_6→7→9→11→12→13 (200 macros, verified identical behaviour; Part J compiles 96 pp with it alone). Old chain files v17_6/7/9/11/12/13 + orphans v17_8/v17_10 are safe to delete. Part J now `\input`s the consolidated file.
- **ZC81/82 standalones:** retraction scar wording set to the value-neutral form ("distinct from the observed bracket ε_SC=0.007605; see ε notice"); standalones compile 11 pp each, clean.

## 2. REMAINING (small / optional)
- Repoint other Parts (A–I) `\input` from old macro patches → `CRF_v17_14_macro_patch.tex`, recompile each once to confirm, before deleting the old chain. (Only Part J verified this session.)
- Optional: rename Part J file v17.13 → v17.14 to match the Index (content already current).
- **GAP-ZC83-01** remains open by design: ontology of ε_SC = 0.007605 + closed form for the +0.08%. Do NOT start this unless directed.

## 3. PROCESS LESSONS (still binding — these are why the loop happened)
- **Read the source line-by-line BEFORE proposing any value/notation change.** The ε structure is simple (one identity, three pairs); every loop came from acting before reading. (Cost: 3 wrong fixes one session; ~2 days another.)
- **Chain/canonical macros win on embed**; do not `\renewcommand` toward a standalone's local definition (breaks Edition consistency).
- **Font:** literal Unicode Greek/arrows in text/heading/bold mode fail (Latin Modern has no glyph) — always math mode `$...$`.
- **PWA-DOWNSTREAM:** don't chase a downstream symptom; go to the upstream source. (See PWA draft.)
- Existing CRF objects + verified prior work take priority over new "fixes." When something looks wrong, ask "must I do more than change a value?" before editing.

---
*Governance files are read-only; merge this at the primary account. The old ZC81_audit note can be archived.*
