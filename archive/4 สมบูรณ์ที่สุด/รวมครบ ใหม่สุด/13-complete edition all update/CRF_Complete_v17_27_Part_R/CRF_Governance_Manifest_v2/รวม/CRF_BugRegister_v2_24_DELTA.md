# CRF Bug Register v2.24 — DELTA DRAFT (session July 2026)

Draft entries for the author to merge into CRF_Bug_Register_v2_24.md. Nothing below edits any existing file.

---

## 1. BUG-GAP-VERDICT-UNDERIVABLE — MED, OPEN -> PARTIALLY RESOLVED

**Resolution record (this session).**
- Evidence pass over full corpus A–R (all 18 Parts on disk for the first time): 1706 gap-mentions extracted, 651 verdict-adjacent, 87 structured table rows. Artifacts: GAP_Ratification_Worksheet_v2.md, gap_evidence.json.
- 24 verdict rows ratified from explicit source statements (GAP_Ratification_Table_v2_FINAL.md, Section A), 6 rows ratified as annotated-OPEN, 1 held UNRATIFIED for lack of any statement, ~37 remain honestly UNRATIFIED (Part M/N silent block dominant).
- **Root cause identified:** the corpus writes *transitions* (`GAP-x & Open & Closed (COR-...)`) and prose writes *history*; nothing writes present state. All three failed auto-verdict schemes reduce to this one cause. Convention adopted for Forward Corrections: state row with transition arrow and optional successor pointer — `GAP-x & Open -> CLOSED(R0) & by ZCnn & successor GAP-y`.
- **New conflict instance recorded (the species this bug predicted):** GAP-ZC29-03 — COR-ZC33-01 (Part E, L2187) declares it closed; Part F registry (L1466) says "unchanged — Near-Formal (partial), items 1+3 closed, item 2 open". Present-to-past rule applied; Part F stands. Ratified as OPEN(partial).
- **Residual:** the ~37 UNRATIFIED rows await either future closing papers or a second author pass; the worksheet carries their evidence. Status: PARTIALLY RESOLVED, not closed.

**Scar preserved (PM-RATIF-01).** Two external-tool verdict tables (NotebookLM) were submitted during this pass. Calibration against source: majority of rows correct, but systematic failure modes confirmed: (i) over-collapse of partial/conditional/qualified closures to plain CLOSED (ZC29-02, ZC72-01, ZC76-01, ZC114-01(ii), ZC17-01, ZC17-03); (ii) coverage gap — only ~half of the actual UNRATIFIED set, plus ~20 out-of-set IDs; (iii) at least one direct contradiction of a recorded correction (GAP-ZC91-01 "REFRAMED by ZC92" vs the ZC128.10 correction — the same mis-citation recurring a second time); (iv) fabricated attribution (GAP-ZC21-00 "RETIRED by ZC21-v2" — no retire language exists). Lesson unchanged from the bug's opening: external synthesis is a hint list; ratification only from grep of source.

## 2. NEW: BUG-QR-SEAM-DEFERRALS — MED, OPEN

**Symptom.** Part R papers carry governance deferrals that point at "Part Q assembly," but the v17.27 volume split ended Part Q at ZC155 and Part Q was assembled and closed before these papers were written. The pointers now reference a seam that no longer exists. Confirmed instances (grep, Part R):
- ZC161 [R L4890]: "Index registration (zcbox block + gap-row for GAP-ZC159-01 closure) deferred to Part Q assembly"
- ZC166/ZC167 [R L8402]: "GAP-ZC165-01 ... Index annotation deferred to Part Q assembly"
- ZC167 [R L9280, L9390]: "Epoch-scope lattice annotations proposed, deferred to Part Q assembly"; "deferred to Part Q (opens {69})"

**Impact.** Three classes of pending work are orphaned: Index registrations for ZC159-01/ZC164-01/ZC165-01 closures, the {69} counter chain, and the epoch-scope lattice annotations (see item 3).

**Fix path.** (a) Re-point all "deferred to Part Q assembly" in Part R to "deferred to next Foundational Strata / Index update"; (b) execute the orphaned items in that update; (c) add a routing rule: deferral targets must name an *event type* (next Index rebuild / next strata update), never a volume, since volume boundaries move.

## 3. NEW: PENDING-EPOCH-SCOPE-ANNOTATIONS — carried work item (not a bug)

**Source of truth:** ZC167, formalbox "Epoch-scope consequences (proposed)" [R L8948] and REC-ZC167-01 [R L9273, L9335]. Verified on disk this session.

**Annotation block, ready for the Foundational Strata (Parts A/B) lattice rows at next update:**

```
% ---- Epoch-scope lattice annotations (from ZC167 / REC-ZC167-01) ----
% The disorder-based quantities are ACTIVITY-ERA quantities,
% valid for t << tau_{1/2}(F_0) and drifting thereafter:
%   f_12    = d_s/2            -- resonance; decays on the ZC166 census clock
%   phi_var = 1/2 - 1/n^2      -- measured era value 0.4844; era-end measured
%                                 in-engine: 0.4844 -> 0.0009 -> 1e-13
%   F                          -- wave amplitude, transient of the deciding era;
%                                 F -> 1 as the wave dies
%   beta                       -- carries the 53% activity-era amplification;
%                                 beta -> beta_plain at full sync
% All published identity windows sit inside the era [R L9200].
% ---------------------------------------------------------------------
```

**Index metadata correction:** change the ZC167 note "deferred to Part Q assembly" to "deferred to next Foundational Strata update" (prevents historical loss; see BUG-QR-SEAM-DEFERRALS).

## 4. Ledger repairs (generator input)
- GAP-ZC72-01: opened-by = ZC72 (COR-ZC72-01 [I L7512]); home = I.
- GAP-ZC110-02: opened-by = ZC110; home per author convention (N-era question, O-era resolution).

## 5. Execution order after author merge
1. Merge this delta into Bug Register v2.24.
2. Paste GAP_Ratification_Table_v2_FINAL.md Section A blocks into each master Part's Forward Corrections.
3. Apply the two ledger repairs + Index metadata correction.
4. Re-run crf_index_gen.py -> Index Gap Lifecycle Ledger regenerates (~37 UNRATIFIED remain, all honest).
5. Epoch-scope annotation block enters Parts A/B at the next Foundational Strata update (tracked by item 3).
