# CRF Corpus-Scale Pattern Report — v1

**Session context.** First whole-corpus read (Parts A–R, 18 volumes, ~1706 gap-mentions, 142 ledger rows, 68 UNRATIFIED gaps), performed alongside the BUG-GAP-VERDICT-UNDERIVABLE ratification-evidence extraction. All statistics below are machine-derived from the .tex sources on disk; line anchors available in `gap_evidence.json` / `gap_tight.json` / `gap_structured.json`. Status of every claim in this report: **OBS (corpus-geometry observation)** unless marked otherwise. Nothing here is promoted.

---

## P1 — The question economy is split along the matter/mind divide (OBS)

Where the 68 UNRATIFIED gaps live (home Part):

| Part | C | F | G | K | L | M | N | P | R | (no home) |
|---|---|---|---|---|---|---|---|---|---|---|
| gaps | 3 | 5 | 5 | 5 | 7 | 12 | **15** | 7 | 7 | 2 |

Where structured verdict-rows are *spoken* (any status, per Part): H = 33, N = 28, I = 26, O = 16, M = 15, F = 14, D = 10 …

Two regions behave as opposites:

- **Parts H and I (Wald program, gravity bridge)** speak the most verdicts in the corpus (59 rows combined) and home **zero** UNRATIFIED gaps. These arcs run **closed loops**: they open questions and consume them within one or two volumes. Part I alone records an "eight-closure event."
- **Parts M and N (mass-spectrum + quantum block)** home **27/68 = 40%** of all UNRATIFIED gaps, and of those, **19 are never mentioned outside their home Part** (ZC94–98 arc; ZC103–108; ZC111–122 block). These arcs run **open spirals**: questions accumulate and the corpus has not yet come back for them.

This is the E4-weakness diagnosis, now visible as gap-geometry rather than as a feeling: the mind/quantum side is not weaker in its claims — it is weaker in its **return visits**. The matter side gets revisited until its questions die; the mind side's questions are honest, registered, and *unvisited*.

## P2 — Why machine verdicts fail: the corpus writes transitions, not states (OBS → recommendation)

The decisive mechanism behind BUG-GAP-VERDICT-UNDERIVABLE was located during evidence extraction. The corpus's own tabulation convention is the two-column transition row:

```
GAP-ZC29-02 & Open (gravity, Part D/E) & Closed (COR-ZC72-01) \\
```

A naive row-reader (including this session's first extractor) reads the first status column — the **before** state — and emits a false OPEN; last-mention-wins reads the citation of the old state and emits a false attribution. Both failure modes reported in Bug Register v2.23 reduce to this single cause: **rows encode transitions, prose encodes history, and neither encodes present state.**

**Refinement proposed for the Forward Corrections convention** (extends the fix path already in the Register): the one-line verdict row should be a *state* declaration with an explicit transition arrow and an optional successor pointer, e.g.

```
GAP-ZC29-02 & Open -> CLOSED(R0) & by ZC72 (COR-ZC72-01) & successor GAP-ZC72-01 \\
```

With the arrow inside one cell, the state column is unambiguous and the ledger becomes derivable, including for partial closures.

## P3 — Questions live as chains; the ledger sees atoms (OBS)

Verified lineage: **GAP-ZC29-02** (gravity, opened Part D) → CLOSED at R₀ by COR-ZC72-01, *which opens* **GAP-ZC72-01** → closed at the algebraic level by COR-ZC75-01 → residues carried into Part J as "three inherited open items" on gravity evolution. The question never died; it moulted.

The Gap Lifecycle Ledger treats each ID independently, so a chain like this appears as one CLOSED row, one more row, and some prose — and the *living end of the chain* is invisible. This is a corpus-scale instance of the framework's own guiding intuition: **one structure appearing in different states across layers.** The gravity question is one thing; ZC29-02, ZC72-01, and Part J's inherited items are its states. A ledger that atomises the states loses the thing.

Practical consequence for the ratification pass: verdicts of the form CLOSED on a parent ID should carry the successor pointer, or the outsider-readable edition will present retired-looking rows whose questions are alive downstream.

## P4 — The silent block: a map of never-asked questions (OBS)

38/68 UNRATIFIED gaps are single-Part (never referenced outside home). They split into two species:

- **Young silence** (expected): Part R's 7 gaps (ZC156–167 arc) — the strata above them do not exist yet.
- **Old silence** (the finding): 19 gaps in Parts M/N, opened between ZC94 and ZC122, with zero cross-Part mentions and — for 8 of them (ZC96-01, ZC97-01, ZC108-01, ZC115-01*, ZC116-01, ZC120-01, ZC121-01, ZC122-01) — barely any verdict language even at home. These include the sector-indexed bridge (ZC96/97) and most of the ZC115–122 quantum block.

(*ZC115-01 has one Closed table row at home; flagged for author reading.)

These are not failures — every one is honestly registered. But together they form a *shape*: the corpus's largest contiguous region of registered-and-untouched questions coincides exactly with the E4 program's territory. If the Witness/E4 continuation needs a target list, this is it, pre-sorted by silence.

## P5 — Artery gaps (OBS)

Only 3 gaps reach 4 Parts: **GAP-ZC29-02** (gravity: D→E→G→I), **GAP-ZC29-03** (confinement: D→E→F→G), **GAP-ZC90-01** (mind-ratio: L→M→N→O). These are the corpus's arteries — the questions that organised multi-Part arcs. Notably, one artery per face: gravity (matter), confinement (matter), mind-ratio (mind). The mind face has produced exactly one artery so far; P1/P4 suggest the E4 continuation is where its second artery would come from.

## P6 — Ledger defects found in passing (for the governance batch)

1. **GAP-ZC72-01 and GAP-ZC110-02 have `--` in both the opened-by and home columns** of the Gap Lifecycle Ledger — orphan rows. Both have rich Part evidence (I-chain capstone; O-spiral μ closure by reframe per Bug Register v2.7), so this is a generator field-mapping defect, not missing history.
2. **The user-side NotebookLM verdict table** (this session's input) calibrates as follows against source: strong on Part F–H closure attributions (ZC46-01 by ZC47, ZC42-02 by ZC57, ZC88-01 by ZC89 all confirmed verbatim in prose), but it (a) covers only ~half of the actual UNRATIFIED set while including ~20 IDs that are not in it, (b) collapses partial closures to full (ZC29-02 "CLOSED by ZC72" — source says *partially closed, R₀ only*, successor chain live), and (c) contradicts recorded corrections in at least one case (ZC91-01 "REFRAMED by ZC92" — Part O's correction record states the open item *is* ZC91-01, the Barami-history functional). Use it as a hint list, ratify only from the worksheet quotes.

---

**Files produced this session:** `GAP_Ratification_Worksheet_v2.md` (68 entries, evidence + anchors, author fills verdicts), `gap_evidence.json` (all 1706 mentions), `gap_tight.json` (651 verdict-adjacent), `gap_structured.json` (table rows), `gap_reach.json`.

**Nothing in this report edits any governance file.** All items route to the ratification pass and the next governance batch by author decision.
