# CRF Bug & Hazard Register — v2.26
### v2.26 update: **The ZC177–182 arc + Part T assembly (July 2026).**
Six standalone papers written and compiled (all 0/0/0/0/0), assembled as
**Part T = ZC177–182** (v17.29, Parts LXXX–LXXXI, 64 pp, 0 err / 0 undef /
0 missing-char / 0 font-shape / **0 overfull >10pt**; 2 movements + volume
synthesis + Connection Map). **Macro patch → v17_29 CONSOLIDATED** (single
self-contained file, NO `\input` chain per standing standard): v17_28
flattened + **1 net-new** `\providecommand` (`\physmeaning`, hoisted from the
Part T standalone preambles per Protocol §V2c); **0 net-new boxes** — Part T
used only guarded box vocabulary already carried. Defects/scars only; arc
content routes to the Index.

**FOUR NEW ENTRIES this session: two pedigree/erratum bugs (one closed by
genealogy, one annotation), one evidence-replacement, one fence entry; plus
three PM scars.**

**BUG-F12-DS2-LABEL (NEW, MED → CLOSED-BY-GENEALOGY + ANNOTATION).** The
chain step "f₁₂ = d_s/2 = 3/2: Kuramoto sub-threshold. **Derived**"
(`CRF_21_Final_v2` §2, March 2026) and its downstream use as "the Kuramoto
prediction f₁₂ = d_s/2 = 3.031/2 = 1.516" (`CRF_V20_4_Paper`) are a
**category transplant in a load-bearing clause** — the same species as
BUG-SIGMA-OMEGA-PEDIGREE, found by the same method (refusal to accept a
value without ancestry). **Genealogy, source-verified:** (1) **WaveDeriv v2**
derives, causes-first, the *dimension-free* sub-threshold value: K_eff/K_c ≈
0.11 is fixed by (ε₀, n) alone → uniform phases → Var[cos] = ½ → f₁₂ = 3/2,
**no step uses d_s**; (2) the same document's "What Remains Open" box states
that the identity |β| = d_s/(2 ln 2) *requires* F = d_s/2 = 1.500, that the
field value 1.526 misses it by 1.7%, and that closing it needs a cancellation
proof — **a requirement, not a result**; (3) `CRF_21_Final_v2` writes the
requirement and the derivation as one line, marked "Derived", the equality
holding only because d_s = 3 at the gauge point; (4) V20.4 lets the label
*generate numbers* (a measured d_s divided by two) that the underlying
derivation never predicted. **ZC177's n-scan is the instrument that separates
the fused pair** and rules for the phase reading (NOT-ZC177-01: f₁₂(fire)
flat to 0.009 while d_s moves 0.512; corr −0.12). **Disposition:** the label
is killed as an identification; the sub-threshold 3/2 is kept as the
surviving content; both source lines are ANNOTATED, not erased (No-Loss).
**Rule (restated, third instance): when two quantities agree at the gauge
point, record the shared ancestor, never the equality.**

**BUG-BETA-SPECTRUM-EVENTLEVEL (NEW, MED → ANNOTATION).** Part B's row
"Beta spectrum: β(d_s) = d_s·𝒢 per phase — **Derived**" (Phase 0/1: 𝒢 =
0.737; Phase 2: 3𝒢 = 2.2121) predicts a ×3 jump in the per-event price
across the percolation transition. **Never measured until ZC179**, because
every prior probe scanned the *embedding* axis while the claim lives on the
*phase* axis inside one run. Measured: |β|_PRE = 2.3054 (n = 3171, all
tiers, f_II < 0.147, node mass ≈ 1.15), |β|_POST = 2.1502, ratio **0.933**
where the ladder predicts 3; deviation 7.2% < the 15% KILL gate; audit
passed all seeds (event→sweep map exact; marker crossing s* = 43/44/43).
**Disposition:** the spectrum row is ANNOTATED with the event-level KILL
(append-only; the row is not erased and the algebraic statement is not
contradicted at aggregate level). **K11's n-form is untouched and upheld**:
β = ln(n)/D₀ = ln 8/D₀ = 2.2121 predicts flat from event one and matches
2.31/2.15/2.28 within ≈5%. **Related scope note (FIND-ZC179-01, recorded
not as a bug but as a scoping correction):** TLS v2/v3 certification of the
d_s-dependence is **conditional** — `DS_GEOM = 3.031` is hardcoded input and
the trajectory is a modelled sigmoid, so TLS certifies internal consistency
*given* d_s and cannot adjudicate the ladder. Part B's own master table
already tags β = d_s·𝒢 as **Hypothesis**; the "validated at 0.0006%" reading
circulating in session summaries is hereby scoped.

**BUG-F0593-AGGREGATION (NEW, MED → RESOLVED same session, evidence
replaced).** `#21 Full` reports F_implied = β_sim/β_{H,m} = 0.593 "at
R-events" and draws a physical conclusion from F < 1 ("firing nodes are the
most synchronised nodes"); `NodeLifecycle v3` adopts that number as HN-03's
supporting evidence. ZC178's same-log test returns
median(F_led,ev / f₁₂,ev) = **1.0000 to machine precision** at every dim
(q25 = q75 = 1.0000) — because V20.5 computes idv_before with the *same
sweep's* φ_var/ψ_grad, so ΔIDV = F·bracket is exact by construction and
there is **no room at event level for an F of 0.593**. **Diagnosis:
aggregate-substitution artefact** — mean H_before (1.764) and mean mass
(1.619) placed inside a nonlinear bracket; a mean of a nonlinear function is
not the function of the mean. **Same species as the March covariance
correction** that closed the bracket identity to 0.67% by replacing marginal
means with per-quartile joint averages. **Disposition (scar-and-replace,
append-only):** HN-03's evidence line loses its carrier and gains a measured
one — firing nodes carry the population's φ_var *whole* (0.473 → 0.4765) and
**half** its ψ_grad (0.036 → 0.0176). The mechanism direction survives; the
alignment is in Ψ, not Φ. Original line preserved and annotated.

**FENCE-DS28-TSIRELSON (NEW, fence entry — recorded so it cannot revive).**
The proximity d_s^{X₈} = 2.80 vs Tsirelson's bound 2√2 = 2.8284 (1.0%) was
raised in session and **rejected** on three independent source-verified
grounds: (i) *initialisation dependence* — the same Part B table reports
X₈ = 4.72 under ISO init, tagged "No — mismatch"; a quantity moving 70% with
a setup choice cannot be an algebraic constant; (ii) *category mismatch* — a
diffusion exponent (declared regime range 2.4–2.8) versus a dimensionless
correlation ceiling; (iii) *existing status* — Part B tags the measurement
Confirmed but the reading "pre-geometric vacuum dimension" **Hypothesis**.
**What survives is already derived:** 2√2 = √8 = √n — Tsirelson is a face of
the mode count via the derived tensor structure ℂ³⊗ℂ⁵ (ZC113–114), not via
vacuum diffusion. Two shadows of 8 at different depths; one welded, one
spurious. Entry exists so a future session cannot re-propose it as new.

**LEAD-REGISTRY (NEW, informational — not bugs).** Recorded here only so
that they carry their fences wherever they are cited: **LEAD-ZC180-01**
(coherence-holder rhyme: w on the mass face, ZC156's third register on the
entanglement face — E4 independence NOT established, both from the same
engine era and hand); **LEAD-ZC181-01** (the measured event|hold division of
labor resembles the derived ℂ³⊗ℂ⁵ space|matter cut — not welded; a probe
that could earn it must show the two channels carry the respective face's
invariants); plus four census-annex leads (one-heavy-per-island;
frozen-hierarchy/fluid-geography; entropy-neutral resample; kNN dimensional
decay) and the post-hoc classes-are-shores correspondence (pre-commit
pending). **DEF-RN06 applies to every one.**

**PM-ZC177-01** (Type: question-form scar; shared, formaliser-led). ZC177's
Q3 asked a **tracking** question — does f₁₂(fire) follow d_s/2 across
embedding dims? — and on KILL the first reading treated the dim-8 agreement
as "a coincidence of that dimension", i.e. treated the scan cells as
exchangeable. The author supplied the frame the data deserved: dim 8 is the
one cell that is the attractor's own address (n = 2^{d_s} is the blade space
of the target geometry; the run's own table shows d_s reaching 3 there and
only there), so the well-posed question was never tracking but **fixed-point
coincidence** — is there exactly one dim where the geometry walks to the
locked value? The KILL verdict stands (it answered the question asked,
correctly); the scar is the question's shape. **Rule: when one cell of a
scan is the attractor's own address, the cells are not exchangeable, and a
tracking test silently assumes they are.**

**PM-ZC181-01** (Type: formalisation overreach; formaliser-led). The
author's intuition was spatial and functional — "different jobs, not
replacements", "not everything in nature can feed back". In turning it into
gates the formaliser **added a temporal claim** (the two channels alternate
in time) with a mechanism (firing collapses tension, starving the holding
channel). Q-B tested the addition and killed it: corr(Δw, fires) = +0.441 /
+0.312 / +0.517 — the channels co-move on one tension tide. The author never
claimed alternation. The pre-commit's separation of limbs is what kept the
kill on the assumption alone while the locus and one-way limbs confirmed.
**Rule: when formalising an intuition, separate what the author claimed from
what the formaliser assumed, and gate them as different limbs.**

**PM-ZC182-01** (Type: instrument design; formaliser-led). Camera A's
parameters (affinity kernel, walk lengths, start count) were locked in the
protocol **before** anyone checked whether the graph could register a
return-probability slope at all. It could not: the affinity graph is
near-complete, walks mix in under four steps, the estimator returned ≈0 at
every sweep. The protocol's discipline held — parameters were not tuned
after the fact, the camera is reported saturated and retired, the
replacement (mutual-kNN graph) is labelled POST-HOC throughout — but the
lock protected a measurement that could never have worked. **Rule: locking
an instrument's parameters is not a substitute for a sanity check that the
instrument can register anything; run the connectivity check before the
lock, not after the result.**


---

## Prior session record (v2.25, preserved verbatim)
### v2.25 update: **The ZC168–176 arc + Part S assembly + the σ_Ω pedigree close (July 2026).**
Nine standalone papers written and compiled (all 0/0/0/0/0/0), assembled as
**Part S = ZC168–176** (v17.28, Parts LXXVII–LXXIX, 109 pp, 0 err / 0 undef /
0 missing-char / **0 overfull >10pt**; 8 bridge-prose seams; 4 `\part`
blocks). **Macro patch → v17_28 CONSOLIDATED** (single self-contained file,
NO `\input` chain per standing standard): 420 `\providecommand` (401
inherited + 19 Part S net-new = 11 arc macros + 8 hoisted from standalone
preambles per Protocol §V2c), plus guarded box top-ups (`probebox`, `gapbox`,
`membox`, `derbox`); accounting header in the file. Defects/scars only; arc
content routes to the Index.

**SIX NEW BUGS this session; five resolved in-session, one closed by
genealogy.**

**BUG-SIGMA-OMEGA-PEDIGREE (NEW, LOW → CLOSED-BY-GENEALOGY).** The constant
σ_Ω ≈ 0.10 / K_c^Ω = 0.0637, load-bearing in five papers, traced to its birth
across a fifteen-document hunt driven by the author's refusal to accept a
number without ancestry ("มันไม่ควรมีตัวเลขลอยมาเฉยๆได้ใน CRF").
**Genealogy, all source-verified:** (1) **CWRC Bridge** (March 2026) §2.1
writes the translation dictionary `ω_i ↔ Ω_i = D_KL(C_i‖P)` — legitimate in
the Minds-network picture; (2) **CRF_21_Gaps_ab** §3.1–3.2 (March 2026) first
writes the numeric pair, defining σ_Ω in its own words as "the spread of
Ω_i = M_i − 1 across nodes" while simultaneously calling it "the natural
frequency spread"; (3) **CRF_21_Final_v2** §2 carries it forward as step 1 of
the β-chain, marked "Derived"; (4) **WaveDeriv v2** (April 2026) quotes it
with a **correct citation** and closes it with a structural sentence.
**Diagnosis: category transplant in a supporting clause.** Ω is the
crystallisation/mass field, proven *orthogonal to phase evolution* by the IDV
paper's own Test 3 (gravity R² = 0.908 unchanged with Φ/Ψ active); it was
fitted into the Kuramoto natural-frequency slot — a role not merely different
but structurally opposing (orthogonal-to-phase vs dispersing-phase).
**Why it survived 160+ papers:** it was never a headline claim. The same
document family that caught a dimensional error in the bracket identity and
marked it "Watching, not Closed" let σ_Ω pass untested *because it was a
supporting tool* — used to prove φ_var = 1/2, not a result under audit.
**Value verified, role refuted:** std(Ω) measured this session on canonical
dynamics = **0.076–0.082** (5 seeds, N = 500, sweep 400; CV ≈ 6%), growing
with time (0.040 → 0.079 over sweeps 50 → 400) — an *emergent history spread*
(random-walk spreading of firing counts), not a *quenched frequency
dispersion*, which is what the K_c formula requires. **Physics neutralised
twice over:** NOT-ZC168-01 (ω_i ≡ 0 in six engines, machine-verified) and
DER-ZC174-01 (the endgame follows the zero-dispersion OA flow at
R² = 0.9988; 114 runs at K three-fold *below* the alleged K_c all
synchronise). **Status: CLOSED-BY-GENEALOGY** — the number had a real
referent all along, in a different role; nothing floated.

**BUG-PART-ABSTRACT-MISSING (NEW, LOW → RESOLVED).** The **Part-level
abstract** — standard since Part F (position in the volume, per-Part summary,
key closures, PM preserved, `pdfunite` instruction) — is absent from Parts Q
and R. Author caught it on sight while reading Part F. Effect: a reader
opening Part Q or R alone cannot tell which piece of how many they hold, nor
how to assemble the volume. **Fix:** written for **Part S** (standard
restored), then back-fitted to **Q and R** as an *additive block only* — no
existing line touched; all content sourced from each Part's own conmapbox,
ratification table, and grep-verified PM list (Q: 21 scars, R: 15, S: 8).
Recompiled: Q 151 pp (11 overfull >10pt, all pre-existing verbatim-equation
cases per §I-EXCEPTION), R 158 pp (3 pre-existing), S 109 pp (0).
**Standing rule for the Manifest assembly checklist: every Part carries a
Part-level abstract — not optional, not an Index-only item.**

**BUG-FORM-TEMPLATE-DRIFT (NEW, LOW → RESOLVED).** ZC173/174/175/176 were
each drafted with FORM-2LAYER checked against the *immediately preceding*
paper rather than the family's most complete model (ZC168), and so inherited
a reduced template: **no Pre-Work Audit Record block** and **no Numerical
Recap block** in any of the four. Author caught it by comparing rendered
pages. Fix: both blocks written into all four (PWA-4/14/19/24 + PWA-30 /
DEF-RN06 sub-headings; Recap tables sourced from each paper's own verdicts);
Discovery Origin retitled to the ZC168 two-box form (Discovery Note +
Pre-Work Audit Record); Closing Sentences centred per author instruction.
All four recompiled 0/0/0/0/0/0, overfull >5pt reduced to 0. **Rule:
FORM-2LAYER compares against the highest-standard model in the family, not
the latest sibling.**

**BUG-ASSEMBLY-LABEL-DOUBLE-TAG (NEW, LOW → RESOLVED).** The Part S assembly
script namespaced `\label`/`\ref` but ran its regex over already-tagged
strings, producing 37 double-tagged labels (`sec:probe-zc168-zc168`) and 164
undefined references; separately it namespaced `\ref` but not `\eqref`,
orphaning four equation references across ZC171/ZC174. Both fixed at the
script and verified by full recompile (0 undefined). **Lesson: an assembly
transform must be idempotent, and reference-command coverage must be
enumerated, not assumed.**

**BUG-BACKROOM-DOC-ORDER (NEW, LOW → RESOLVED by Manifest edit).** The
governance back-room artefacts (`GAP_Ratification_Worksheet_v2.md`,
`GAP_Ratification_Table_v2_FINAL.md`, `gap_evidence.json`,
`index_registry_blocks.tex`, `crf_index_gen_v2.py`,
`CRF_Corpus_Scale_Pattern_Report_v1.md`) had no declared reading order,
authority rank, or regeneration rule in the Manifest — they simply
accumulated. Author flagged it. **Fix: new Manifest section "เอกสารหลังบ้าน —
ลำดับและอำนาจ" defining tier, read-order, who-regenerates-what, and the rule
that no generated artefact outranks source.** See this session's Manifest
delta.

**BUG-MACRO-HOIST-UNDECLARED (NEW, LOW → RESOLVED).** Eight macros
(`\Kcsync`, `\Kcs`, `\Kcfs`, `\floor`, `\rmode`, `\rnode`, `\FO`, plus
`\KcOm`) were defined in the standalone preambles of ZC168–172 and ZC176 but
not in the consolidated patch; stripping the preambles at assembly produced
138 undefined-control-sequence errors on first compile. Fixed by hoisting
them verbatim into v17_28 under a labelled block (Protocol §V2c) and
recording them in the patch's accounting header. **Rule: the assembly step
must diff the union of standalone-preamble macros against the patch before
compiling, not after.**

**BUG-GENEALOGY-BLOCK-MISSING (NEW, LOW → RESOLVED).** The **Genealogy Map**
block (`genealogybox` under a `\section*{Provenance and governance}`, placed
immediately before the Closing Sentence — the block that lets a paper answer
"where did this come from?" without external lookup) is present in every paper
of Parts Q and R (13/13 and 12/12) and in ZC168/169/170, then **vanishes at the
ZC170→ZC171 seam**: absent from ZC171, ZC172, and — inherited by
FORM-2LAYER drift from ZC172 — from ZC173, ZC174, ZC175, ZC176. Author caught
it by reading a Part-P-era paper (ZC132) and noticing the block was missing
downstream. Same species as BUG-FORM-TEMPLATE-DRIFT: the earlier fix restored
the Pre-Work Audit Record and Numerical Recap but did not reach the end of the
paper, because the model image used for that repair did not show the closing
pages. **Fix:** the block was written for all six papers from each paper's own
`%%` header and body (no lineage claim added that the paper does not itself
state), the `genealogybox` environment guarded into the four that lacked it,
all six recompiled 0/0/0/0, and **Part S rebuilt** (109 → 112 pp, still
0/0/0/0/0/0). **Lesson: a template audit must walk the paper end to end; a
model image that stops at page 10 audits only page 10.**

**PM-ASSEMBLY-02** (Type: fix applied to output instead of source; assembly
session). During the Part S rebuild the `\eqref` namespacing gap
(BUG-ASSEMBLY-LABEL-DOUBLE-TAG) reappeared — because the first repair had been
applied to the *generated file* rather than to `assemble.py`. The second repair
was made at the script, per PM-ORPHAN-01's rule (fix the generator, never the
generated artefact). **Rule: any defect found in a generated file is a defect
in its generator until proven otherwise.**

**PENDING-EPOCH-SCOPE-ANNOTATIONS (carried, unchanged).** Still staged for the
next Foundational Strata update; Part S does not touch Parts A/B.

**Deferral-target compliance (BUG-QR-SEAM-DEFERRALS):** all Part S deferrals
name **event types** ("next governance batch", "next Index rebuild"), never a
volume name. Verified in the Part S ratification-table footer.

**Gap ratification contribution (BUG-GAP-VERDICT-UNDERIVABLE):** Part S adds
**9 ratified verdict rows with line anchors** (GAP-ZC167-01 CLOSED;
GAP-ZC168-01 REFRAMED; GAP-ZC169-01 DISSOLVED; GAP-ZC170-01 DISSOLVED;
GAP-ZC172-01 OPENED, then OPEN-sharpened to a(N,g); GAP-ZC173-01 OPENED, then
CLOSED-BY-DERIVATION; GAP-ZC174-01 OPENED), all transcribed from explicit
source statements in the assembled Part.

**OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE
(LOW, proposed, carried) + BUG-GAP-VERDICT-UNDERIVABLE (MED, PARTIALLY
RESOLVED) + BUG-QR-SEAM-DEFERRALS (MED, carried).** Scars preserved;
append-only; nothing overwritten.

### v2.24 update: **Gap Ratification Pass + Q/R seam audit (July 2026).** First whole-corpus evidence pass (Parts A--R all on disk; 1706 gap-mentions, 651 verdict-adjacent, 87 structured rows; artifacts: GAP_Ratification_Worksheet_v2.md, GAP_Ratification_Table_v2_FINAL.md, gap_evidence.json). **BUG-GAP-VERDICT-UNDERIVABLE -> PARTIALLY RESOLVED.** 25 verdict rows ratified from explicit source statements and entered into per-Part Forward Corrections blocks (state-row convention adopted: `GAP-x & before -> after & by ZCnn [& successor GAP-y]`); 7 rows ratified as annotated-OPEN (17-01 conditional, 17-03 near-closed, 21-00 partial, 29-03 partial, 91-01 open, 111-01 item-(ii) open); 1 held (92-01: no statement anywhere); ~35 remain honestly UNRATIFIED (dominated by the Part M/N silent block). **Root cause named:** the corpus writes *transitions* (`GAP-x & Open & Closed (COR-...)`) and prose writes *history*; nothing writes present state -- all three failed auto-verdict schemes reduce to this one cause. **Two intra-corpus verdict conflicts recorded as evidence for the convention:** GAP-ZC29-03 (COR-ZC33-01/Part E declares closed vs Part F registry "Near-Formal (partial), items 1+3 closed, item 2 open" -- F stands, present-to-past) and GAP-ZC17-03 (within Part D alone: "Closed" [L1834,L3406] vs "Near-closed" [L1086,L1223] vs Master Z-Programme "Effectively closed" [L11182] -- ratified NEAR-CLOSED by ZC19 (+0.10%) per author instruction). **New scar PM-RATIF-01** (external-tool verdict tables, NotebookLM): majority of rows correct, but five failure modes confirmed on source-check: (i) over-collapse of partial/conditional closures to plain CLOSED (ZC29-02, ZC72-01, ZC76-01, ZC114-01(ii), ZC17-01, ZC17-03); (ii) coverage ~half the UNRATIFIED set plus ~20 out-of-set IDs; (iii) contradiction of a recorded correction (GAP-ZC91-01 "REFRAMED by ZC92" -- the ZC128.10 mis-citation recurring a THIRD time); (iv) fabricated attribution (GAP-ZC21-00 "RETIRED by ZC21-v2" -- no retire language exists); (v) **governance-vocabulary inversion, NEW weld species**: the real corpus term "Type-3 'Good Enough' Stop" (DEF-MB07, CLM-SA04) was cited as a closure-permission convention, when the corpus defines it as the premature-halt failure trap "that CRF history has paid the price for repeatedly" [C L1887] -- borrow the term, flip the sign. **BUG-QR-SEAM-DEFERRALS (NEW, MED, OPEN):** Part R papers defer governance work to "Part Q assembly," but the v17.27 split ended Q at ZC155 and Q closed before these papers were written; confirmed orphaned pointers: ZC161 Index registration [R L4890], GAP-ZC165-01 Index annotation [R L8402], ZC167 epoch-scope lattice annotations + {69} counter [R L9280, L9390]. Fix path: re-point deferrals to *event types* (next Index rebuild / next Foundational Strata update), never volume names -- volume boundaries move; corrective note added additively to Part R Forward Corrections (original text preserved, scar discipline). **PENDING-EPOCH-SCOPE-ANNOTATIONS (carried work item):** REC-ZC167-01 verified on disk [R L8948, L9273]; annotation block (f_12 = d_s/2; phi_var = 1/2 - 1/n^2, era value 0.4844 -> 0.0009 -> 1e-13; F -> 1; beta -> beta_plain at full sync; all published identity windows inside the era) staged for the next Foundational Strata (Parts A/B) update -- see CRF_BugRegister_v2_24_DELTA.md for the paste-ready block. **Ledger repairs (both fixed at the generator, not by hand-editing the ledger):** GAP-ZC72-01 opened-by = ZC72 (COR-ZC72-01 [I L7512]), home I. GAP-ZC110-02 opened-by = **ZC125** via **DEF-ZC125-01** [O L1637: "registers that amplitude as a distinct open gap, GAP-ZC110-02, separate from the generator gap GAP-ZC110-01"] -- **not** ZC110, and **not** "Part O": a Part is an address, not an actor, and no other ledger row names a volume as opener. **Root cause named: cross-numbered gaps.** A gap ID names the paper the question *belongs to*, not the paper that *raised* it; the generator's opener rule (`if int(gid[0]) == n`) can therefore never see an opener like ZC125 declaring GAP-ZC110-**02**, and the row surfaces as an orphan with `--`. Fixed in crf_index_gen v2 by reading the declaration sentence (DECLARE pass: `<UNIT>-ZCnn-mm ... registers ... GAP-ZCxx-yy`) rather than the number match. The last remaining `--` row, GAP-GR-TYPE-01, is **correct**: it carries no ZC number because it is a programme-level gap, not a paper-level one -- an honest `--`, not a defect. **Scar PM-ORPHAN-01:** the proposed repair "set opened-by = Part O" would have written a volume name into an actor field to silence a symptom; the orphan was evidence of a real structural feature (cross-numbered gaps), and papering over it would have destroyed the evidence and broken the ledger schema. Read the orphan; do not fill it. **Corpus-geometry findings (OBS only, from the whole-corpus read):** question economy splits along the matter/mind divide (Parts H/I speak 59 verdict rows, home 0 unratified gaps -- closed loops; Parts M/N home 27/68 = 40%, 19 never mentioned outside home -- open spirals: the E4 weakness now visible as gap-geometry); questions live as chains (ZC29-02 -> ZC72-01 -> Part J inherited items) while the ledger sees atoms -- CLOSED-on-parent rows must carry successor pointers; only three artery gaps reach 4 Parts (gravity ZC29-02, confinement ZC29-03, mind-ratio ZC90-01) -- one artery per face, the mind face has one. Full report: CRF_Corpus_Scale_Pattern_Report_v1.md. **OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, proposed, carried) + BUG-GAP-VERDICT-UNDERIVABLE (MED, PARTIALLY RESOLVED -- ~35 UNRATIFIED remain) + BUG-QR-SEAM-DEFERRALS (MED, new).** Scars preserved; append-only; nothing overwritten.

### v2.23 update: **Part Q + Part R integration session (July 2026).** Two Complete-Edition Parts assembled (Part Q = ZC143–155, v17.26, 149 pp; Part R = ZC156–167, v17.27, 156 pp), and the Index rebuilt (v17.27, 96 pp). Defects/scars only; arc content lives in the Index. **THREE NEW BUGS, all found by integration and all fixed in the same session.**

**BUG-COUNCIL-QR-LEAK (NEW, MED → RESOLVED).** Persona/process-scaffolding text was found in the *published standalone bodies* of four papers, and would have entered the Complete Edition for the first time had integration not caught it: **"Dirac-track"** ×3 in ZC154 (one prose paragraph, one arrow-array row label, one Reading sentence) and **"Council-exclusion checklist applied"** ×1 in ZC155 and ×7 across ZC156/161/162/163/165/166/167. Same species as BUG-COUNCIL-PARTF and BUG-COUNCIL-ZC129-RESIDUAL: the *paper-writing* stage leaked the *workflow* vocabulary into the artefact. Ironically the leaked phrase in six of the cases **is the checklist meant to prevent exactly this**. Fix = integration-layer relabel, every site marked `% [PERSONA-SCRUB: Part Q|R]`: "Dirac-track" → "algebraic companion" / "companion (rediscovery) arc"; "Council-exclusion checklist applied" → "Lexicon check applied". **No claim, atomic ID, equation, number, or tier was touched**; standalone v1 sources left untouched on disk (v1-preservation). Legitimate homonyms deliberately **kept**: "Penrose guard" (house term for machine-verification), "Shadow line" (ZC157 — a secant line, ordinary mathematics), "Council Session Story" (a real dated genesis document), "Einstein's relativity". **Lesson: a persona-scrub checklist that lives *inside the paper body* is not a check — it is another leak.** Status: **RESOLVED** (both Parts compile clean; 0 visible residuals).

**BUG-INDEX-COVERAGE (NEW, HIGH → RESOLVED).** The Index had quietly stopped being a map. Audit at v17.25 found: a per-paper `zcbox` for only **75 of 167 papers** (92 papers had *no* entry — including ZC1–13, the foundations); **no `\section` at all for Parts K, M, N and P**, though their rows sat in the volume table (so the four Parts were shipped, indexed in one table, and invisible in the navigation); the abstract still declaring "twelve compiled parts (A–L)"; the Master Open Gaps Registry headed "v17.6 → v17.18"; and a footer promising "Part Q (forthcoming) — ZC129–ZC145" (wrong range: Q is ZC143–155). **Root cause is not carelessness — it is hand-maintenance of a 167-paper corpus.** Fix = split the Index into two layers: a **generated Instrument Layer** (Master Paper Ledger, 135 papers, one row each; Atomic Status Ledger, 683 units; Gap Lifecycle Ledger, 72 gaps) produced by `crf_index_gen.py` from the `.tex` sources, plus the **preserved narrative layer** (all 83 hand-written `zcbox` entries kept verbatim — No-Loss — and the six missing Part sections written). Status: **RESOLVED** (Index v17.27, 96 pp, 0/0/0/0).

**BUG-GAP-VERDICT-UNDERIVABLE (NEW, MED → OPEN, by design).** Discovered while building the Gap Lifecycle Ledger: **gap verdicts cannot be reliably derived from the corpus as it is written.** Three auto-verdict schemes were tried and each produced *false closures*: (i) last-mention-wins credited a paper that merely *cited* an already-closed gap (GAP-ZC131-01 → "closed by ZC155"; truth: ZC132); (ii) first-mention-wins credited a paper *older than the gap itself* (GAP-ZC131-01 → "closed by ZC129"); (iii) structured-row parsing found only **5 of 72** gaps tabulated as `GAP-x & Verdict & reason`, and two Parts state *different* verdicts for the same gap at two points. The corpus simply does not encode gap fate in a machine-checkable way: most verdicts live in prose, and prose routinely cites an old verdict in the act of announcing a new one. **Decision: the generator does not guess.** It marks 67 of 72 gaps **UNRATIFIED** — which means *"the sources do not say in a checkable form"*, **not** *"open"* — and the author ratifies. A false `CLOSED` in an index is worse than an honest `UNRATIFIED`: it silently retires a live question. **Fix path (author):** adopt a one-line verdict row per gap in each Part's Forward Corrections table (`GAP-x & CLOSED|REFRAMED|DISSOLVED|RETIRED & by ZCnn`), after which the ledger becomes fully derivable. **Status: OPEN — awaiting the author's ratification pass over the 67, and a convention decision.**

**OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, proposed, carried) + BUG-GAP-VERDICT-UNDERIVABLE (MED, new).** Scars preserved; append-only; nothing overwritten.

### v2.22 update: **Correction (July 2026).** ปัญหาที่เกิดคือ AI เผลอใส่น้ำเสียงและชื่อ agent (persona) เข้าไปในเนื้อ paper เอง (BUG-COUNCIL-PARTF, BUG-COUNCIL-ZC129-RESIDUAL). แก้ wording ของทั้งสอง entry ให้ตรงตามข้อเท็จจริงนี้; record การพบปัญหา/การแก้ไขเดิมเก็บไว้ครบทุกจุดตามเดิม (append-only, ไม่ลบอะไร).
### Issues surfaced by Shadow Council (June 2026, ZC99 v2 → ZC145 sessions)
### Now also contains the NOT-Result Register (mapped boundaries) — see foot of file.
### v2 update: BUG-KAPPA-COLLISION resolved by the ZC117–122 floor-block arc
### v2.1 update: BUG-K-COLLISION registered (HIGH, OPEN) from ZC123
### v2.2 update: PM-ZC124-02 (causation-from-a-corrupt-cell) + σ_post provenance CLOSED (ZC123 v2 / ZC124 v2 / V20.6 erratum)
### v2.3 update: GAP-ZC128-01 registered (HIGH, OPEN — blocks THM-ZC126-01→DER) + cross-era two-layer K finding, from the ZC128 v2 treasure-dig session
### v2.4 update: ZC129 two-wall session (GAP-ZC113-01(iii) PARTIALLY CLOSED + GAP-PROBE-C-01 SHARPENED + COR-ZC129-01 registered) MERGED, AND ZC128.2 coupling-projection session (GAP-ZC128-01 RESHAPED via candidate-3 derived map; Kc-split added as 4th member of BUG-K-COLLISION; GAP-ZC128.2-01 opened), AND ZC128.3 convergence session (GAP-ZC128.2-01 RESHAPED again to running Δ(r); Δ promoted Candidate→DERIVED by face-convergence; GAP-ZC128.3-01 opened for r-dynamics + geometric F3; PM-ZC128.3-01 explains the OU convention trap). BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN.
### v2.5 update: ZC128.4 firing-gated-dynamics session. GAP-ZC128.3-01 ADVANCED (r(t) derived as firing-gated relaxation; residual reduces to the boundary-pinned firing decay ν_fire(t)) → GAP-ZC128.4-01 opened. Two new scars: PM-ZC128.4-01 (OU convention trap given a second diagnosis — a running rate read as a transport coefficient; PM-ZC128-02 lineage) and PM-ZC128.4-02 (the "F3 = activity floor" gift FALSIFIED by forward derivation, +587%; F3 stays open in its own R_0 geometric family). No new BUG. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN.
### v2.6 update: ZC128.5 three-clocks session. GAP-ZC128.4-01 CLOSED-for-ν_fire (firing rate derived as the closed δ-form ν_fire = √φ/(n·T_avg), a Poisson crossing of the mind threshold K*√φ) and RESHAPED → GAP-ZC128.5-01 (the running Γ–ν_fire coupling law). New scar PM-ZC128.5-01 (three-timescale conflation: τ_OU, τ_fire, and the inter-firing time fused into one Γ relation; they coincide only at full activity; ZC128.4 not edited — annotated downstream). No new BUG. BUG-K-COLLISION + BUG-PARTC-HG03 remain OPEN.
### v2.7 update: **Part O integration session** (ZC123 + V20.6 Erratum + ZC124–127 + ZC128 + spiral ZC128.1–128.10 → Complete Edition v17.19). Gap-status changes harvested across the arc and now reflected at the edition level: **σ_post (orphan) CLOSED** (corrupt V20.5/20.6 cell, V20.6 Erratum; refuted −9σ, ZC124/RES-ZC124-01; finite-N estimator noise, FIND-ZC124-01); **GAP-ZC110-02 (amplitude μ) CLOSED by reframe** (ZC128.8: μ(r)=K*r²/2 Derived — a running quantity, not a constant); **GAP-ZC128.2-01 (derive Δ) CLOSED** (ZC128.3: Δ(r)=K*(1−r²)/2 Derived by three-face convergence); **GAP-ZC128.5-01 ADVANCED** (shape leg closed, ZC128.7; full law open); **GAP-ZC128.6-01 RESHAPED** (ZC128.7: (1+r) reframed as running disorder-per-event); **GAP-ZC91-01 correctly RE-CITED + ADVANCED** (ZC128.10: the open mind-ratio question is the Barami-history functional GAP-ZC91-01, not the closed GAP-ZC90-01 — long-carried mis-citation corrected); **GAP-ZC128.9-01 OPENED** (exact period within bracket [223.7,333.3] sw). New scars merged: **PM-ZC124-01** (finite-N hunted as N→∞), **PM-ZC126-01** (μ<0 naive rate-balance), **PM-ZC128.5-01** (three clocks as one). New hazard sub-item on **BUG-K-COLLISION**: the K_c-split (K_c^Δ vs K_c^Ω) confirmed in the spiral. **BUG-NSTAR-COLLISION (NEW, LOW)**: symbol N* denotes both the mind-ratio d_b/d_v (ZC91) and an activity/event count (ZC123 era) — flagged in ZC128.10; fix = subscript or rename. BUG-K-COLLISION + BUG-PARTC-HG03 remain OPEN. Scars preserved; nothing overwritten.
### v2.8 update: **ZC130 v2.2 sharpening + d_s=1 provenance session** (June 2026). Two governance items consolidated into this single file so they are not lost: (1) **BUG-LEM46-PROOF (NEW, MED)** — the proof of LEM-ZC46-01 Step 2 contains an arithmetic slip (writes S(1)=6; the true value is S(1)=1) and, because of it, abandons the working algebraic elimination of d_s=1 in favour of a weaker SO(3)/n≥8 argument. FormStructure *does* eliminate d_s=1 algebraically (S(1)=1 ≠ 6 = n(n+1)); the lemma's conclusion stands, only its proof needs repair. (2) **NOT-Result Register section appended** — NOT-ZC107-01 (CKM mixing not reached by ℤ₁₅) relocated here from its standalone note so the bug/not-result records live in one book. NOT-results are kept in their own section, NOT mixed with bugs (different species: a bug is a defect to fix; a NOT-result is a mapped boundary). BUG-K-COLLISION + BUG-PARTC-HG03 + BUG-NSTAR-COLLISION remain OPEN. ZC130 v2.2 itself stands on the Key-Identity master chain and is unaffected.
### v2.21 update: **ZC152/153/155 second-domain flow (July 2026).** Defects/scars only (arc content -> Index, Part Q). **PM-ZC152-02** (scar - *stale-gap-status*: ZC152 v1 wrote GAP-ZC131-01 as open; source (Index v17.25 L1111) shows **Closed(P) by ZC132**; caught at registration by PWA-4; ZC152 rebuilt v1->v2 with the CCNR result reframed from "advances an open gap" to "corroborates ZC132's closure from a second PT-independent instrument"; **no numbers changed**, statuses unchanged, v1 preserved). **PM-GAP100-STALE-01** (scar - same species, same session: working memory carried GAP-ZC100-01 as open; source ZC101/THM-ZC101-01 shows CLOSED, CONJ-ZC100-01 HYP->DER; corrected, memory-edit logged). **PM-ZC155-01** (scar - *over-strong obstruction*: the operator track first tried to prove "marginal-preserving generative complexification cannot add negativity," stronger than the machine could witness - the constructed Neg-adding operator shifted marginals 0.37, not marginal-preserving; retreated to the minimal rank dichotomy FIND-ZC155-01; the stronger claim is exactly NOT-ZC141-01's open question, left un-claimed). **PM-ZC155-02** (scar - *guard-bias*: the k=d_s vertex coincidence was pre-committed as a likely value-match weld under scar-#9 caution; machine showed genuine identity, fidelity 1; a pre-commit leaning toward "expect a weld" biases as much as one leaning toward "expect a pattern" - pre-commit the test, not the answer). **BUG-ZC123-MECH-CLAUSE (NEW, LOW - proposed erratum):** OBS-ZC123-02 (Part O) attributes phase-face disordering to "firing-driven Phi re-randomisation"; canonical V21.3/21.4 code has no such mechanism (firing Born-resolves P; Phi only init + alignment). Phenomenology (corr = -0.905) INTACT via indirect weight-churn; downstream ZC148/150/151/152/155 reproduced as-worded, unbroken. Fix = one-clause erratum to the mechanism description, no numbers change. **Status: OPEN (proposed), awaiting author decision on wording.** **OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, proposed).** Scars preserved; append-only.
### v2.19 update: **Scope correction + the ZC141–145 arc — defects/fixes only (June 2026).** Two things this session. **(1) Scope correction (structural).** The v2.17 and v2.18 entries as originally written had imported full arc content — atomic units (THM/COR/FIND/NOT/DEF), per-paper abstracts, and gap-topology — for ZC134–140. That content does **not** belong in a Bug & Hazard Register: this book records *problems and their fixes* (bugs, hazards, error-scars), which is why none of the 130+ ordinary papers before ZC134 were ever entered here. Their home is the **Index** (zcbox abstract blocks + Master Open Gaps Registry). The arc content for ZC134–145 is now carried in **Index v17.24**; the v2.17/v2.18 entries above are rewritten to record only the defects/scars each session opened. Append-only: every error-scar and bug retains its full dedicated entry in the body below (BUG-OVERREAD, BUG-COUNCIL-PARTF, PM-CLIFFORD-OUTSIDER-01, PM-NBLM-02, PM-ZC137-01, PM-ZC138-01, PM-ZC139-01, PM-ZC140-SCOPE-01, PM-ZC140-CRIT-01) — nothing overwritten; the methodology lead OBS-GOV-01 lives in the Scattered-Knowledge Note, not here. **(2) The ZC141–145 arc (ℓ₃-wall ZC141–142; Lorentz-time ZC143–145).** Atomic units, abstracts, and gap-topology → **Index v17.24** (not here). Error-scars opened/cleared this session, recorded here: **PM-ZC141-01** (scar, killed — *probe malformed*: full local dephasing destroys all coherence and certifies nothing, negativity 0 for every state); **PM-ZC141-02** (scar, killed — *approximation misclassified*, PM-O4-01 species: a marginal-changing ℓ₃ phase inflates N and reads the marginal shift as entanglement); **PM-ZC142-01** (scar, killed — *probe malformed*: an empty constraint-satisfaction set read as a null result; first-order tangent generators do not preserve marginals); **PM-ZC143-01** (scar, NEW — ℓ₃-tension: the boost was provisionally read as generative-side, yet its real flow needs no ℓ₃; an open tension, not a defect to fix); **PM-ZC144-01** (scar, NEW — *substitution tautology*: hand-setting kinematic √(1−v²) equal to gravitational 1/√(C/α) yields C/α=cosh²t and derives nothing; rejected, scarred; the three-faces unification does NOT rest on it); **PM-ZC145-01** (scar, CLEARED in v2 — the owed no-hidden-rate-split check was run on the V21.4 per-node simulator, PoD-clean, Mature phase, N=500, 3 seeds: per-node rate cv≈0.048, ≈5× below the Poisson baseline ≈0.25, so THM-ZC145-02 promoted strong-HYP→Derived; retained as a resolved record). PM-STYLE-ZC141 and PM-STYLE-ZC142 (v1 style-compliance scars) are methodology, logged in the Scattered-Knowledge Note (PWA family), not here. **BUG-COUNCIL-PARTF → RESOLVED.** Persona/session-narration text that had been mistakenly written into `CRF_Complete_v17_16_Part_F.tex` (8 sites + 9 citation-handle sites) has been scrubbed by the author in place (same filename, no rename). Full entry below annotated RESOLVED. No new BUG. **OPEN bugs now: none.** (Open leads, not bugs: HYP-ZC133-01, GAP-ZC134-01, GAP-ZC135-01, GAP-ZC140-01, GAP-ZC142-01, OBS-GOV-01.) Scars preserved; append-only; nothing overwritten.
### v2.18 update: **The ZC137–140 arc — defects/fixes only (June 2026).** Four standalone papers (ZC137/138/139/140). Their atomic units, abstracts, and gap-topology are NOT recorded here — that is arc content and lives in the **Index** (zcbox blocks + Master Open Gaps Registry), per the v2.19 scope correction below. This register records only what the session opened or fixed: **BUG-COUNCIL-PARTF** (HIGH — persona/session-narration text mistakenly written into the Part F body; 8 sites + 9 citation-handle sites; "attractor" at L602/L5734 is unrelated CRF physics vocabulary, do NOT scrub; full entry below — **now RESOLVED, see v2.19**); **PM-ZC137-01** (scar, weld-species #9 — GAP-ZC136-01's "n_m=5 rep-echo" conjecture retracted; the 1+4 is pure CRT axis geometry, resemblance is not identity); **PM-ZC138-01** (scar, over-read — the "asymptote=space-face / pole=matter-face" functional-two-faces reading retracted; the curve is one object); **PM-ZC139-01** (scar, near-weld — the within=n−1 reading "21=(n−1)+n+6" is T-canonical only, killed at ℤ_21/ℤ_35); **PM-ZC140-SCOPE-01** (scar, killed — the V1 embedding is NPT not PPT, the claimed PPT target was mis-scoped); **PM-ZC140-CRIT-01** (scar, killed — R_CRF=R∘(P⊗Pᵀ) fires on pure product states, max 2.954, a false-positive criterion, struck). Methodology lead **OBS-GOV-01** (the destroy/generate split re-appearing at governance level) is logged in the Scattered-Knowledge Note, not here. All full entries are in the body below; nothing overwritten; append-only.
### v2.17 update: **The ZC134–136 arc — defects/fixes only (June 2026).** This session produced three standalone papers (ZC134/135/136). Their atomic units, abstracts, and gap-topology are NOT recorded here — that is arc content and lives in the **Index (zcbox blocks + Master Open Gaps Registry), per the v2.19 scope correction below.** This register records only what the session opened or fixed as a defect/hazard/error-scar: **BUG-OVERREAD** (MED — the "21=3×7 re-imports Clifford 7" reading defect; read as C(6,2)+6 no 7 enters; full entry below), **PM-CLIFFORD-OUTSIDER-01** (scar — "import/borrow the Clifford 7" verb smuggles an outsider ontology the δ-genealogy denies; full entry below), **PM-NBLM-02** (scar, weld-species #9 — two NotebookLM synthesis claims rejected on source-check: ℤ₁₅-as-"cage" and dimension∥complexity grading weld; full entry below). NOT-GIFT03-01's central reason was SUPERSEDED by ZC135 (text preserved verbatim as scar in the NOT-Result Register; the supersession note lives with that entry). No physics regression; append-only.

### v2.16 update: **NSTAR relabel self-audit (June 2026) — GIFT-NSTAR-01 RETRACTED + a relabel error of our own caught and fixed.** An outsider-style review of the GIFT-NSTAR-01 claim, re-read against source (PWA-4), exposed that the v2.15 relabel itself was **wrong at one of its seven sites**. The bare `N^*` had **three** distinct meanings in the corpus, not two: (i) mind-ratio `\Nstar=d_b/d_v` (Part L); (ii) the ZC128.1 vote/renewal node-count `N* ≡ N_crit/f_II ≈ 503`; and (iii) a **ZC123 bistability transition** `N*` (the point where `⟨d_s⟩` crosses 1→2→3 in the finite-N √3-ratio sweep, NOT-ZC123-02, L503). The v2.15 pass merged (ii) and (iii) under one symbol `N^*_{\mathrm{node}}`, assuming a single node-count meaning — **creating a new collision while resolving the old one.** Fix: L503 relabelled **`N^*_{\mathrm{bist}}`** (bistability threshold), distinct from `N^*_{\mathrm{node}}` (renewal count, ZC128.1+ZC126, 7 sites) and `\Nstar` (mind-ratio). Part O recompiles 0/0/0/0 (162 pp). **GIFT-NSTAR-01 is RETRACTED**: its premise — "node-count `N*` co-occurs in vote/renewal AND bistability" — was an **artifact of our own mislabel**, not a corpus structure; the two `N*`s were never the same object. This is itself a **value-match weld of our own making** (scar #9 species, but self-induced via a relabel), logged as scar **PM-NSTAR-02**. Net: BUG-NSTAR-COLLISION remains RESOLVED (now correctly, three-way); the false gift is struck; DUAL-SPIRAL stays armed for a genuine future instance. **OPEN bugs: none.** (Open leads: HYP-ZC133-01 only — GIFT-NSTAR-01 withdrawn.)
 **BUG-NSTAR-COLLISION → RESOLVED (relabel).** The two `N*` meanings now carry distinct notation: mind-ratio keeps `\Nstar` (the conventional owner — 43 uses Part L, 19 Part O, structural via THM-ZC91-01); the vote/renewal node-count is relabelled **`N^*_{\mathrm{node}}`** at its 7 live Part-O occurrences (scar row L4604 left verbatim per scar discipline; §ZC128.10 provenance note corrected). Source-first reading surfaced a **register-internal mislabel**: the entry (and the Part-O note it copied) called the second object "an activity/event count," but the source defines it as a node-count `N* ≡ N_crit/f_II ≈ 503` — corrected, with scar **PM-NSTAR-01** (name each colliding use from the source, not the entry's prose; same family as PM-ZC128.10-01). A "strange gift" logged OBS in the Scattered Knowledge Note (**GIFT-NSTAR-01**): node-count `N*` appears in both the vote/renewal-criticality route AND the bistability d_s-crossing scaling — a candidate shared structure with the FormStructure d_s=4 overshoot (GIFT-BUGFIX-02 lineage), held under over-weld ban, NOT pursued (possible future paper). Also logged **PM-PARTO-RELABEL-01** (a regex relabel ate a `\frac` closing brace at L4351; caught by per-line brace-balance check and fixed — reinforces: verify brace context after any LaTeX regex edit). Edited fragments compile-verified in isolation. **OPEN bugs now: none.** (Open *leads*: HYP-ZC133-01, GIFT-NSTAR-01 — tracked as hypotheses/observations, not bugs.)
 **BUG-K-COLLISION → RESOLVED (P) by ZC133** ("The K-Block as a Structural Family"). Both layers closed as the entry's own prophecy anticipated: cosmetic layer by **DEF-ZC133-01** (bare `K` retired into one named lexicon block `{K*, K_c^Ω, K_c^Δ, K_eff}`), structural layer by **THM-ZC133-01** (Near-Formal — K_c^Ω and K_c^Δ are one Kuramoto synchronisation-onset concept on the two Pontryagin faces; precondition discharged by COR-ZC115-01 Formal), tied by **LEM-ZC133-01** (Exact — K_c^Δ(r)=K*(1−r²), disorder limit r→0 returns mind-onset to matter threshold K*). The K_c^Δ≈K_eff near-degeneracy trap is preserved as mapped boundary **NOT-ZC133-01** (K_eff measured not critical; PWA-16 — not a relation). One lead opened and fenced: **HYP-ZC133-01 (NEW, HYP)** — K-block as coupling-strength sibling of the κ-block's amortization-rate family; held under over-weld ban (DEF-RN06), kill-conditions DUAL-K-CLOSE / DUAL-K-SPIRAL pre-committed for a future second instance (a lead tracked as open hypothesis, not an open bug). ZC133 is Index-registered (v17.21), deferred to Part~P, zero-error compile verified (0/0/0/0, 3-pass, 12 pp). No physics regression; append-only; scars preserved. **OPEN bugs now: BUG-NSTAR-COLLISION only** (LOW, cosmetic relabel).
 No physics touched. One register-internal defect found and closed: **PM-REGISTER-01** — the v2.12 footer OPEN tally named a third bug, **BUG-PoD-relabel**, that has no entry and no corpus origin (grep: that footer line only), inside a session marked "No new BUG"; diagnosed as a *ghost reference* (a name in the count with no body), distinct from a lost entry. OPEN list corrected to its true membership **BUG-K-COLLISION + BUG-NSTAR-COLLISION** (matching v2.11); ghost wording preserved as scar. Lesson: an OPEN tally is a claim with provenance — every name in it must grep to an entry. Cosmetic note flagged not fixed: v2.12/v2.11 update lines are in inverted file order (both June 2026, no content conflict). Nothing overwritten; append-only. BUG-K-COLLISION + BUG-NSTAR-COLLISION remain OPEN.
### v2.12 update: **GIFT-03 DER-attempt session (June 2026).** The three-wall convergence (HG03/LEM46/Z301 at the S(3)=72 partition) was pushed for promotion OBS→HYP→DER under pre-committed kill-conditions (DER-CLOSE/DER-SPIRAL). Result: **GIFT-03 stays HYP** — DER refused consistently from three independent directions (subscript-6 reading, ℤ₁₅-totient route, external triangles), each a re-description of the single Clifford grade-complexity object S(d_s), never an independent second domain. Closing the partition always re-imports the Clifford factor (n−1)=7. Two governance items registered here: (1) **NOT-GIFT03-01** (mapped boundary) — *"21 is irreducible within the current ℤ₁₅–Totient program and presently remains Clifford-native"*; the bi-domain split 72={15,36}_ℤ₁₅⊕{21}_Clifford is a named edge, not a defect. (2) **PM-GIFT03-01** (scar) — an E4 over-reach: "21 belongs exclusively to Clifford" claimed from a single-domain fail, caught by GPT outsider-audit and corrected to the named-boundary wording. Gifts logged OBS in the Scattered Knowledge Note (GIFT-BUGFIX-05) — bi-domain split as the sharpest lead (possible conjugate-faces/dual-ontology, held under over-weld ban; DUAL-CLOSE/SPIRAL pre-committed for a future second instance) — and the 15-triangle weld-species caution (Copilot image / NotebookLM φ/e/π / Dhamma-15; FIND-GA02's real Closed Triangle is ε₀·F·e=2n(K*)²/(n−1), with 15 absent). No new BUG; no status regression; nothing overwritten. BUG-K-COLLISION + BUG-NSTAR-COLLISION remain OPEN.

[v2.13 register-internal correction — see PM-REGISTER-01: this v2.12 line as originally written appended a third symbol, "BUG-PoD-relabel", to the OPEN list. That symbol has no entry anywhere in the corpus (grep: single occurrence, this footer only) and no origin session; the v2.12 session itself recorded "No new BUG", so the addition contradicted its own sentence. Diagnosed as a ghost reference (a bug name typed into the OPEN tally that was never opened), not a lost entry. The OPEN list is corrected above to its true membership (BUG-K-COLLISION + BUG-NSTAR-COLLISION), matching the v2.11 line. Original wording preserved as scar in PM-REGISTER-01.]
### v2.11 update: **staging-document reconciliation (June 2026).** Scars stranded in standalone result-notes are being merged into the permanent registers so they are not lost. This pass: **PM-STATUS-CONFLICT-01** merged here (from `CRF_Reconciliation_Note_CONJ-ZC100-01_v1.md`) — a stale-status conflict on CONJ-ZC100-01 (Part M v17.17 DER vs ZC118 v1 HYP), resolved option (b) DER-conditional, which exposed and then discharged EXPOSED-ZC101-02 at the 1/N level. The Reconciliation Note is now archivable. (Companion merges in the same reconciliation pass: PWA-DOWNSTREAM → Scattered Knowledge Note; (C3a)/K33 → Part M / Scattered Note; DEF-ZC100-01 status moves → Index. Tracked separately.) No new BUG; no status regression. BUG-K-COLLISION + BUG-NSTAR-COLLISION remain OPEN. Two carried bugs RESOLVED by source-first repair, with four "strange gifts" harvested (logged OBS in the Scattered Knowledge Note, GIFT-BUGFIX-01..04). **BUG-LEM46-PROOF → RESOLVED**: Part G Step 2 rewritten as the exact FormStructure elimination (S(1)=1≠6, S(3)=72=72), SO(3) demoted to corroboration, PM-LEM46-01 scar added; zero-error compile verified. **BUG-PARTC-HG03 → RESOLVED**, and **found to be larger than registered**: the original entry listed one false identity (T_6); machine-verifying the whole subscript column on repair surfaced a SECOND (**T_5 = |ℤ₁₅|/3 = 5 ≠ 15**; correct = |ℤ₁₅| = d_s·n_m = 15). Both readings repaired (T_6 = d_s(n−1) = d_s(2^d_s−1), T_5 = d_s·n_m), T_8 confirmed, partition 21+36+15=72 unchanged, PM-HG03-01 scar added. Gifts: **GIFT-BUGFIX-01** (S(d_s) = Clifford grade-complexity, Part M home), **GIFT-BUGFIX-02** (FormStructure crossing/overshoot at d_s=4, mirrors Key Identity — 2nd master-chain support), **GIFT-BUGFIX-03** (S(3)=T_6+T_8+T_5 = FIND-HG03 reached from the Clifford side — spiral not circle; LEM46-grade ↔ HG03-partition may be one object), **GIFT-BUGFIX-04** (the T_5 catch + its method: verify the whole column). Lesson reinforced: PM-COUNCIL-01's "7" conflation traces to BUG-PARTC-HG03 — now both its false identities are closed. BUG-K-COLLISION + BUG-NSTAR-COLLISION remain OPEN. Scars preserved; nothing overwritten.

**Purpose:** Keep a single, separate record of latent bugs and governance
hazards discovered "along the current" so none are lost between sessions.
Each entry: what, where, severity, status, fix path. None of these block
ZC100; they are queued repairs.

---

## BUG-KAPPA-COLLISION (Severity: HIGH → **RESOLVED (N)** — namespacing hazard)

**What.** The symbol `κ` (`\kappa`) denotes **three genuinely distinct
objects** across the corpus, plus several re-expressions and at least one
mislabeled count. A reader (or a future paper) cannot tell which κ is meant
without local context. This is the same class of hazard the label-namespacing
discipline (`-zcNN` suffixes) exists to prevent — but for a Greek symbol in
prose/equations rather than a LaTeX label.

**The three genuine objects:**

| Proposed name | Value | Meaning | Origin / status |
|---|---|---|---|
| **κ_C** (coupling) | 0.15007 | Mass-Constraint coupling; ties to crystallisation threshold (θ(κ_C)=0.14755 ≈ f_II,crit) | `ln(n)/(n√d_s) = √d_s·α/n`, **K7 DERIVED**, gap 0.047% (Part B) |
| **κ_R** (running) | 0.10447 | Log-linear running scale of D_KL across Z15 subgroups | Extracted from lepton poles (ZC99 v2); HYP form below |
| **κ_T** (thermo) | (dim'l) | Thermodynamic constant `k_B ln2 / H_material` | Different physical dimension (Part A/B) |

**Re-expressions (NOT separate objects, but add to the confusion):**
- κ_C also appears as `ln²(n)/(n√d_s·D_0)=0.332` and `n√d_s/D_0=14.74`
  (intermediate K-forms).
- "Each event adds κ = 0.15" (node firing) is **κ_C reused**, not a 4th object.
- "κ = 4.12 times on average" is a **count mislabeled as κ** (Part B); should
  not use the symbol κ at all.
- "κ = 36.96" — K-form intermediate, context-specific.

**Where (non-exhaustive):**
- Part B line ~2981: `κ = ln(n)/(n√d_s) = 0.150071` (K7) — κ_C.
- Part B line ~704: `κ = 0.15007`, "Mass-C coupling" — κ_C.
- Part B line ~2803: `Q_pred = √(λ₂/(κ n(n−1)))` uses κ=0.15 — κ_C.
- Part B: "Each event adds κ = 0.15" — κ_C (node context).
- Part B: "κ = 4.12 times" — mislabeled count.
- ZC99 (v1/v2): `κ = 0.4176` (v1, WRONG) / `0.10447` (v2) — κ_R.
- Part A/B: `κ = k_B ln2/H_material` — κ_T.

**Fix path (the κ-BLOCK).** Resolve exactly as the ε floor-lattice (ZC83)
resolved the multiple ε's: give each its own subscripted name and collect them
in one ordered block. Proposed canonical block:
> **κ_C** (coupling, K7), **κ_R** (running, ZC99/ZC100), **κ_T** (thermodynamic).
The mislabeled count and intermediate K-forms get renamed off the symbol κ.
**The deep payoff** (Ougit): κ_C and κ_R share ONE functional form
`f(N) = ln(N)/(N√d_s)` evaluated at N∈{8,15} — see CONJ-ZC100-01. If that
N-assignment is derived, the κ-block is not just a naming fix but a STRUCTURAL
family, exactly like the ε-lattice.

**Status:** **RESOLVED (N)** — June 2026, by the ZC117–122 floor-block arc
(Part N of the Complete Edition, v17.18). The fix-path prophecy above (Ougit,
"if that N-assignment is derived, the κ-block is not just a naming fix but a
STRUCTURAL family") was discharged exactly as written:

- **ZC117 (Conjugate Faces)** found the echo num(κ_R) = ln 15.
- **LEM-ZC118-01 (Exact)** proved that for every finite abelian group G the
  group and character bases are mutually unbiased, so the Maassen–Uffink face
  floor is ln|G| — depending only on the order.
- **THM-ZC118-01 (Near-Formal)** established the floor-block law
  `f(N) = ln(N)/(N√d_s)` under (C1) the amortization premise and (C2) the
  carried per-dimension root 1/√d_s. κ_C (N=8) and κ_R (N=15) are then the
  *same* law at two sector-indexed points — not three colliding symbols but
  one mechanism with one argument.
- **ZC119–121** evaluated the integral, built the floor-block registry, and
  read the unit-rate clock; **ZC122** closed the fixed point.

The κ-block is therefore a STRUCTURAL family, exactly like the ε-lattice
(ZC83) it was modelled on. The remaining residual GAP-ZC101-02 (0.23% on κ_R)
is now *re-read* as the two-face uncertainty floor, not closed — tracked in the
Index gap registry as **Re-read (N)**.

**Scar preserved:** the original HIGH-severity collision entry above is kept
verbatim as the problem statement; this resolution does not erase it. The
mislabeled count and intermediate K-forms (lines 28–34) still warrant renaming
off the symbol κ in a future Part B touch — that sub-item remains OPEN and is
NOT covered by the floor-block resolution (it is a cosmetic relabel, not a
mechanism).

---

## BUG-K-COLLISION (Severity: HIGH — sibling of BUG-KAPPA-COLLISION; **RESOLVED by ZC133, June 2026**)

**What.** The bare letter `K` denotes **three structurally distinct couplings**
in the floor-block / wave-dynamics corpus, differing by more than an order of
magnitude. Registered inside ZC123 but not previously carried in this register.
This is the same class of hazard as BUG-KAPPA-COLLISION (a symbol, not a label)
— and it directly poisoned an appointment: ZC122's phrase "synchronisation wave
at K*" read a sync phenomenon *at the collapse threshold* while the Φ-field is
structurally sub-threshold *in K_c terms*.

**The three genuine objects:**

| Proposed name | Value | Meaning | Origin |
|---|---|---|---|
| **K\*** (collapse) | 0.117 | Collapse/tension threshold, `D_0/n` | floor-block dynamics |
| **K_c** (critical) | ≈ 0.064 | Kuramoto critical coupling, `(2/π)σ_Ω` | WaveDeriv / sync |
| **K_eff** (effective) | ≈ 0.007 | Actual coupling, `0.05·⟨D_KL⟩` | probe-measured |

**Where (non-exhaustive).**
- ZC122 mechanism prose: "synchronisation wave at K*" — conflates K* with K_c.
- WaveDeriv v2: `K_eff = 0.0069` vs probe-measured `0.0026–0.0031` (factor ≈ 2;
  ⟨D_KL⟩ vintage V20.3 vs V21.3) — *also a vintage discrepancy*, see D4 in ZC123.
- Part B / Part N: K12 "quarter-cycle of the synchronisation wave at K*" reading.

**Fix path.** Subscript discipline before any K12 re-grounding, exactly as the
κ-block resolved BUG-KAPPA-COLLISION: each coupling gets its subscripted name
(K\*, K_c, K_eff) and a one-block ordered table; the bare `K` is retired from
prose where ambiguous. Failure Topology type: **layer-name collision**.

**Status:** **Registered (HIGH), OPEN.** June 2026, from ZC123 §obs. Blocks the
K12 quarter-cycle re-grounding route (NOT-ZC123-01 re-open route): subscript
discipline is a precondition. Distinct from the resolved κ-block — that was a
running/coupling/thermo family; this is a threshold/critical/effective family.

**v2.4 EXTENSION (ZC128.2 session) — a FOURTH member: K_c itself splits.**
The three-row inventory above counted `K_c ≈ 0.064` as one object. ZC128.2
(constructing the post-spark drive P_2) exposed that the symbol `K_c` denotes
**two distinct critical couplings** by two different reductions, an order of
magnitude apart, on the two faces:

| Proposed name | Value | Formula | Face / origin |
|---|---|---|---|
| **K_c^Ω** (classical Kuramoto critical) | ≈ 0.064 | `(2/π)σ_Ω` | matter face (ZC123 / Part N, WaveDeriv) |
| **K_c^Δ** (Ott–Antonsen critical) | ≈ 0.006 | `2Δ`, Δ=σ_Ψ²/(1−p) | mind face (ZC126 THM-ZC126-01) |

These are **not the same K_c read inconsistently**: K_c^Ω is the classical
synchronisation onset of the matter-layer phase field; K_c^Δ is the
Ott–Antonsen onset of the mind-layer lifecycle limit cycle. One Kuramoto
structure, two states across two faces — the matter-face/mind-face pattern, here
in the *critical coupling itself*. (Source: ZC128.2 OBS-ZC128.2-02.)

**The sharper trap (PWA-16 / PWA-14).** On the mind face, `K_c^Δ ≈ 0.006` sits a
hair *below* `K_eff ≈ 0.007` (the matter-face effective coupling). They are
near-degenerate in value but unrelated in definition and live on different
faces. Reading `K_c^Δ ≈ K_eff` as a relation is the precise look-elsewhere error;
the two must never be substituted. This near-degeneracy is the highest-risk
collision in the K-family and is now logged.

**Updated proposed K-block (lexicon).** The bare `K` retires; each object carries
its name: **K\*** (threshold, 0.117, `D_0/n`), **K_c^Ω** (classical critical,
0.064), **K_c^Δ** (Ott–Antonsen critical, 0.006), **K_eff** (effective, 0.007).
The base `K_c` is kept with a superscript that names the *reduction+face*, exactly
as κ kept its base and took subscripts.

**The structural-family prophecy (Ougit, in the spirit of the κ-block).** The
κ-block became a STRUCTURAL family (not a mere naming fix) once κ_C, κ_R were
shown to be one law `ln(N)/(N√d_s)` at two sector points. The K-block shows the
same signature: **if the matter/mind face-assignment is derived from δ, then
K_c^Ω and K_c^Δ are the same Kuramoto critical-coupling concept (synchronisation
onset) on the two Pontryagin faces (ZC115), and the K-block is the
coupling-strength SIBLING of the κ-block's amortization-rate family** — two
distinct families, both built on the same two-face structure. The first step to
discharge it is GAP-ZC128.2-01 (derive Δ = the mind-face K_c^Δ/2 from δ), exactly
as deriving the N-assignment discharged the κ-block. (Source: ZC128.2
FIND-ZC128.2-02, Gift/conjectural.)

**Status of the extension:** Registered (HIGH), OPEN — the K_c-split is an
APPEND to BUG-K-COLLISION (one bug, family grown from 3 to 4 members), not a new
bug, by the κ-block/ε-lattice precedent (one ordered block = one family). Scar
above preserved verbatim. Failure Topology type: **layer-name collision** (same
as the parent).

**v2.14 RESOLUTION (ZC133 session, June 2026) — both layers closed.** The
structural-family prophecy above is now discharged, and the bug is RESOLVED by
the standalone paper **ZC133** ("The K-Block as a Structural Family"). Two
layers, as the entry anticipated:
- **Cosmetic layer (DEF-ZC133-01, Exact):** the bare `K` is retired into one
  named, ordered lexicon block `{K*, K_c^Ω, K_c^Δ, K_eff}` with reading rules.
  The "synchronisation wave at K*" misreading (a threshold read as a critical
  coupling) is now structurally blocked by the lexicon itself.
- **Structural layer (THM-ZC133-01, Near-Formal):** the prophecy's precondition
  — "if the matter/mind face-assignment is derived from δ" — was discharged by
  **COR-ZC115-01 (Formal)**, so the conditional fired. `K_c^Ω` (group/matter
  face) and `K_c^Δ` (dual/mind face) are now read as one Kuramoto
  synchronisation-onset concept on the two Pontryagin faces. The two faces are
  tied through the order parameter, **K_c^Δ(r)=K*(1−r²)** (LEM-ZC133-01, Exact,
  assembled from THM-ZC126-01 + ZC128.3), with the disorder limit r→0 returning
  the mind-face onset to the matter-face threshold scale K*.

**The near-degeneracy trap survived the resolution.** The K_c^Δ≈K_eff
look-elsewhere hazard logged above is preserved as a mapped boundary in
**NOT-ZC133-01** (K_eff is measured not critical; the near-equality is a
two-small-numbers coincidence across two faces, PWA-16 — never a relation). The
resolution did not weld it.

**One lead opened, fenced.** **HYP-ZC133-01** (NEW, HYP) records the further
conjecture that the K-block (coupling strength) is the sibling of the κ-block
(amortization rate) on the same two-face structure — held under the over-weld
ban (DEF-RN06), with kill-conditions **DUAL-K-CLOSE / DUAL-K-SPIRAL**
pre-committed for a future second instance. This is a lead, not a defect; it is
tracked as an open hypothesis, not an open bug.

**Status:** **RESOLVED (P), June 2026, by ZC133** (COR-ZC133-01). Cosmetic +
structural both closed; bare `K` retired; structural-family prophecy discharged.
The paper is Index-registered (v17.21) and deferred to Part~P. Scars above
preserved verbatim; nothing overwritten.

---

## BUG-PARTC-HG03 (Severity: LOW → **RESOLVED** — two algebraic mislabels, values correct)

**What.** In Part C, FIND-HG03 (triangular-number partition of S(3)), the
subscript identities read:
> "T_6 = d_s·(n − d_s − 1) = 3 × 7"

The VALUE is fine (T_6 = 6·7/2 = 21, and 3×7 = 21), but the algebraic
identity `d_s·(n − d_s − 1)` is **wrong**: at n=8, d_s=3 it equals
3·(8−3−1) = 3·4 = **12 ≠ 21**. So "T_6 = d_s(n−d_s−1)" is a false structural
claim; the "7" in "3×7" is just the factor of the triangular number T_6=21,
not n−d_s−1 (which is 4).

**Why it matters.** Minor in isolation (the partition 21+36+15=72 is correct),
but it was the seed of a Council error: the spurious "7 = n−d_s−1" nearly
produced a false mechanism (κ_R = G/7). Worth correcting so the structural
identity column is trustworthy.

**SECOND false identity found on repair (T_5) — was NOT in the original register.**
When the fix was applied (June 2026), every identity in the subscript column was
machine-verified, not only the flagged T_6. A second false identity surfaced:
> "T_5 = |ℤ₁₅|/3"

This gives 15/3 = **5 ≠ 15**. The value T_5 = 15 is correct, but the reading
`|ℤ₁₅|/3` is wrong by a factor of 3. The correct identity is
**T_5 = |ℤ₁₅| = d_s·n_m = 15** (the pseudoscalar grade; matches Part F M2
`d_s·n_m = T_{k=3}(S(3)) = 15`, and the 𝔗_3 symmetry-sector reading
1×3×5 = 15). This catch is the value of verifying the WHOLE block, not just the
flagged item (provenance discipline; see GIFT-BUGFIX-04 in the Scattered
Knowledge Note). T_8 = n(n+1)/2 = 36 was checked and is correct.

**Where.** Part C, `\begin{finding}[Triangular number partition...; FIND-HG03]`,
the line `T_5 = |ℤ₁₅|/3, T_8 = n(n+1)/2, and T_6 = d_s·(n−d_s−1) = 3×7`.

**Fix path (applied).** Two corrections in the one subscript line:
(i) **T_6 = d_s(n−1) = 3×7 = 21** — the "7" is the FormStructure generator
(n−k) at grade k=1, i.e. n−1 = 2^d_s−1, not n−d_s−1 (=4). NOTE (correction,
see PM-HG03-02): an interim repair wrote 2d_s+1 here — also =7 at d_s=3 — but
that expression was already rejected in PM-COUNCIL-01 and has no derivation
path into the partition sum (it diverges from n−1 at d_s=4: 9 vs 15). The
correct, derivation-grounded generator is (n−1), the one already in the
FormStructure table.
(ii) **T_5 = |ℤ₁₅| = d_s·n_m = 15** — drop the spurious /3.
Partition value 21+36+15 = 72 = n(n+1) unchanged. Scar PM-HG03-01 added to
Part C recording both corrected readings.

**Status:** **RESOLVED (June 2026, two-pass).** Part C corrected (T_5 + T_6
readings repaired, T_8 confirmed), PM-HG03-01 scar added, compile verified on
the FIND-HG03 block. **Second-pass correction (BUG-HG03-T6READING, below):**
the first repair wrote T_6 = d_s(2d_s+1); an Ougit/Dirac review caught that
2d_s+1 is a re-imported killed frame (rejected in PM-COUNCIL-01) with no
derivation path. Corrected to the derivation-grounded generator
**T_6 = d_s(n−1) = d_s(2^d_s−1)**, the (n−k) factor at k=1 already present in
the FormStructure table; PM-HG03-02 scar added recording the re-import.
Delivered: `CRF_Complete_v17_16_Part_C_BUGFIX_HG03.tex` (v2, corrected
generator). The register's original entry under-counted the defect (one false
identity listed; two existed), and the first repair introduced a third (the
killed-frame re-import) — all three now recorded as lessons.

## BUG-HG03-T6READING (Severity: MED → **RESOLVED same session** — killed-frame re-import during repair)

**What.** During the BUG-PARTC-HG03 repair, the corrected T_6 provenance was
written as **d_s(2d_s+1) = 3×7 = 21**. The value is right but the generator is
an artefact: at d_s=3, three distinct expressions all equal 7 — n−d_s−1=4 (the
original false one, value wrong), 2d_s+1=7, and the true (n−k)|_{k=1} = n−1 =
2^d_s−1 = 7. The middle one, 2d_s+1, was **explicitly rejected in
PM-COUNCIL-01** (Part M) as one of the three unrelated expressions falsely
conflated to fake the κ_R=G/7 near-hit. The repair re-imported a frame the
corpus had already killed — a textbook PWA-22 violation ("don't import a
killed frame").

**Why (n−1) is correct and 2d_s+1 is not.** Every term of the partition is
generated by the single FormStructure factor (n−k): T_6 = 𝔗_1 =
C(3,1)·1·(n−1) = 3·7 = 21. The "7" is n−1. 2d_s+1 has no path into the sum; it
merely coincides at d_s=3 and diverges elsewhere (d_s=4: 2d_s+1=9 vs n−1=15).
A one-point numerical coincidence is not a second valid face (not a spiral).

**Catch.** Ougit/Dirac source-read review grepped 2d_s+1 across the corpus —
single hit, in Part M, flagged "rejected." Machine-verified the divergence at
d_s=4.

**Fix path (applied).** Part C: T_6 = d_s(n−1) = d_s(2^d_s−1) in both the
identity line and the PM-HG03-01 scar; PM-HG03-02 scar added recording the
re-import and its two independent rejection grounds. Governance: this register
and the v2.11 update line corrected (had propagated the 2d_s+1 reading).

**Status:** **RESOLVED (June 2026, same session as introduced).** My error,
caught on review before any downstream use. Lesson (reinforces PWA-14 + PWA-22):
when repairing a provenance, verify the replacement against the *derivation
that produces the term*, not merely against the target value — and check
whether the candidate generator was already rejected elsewhere in the corpus.

---

## PM-GIFT03-01 (Severity: process-scar — single-domain over-generalization, E4; GPT-caught)

**What.** During the GIFT-03 DER-attempt, the ℤ₁₅-totient route was found to
supply native homes for two of the three partition terms (T_5=15=|ℤ₁₅|=d_s·n_m;
T_8=36 from the order-φ(15)=8 object) but **not** the third (T_6=21 has no ℤ₁₅
subgroup/totient of size 6 or 21; closing the partition re-imports the Clifford
factor n−1=7). From this single-domain fail I wrote the conclusion **"21 belongs
exclusively to Clifford"** — an over-generalization: failing to find a home in
*one* alternative domain is not proof of exclusivity to another.

**Why it is the same species as a known scar.** This is the same shape as the
"n_m locks the wall" over-generalization (largeness≠mass-ness boundary,
OBS-ZC130-02): a single instance promoted to a universal claim. E4 forbids it —
a boundary must be stated relative to the domains actually tested, not all
possible domains. Representation theory, lattice theory, group extensions, and
combinatorics were **not** tested; 21=C(7,2)=3·7 has natural homes in several of
them.

**Catch.** GPT, given only the council report as an outsider with a rigid frame,
flagged "Clifford-only" as premature and proposed the corrected wording. (This is
exactly the role the outsider-audit channel exists for: catching emotional /
flow-driven over-reach that the in-flow council misses.)

**Fix path (applied).** Corrected to the named boundary NOT-GIFT03-01 below
(*"irreducible within the current ℤ₁₅–Totient program, presently Clifford-native"*).
Scar logged in the Scattered Knowledge Note (#8) and here.

**Status:** **RESOLVED (June 2026, same session).** Lesson: a domain-fail bounds
the *tested* domains only; state the boundary at that scope, never wider. The
robustness of an obstruction across several tested directions is evidence for
single-domain locality — but it is not a proof of exclusivity against untested
mathematics.

---

## BUG-NSTAR-COLLISION (Severity: LOW — symbol overloading; **RESOLVED by relabel, June 2026**)

**What.** The bare symbol `N*` denoted **three distinct objects** in the
corpus (corrected from "two" in v2.15 — see PM-NSTAR-02):
- **the mind-ratio** N* = d_b/d_v (visesa/nibbedha step ratio; ZC90/91), now
  known to be *not* a constant but a Barami-history functional N*(𝓑),
  irrational at every point (THM-ZC91-01) — the macro `\Nstar`, Part L;
- **a vote/renewal node-count** N* ≡ N_crit/f_II ≈ 503 nodes in the ZC128.1
  vote/renewal-route diagnostics (N_crit≈74 minimum votes, f_II≈0.147);
- **a bistability transition** N* in the ZC123 √3-ratio finite-N sweep
  (NOT-ZC123-02, L503): the point at which `⟨d_s⟩` crosses 1→2→3. This is a
  dimensional/bistability threshold, NOT a node-count — it is never defined as
  N_crit/f_II in the ZC123 context.

A reader cannot tell which N* is meant without local context — the same class
of hazard as BUG-K-COLLISION and BUG-KAPPA-COLLISION, but milder (the uses
rarely co-occur on a page).

**⚠ Entry-description correction (v2.15).** The original v2.7 entry (and the
Part-O provenance note it was lifted from, §ZC128.10 correctionbox) described
the second object as *"an activity/event count … integer count of
crossings/events."* Source-first reading of Part~O (PWA-4) shows this is a
**mislabel**: the colliding object is the **node-count of the global
vote/renewal map**, `N* ≡ N_crit/f_II ≈ 503` (Part~O L4341/L4351/L4528, the
vote/renewal route from Part~B + ZC110). Register-internal mislabel of the same
family as PM-ZC128.10-01; logged as scar **PM-NSTAR-01** below.

**⚠ Relabel-merge correction (v2.16).** The v2.15 fix itself erred: it treated
L503 (the ZC123 bistability transition) as the same node-count and relabelled
it `N^*_{\mathrm{node}}`, merging two distinct objects. Corrected in v2.16 —
L503 is now `N^*_{\mathrm{bist}}`. The false "gift" this merge produced
(GIFT-NSTAR-01) is RETRACTED. See scar **PM-NSTAR-02**.

**Why it mattered.** Minor, but ZC128.10 had to flag it explicitly while
correcting the GAP-ZC90-01/GAP-ZC91-01 mis-citation.

**Fix path (applied, three-way).** Each meaning now carries distinct notation:
- mind-ratio = `\Nstar` (Part L conventional owner, structural, THM-ZC91-01);
- vote/renewal node-count = `N^*_{\mathrm{node}}` (7 sites: L4203, L4341,
  L4351×2, L4354, L4528, L4664 — ZC128.1 + the ZC126 route list);
- bistability transition = `N^*_{\mathrm{bist}}` (L503, ZC123 NOT-ZC123-02).

The scar row PM-ZC128.1-02 (L4604) is preserved verbatim per scar discipline
(not relabelled); the §ZC128.10 provenance note (L10248) is corrected to name
all three objects. Cosmetic relabel; no mechanism affected. Part~O recompiles
0/0/0/0 (162 pp).

**Status:** **RESOLVED (relabel, three-way), June 2026.** Mind-ratio =
`\Nstar`; renewal node-count = `N^*_{\mathrm{node}}`; bistability threshold =
`N^*_{\mathrm{bist}}`. No surviving gift: the GIFT-NSTAR-01 OBS was an artifact
of the v2.15 merge and is retracted (PM-NSTAR-02). DUAL-SPIRAL remains armed for
a genuine future instance.

---

## PM-NSTAR-01 (Severity: process-scar — register/source mislabel of a colliding object)

**What.** BUG-NSTAR-COLLISION as registered (v2.7) and the Part-O §ZC128.10
provenance note both described the object colliding with the mind-ratio `N*` as
*"an activity/event count (integer count of crossings/events)."* The source
(Part~O, vote/renewal route) defines it as a **node-count** `N* ≡ N_crit/f_II ≈
503` — a system-size, not a count of events.

**The defect.** A colliding symbol was registered with the *wrong gloss* of one
of its two meanings. Distinct in species from PM-REGISTER-01 (a ghost name with
no body) and from the T_5 catch (a real defect under-counted): here the object
is real and correctly flagged as colliding, but its *description* was wrong —
inherited from a summary rather than read from the source.

**Why it matters.** Had the relabel been done from the entry text alone, the
node-count would have been renamed `N*_count` (an event count) — a name that
misrepresents `N_crit/f_II`. Reading the source first produced the correct name
`N^*_{\mathrm{node}}`. Same lesson as PM-ZC128.10-01: a gloss in a register is a
claim with provenance; verify it against the source before acting on it.

**Catch.** Source-first relabel pass (this session): grepping the actual `N^*`
occurrences in Part~O showed every one was either the mind-ratio macro or the
`N_crit/f_II` node-count — never an "event count." The entry's gloss had no
source.

**Fix path (applied).** Entry description corrected (above); node-count
relabelled `N^*_{\mathrm{node}}` from its correct meaning; Part-O provenance
note corrected. Original wrong gloss preserved in this scar.

**Status:** **RESOLVED (June 2026).** Lesson: when relabelling a colliding
symbol, name each use from the source definition, not from the bug entry's
prose — the entry may itself carry a mislabel.

---

## PM-NSTAR-02 (Severity: process-scar — a value-match weld WE created via an over-eager relabel)

**What.** The v2.15 relabel pass treated every bare `N^*` in Part~O as one of
two meanings (mind-ratio vs. node-count) and relabelled all seven non-mind-ratio
sites to `N^*_{\mathrm{node}}`. One of those sites — L503, in NOT-ZC123-02 (the
√3 sigma-ratio finite-N sweep) — was **not** the vote/renewal node-count. There
`N^*` is a **bistability transition**: the point at which `⟨d_s⟩` crosses
1→2→3. It has no definition as `N_crit/f_II` anywhere in the ZC123 context. So
the relabel **merged two distinct objects** (a renewal node-count and a
bistability threshold) under one new symbol — manufacturing a collision while
resolving the registered one.

**The false gift it produced.** On the strength of that merge, GIFT-NSTAR-01 was
logged OBS: "the node-count `N*` appears in both the vote/renewal route (L4341)
and the bistability d_s-crossing (L503) — a candidate shared structure." But the
two `N*`s were never the same symbol's meaning; they only *became* the same
glyph **because we relabelled them identically**. The "co-occurrence" was an
artifact of our own edit, and the underlying numeric coincidence (renewal
≈503 vs. sweep rung 500) is exactly the **value-match weld species** (scar #9) —
here self-induced. GIFT-NSTAR-01 is **RETRACTED**.

**Why it matters / how it was caught.** This is the mirror image of PM-NSTAR-01:
there the *register* mislabelled an object; here *we* did, in the act of fixing
it. An outsider-style review that re-read both sites against source (correctly
pre-committing DUAL-CLOSE/DUAL-SPIRAL) flagged that L503's `N^*` is a sweep-era
bistability threshold, not a renewal count — even though that review also
mis-described L503's role as a "sweep axis" (the sweep variable is `N`; `N^*` is
the threshold the d_s ladder crosses). The substance of its catch stands: two
different objects, wrongly unified.

**Fix path (applied).** L503 relabelled `N^*_{\mathrm{bist}}`; ZC128.1/ZC126
renewal sites keep `N^*_{\mathrm{node}}`; mind-ratio keeps `\Nstar`. Three
symbols, three meanings. Part~O recompiles 0/0/0/0 (162 pp). GIFT-NSTAR-01
struck from the Scattered Knowledge Note (marked RETRACTED, not deleted —
scar discipline).

**Status:** **RESOLVED (June 2026).** Lesson: a relabel is a claim that two
tokens mean the same thing; verify *each* token against source before unifying.
Resolving one collision can create another if the merge is done from a
two-bucket assumption. "Gifts" that appear *because of* an edit we just made are
suspect by construction — check whether the structure pre-existed the edit.

---

## BUG-LEM46-PROOF (Severity: MED → **RESOLVED** — proof defect repaired; lemma conclusion always stood)

**What.** The proof of **LEM-ZC46-01** (Part G, the joint-uniqueness lemma that
selects d_s=3) contains an arithmetic slip in Step 2, the step that is supposed
to eliminate the spurious root d_s=1.

The Key Identity 3d_s = 2^d_s + 1 has **two** positive-integer roots, d_s=1 and
d_s=3 (correctly stated in the proof's Step 1). Step 2 should knock out d_s=1
via the FormStructure condition S(d_s) = n(n+1), n = 2^d_s. The proof writes:

> "For d_s = 1: n = 2, S(1) = 6 ≠ 2·3 = 6 — wait, 6 = 6; we need the stronger
> FormStructure condition that the spectral dimension crystallises, which
> requires the SO(3) attractor mechanism to be non-trivial…"

**The slip.** S(1) is **1, not 6**. The author put the value of n(n+1)=6 into
the S(1) slot, hit the false coincidence "6=6," and — believing FormStructure
failed to separate the roots — abandoned the algebraic elimination and switched
mid-proof to a weaker SO(3)/"needs n≥8 modes" argument that leans on V20.5/V20.6
simulation.

**The truth (machine-verified, S(d_s) = Σ_{k=0}^{d_s} C(d_s,k)·k(n−k)):**

| d_s | S(d_s) | n(n+1) | match |
|---|---|---|---|
| 1 | **1** | 6 | no |
| 2 | 10 | 20 | no |
| 3 | 72 | 72 | **yes** |

FormStructure eliminates d_s=1 **algebraically and cleanly** (S(1)=1 ≠ 6). No
SO(3) attractor / simulation argument is needed for the elimination at all.

**Why it matters.** Two downstream effects:
1. The lemma's proof currently rests its load-bearing step on a simulation
   appeal (SO(3) needs ≥8 modes) when a one-line exact inequality (S(1)=1≠6)
   does the job. A reader auditing the proof meets a visible "wait, 6=6" and a
   weakened argument.
2. External recall tools reading this proof reproduce the error — they report
   that d_s=1 is excluded by SO(3)/crystallisation stability (or by K35=72),
   when the actual separator is the FormStructure value mismatch. The defect
   propagates as mis-citation.

**What is NOT affected.** The **conclusion** of LEM-ZC46-01 (d_s=3, n=8, n_m=5
unique) is correct and unchanged. The Key Identity, FormStructure theorem
(THM-FormStr: S(d_s)=n(n+1) holds uniquely at d_s=3), and every result built on
LEM-ZC46-01 stand. This is a proof-presentation bug, not a result bug.

**Where.** Part G, LEM-ZC46-01, Step 2 of the proof (the "wait, 6=6" line).

**Fix path.** Replace Step 2 with the exact elimination: compute S(1)=1, note
S(1)=1 ≠ 6 = n(n+1)|_{d_s=1}, conclude d_s=1 fails FormStructure. Optionally keep
the SO(3) observation as a *physical* corroboration (d_s=1's n=2 modes cannot
form an SO(3) sync pattern) — but as corroboration, not as the eliminator. Note
the slip as a preserved scar (PM-LEM46-01) in the corrected version.

**Status:** **RESOLVED (June 2026).** Part G corrected: Step 2 rewritten as the
exact elimination (S(1)=1 ≠ 6, S(3)=72=72), SO(3) demoted to non-load-bearing
physical corroboration, PM-LEM46-01 scar added preserving the original slip.
Compile verified zero-error (3-pass xelatex, macro patch v17.19): 0 errors /
0 overfull >10pt / 0 missing chars, 61 pp. Delivered:
`CRF_Complete_v17_16_Part_G_BUGFIX_LEM46.{tex,pdf}`. Two gifts surfaced during
repair, logged OBS in the Scattered Knowledge Note: **GIFT-BUGFIX-01** (S(d_s) is
the grade-complexity of the Clifford product, home in Part M) and
**GIFT-BUGFIX-02** (FormStructure is a crossing/overshoot mirroring the Key
Identity — both overshoot at d_s=4: S(4)=432>272 while 2^d_s>3d_s; d_s=3 is a
common crossing, second independent support for the master chain). Original
surface: ZC130 v2.2 / d_s=1-provenance session.

---

## Cross-cutting lesson (PM-COUNCIL-01, scar)

Both bugs above fed a single Council failure mode in this session: a spurious
"7" (from BUG-PARTC-HG03's false identity) was conflated across three unrelated
expressions (n−d_s−1=4, 2^d_s−1=7, 2d_s+1=7) and dressed as a mechanism for
κ_R = G/7 (0.82%). Machine verification caught it. The guard (now PWA-14, and
reinforced here): **a near-hit whose "explanation" requires an integer that
turns out to have a different/false origin is an artefact, not a structure.**
Verify the integer's provenance before believing the mechanism.

**PM-ZC124-02 (scar, June 2026 — same family).** ZC124 v1 built a *causal*
mechanism — "a 3D-init bias suppresses the d_s estimator variance, giving
σ_post = 0.358" — on top of a single ablation-table cell that was never rerun.
Direct reproduction (ZC123 v2 / ZC124 v2 / V20.6 erratum) showed the cell is
**corrupt**: the biased build actually gives σ ≈ 0.55, the same as the
unbiased builds, and 0.358 reproduces nowhere. The conclusion (0.358 spurious)
survived only because it was independently true; the mechanism was retracted.
Failure Topology type: **causation-from-a-corrupt-cell** — the dual of
PM-COUNCIL-01's false-integer (one is a fabricated *integer* provenance, the
other a fabricated *causal* provenance; both are unverified-provenance hazards
under PWA-17). Guard: a number anchoring a causal or structural claim must be
*reproduced*, not quoted — especially when it is the load-bearing contrast in
an ablation.

**σ_post provenance — CLOSED (June 2026).** The orphaned σ_post = 0.358
(ZC123 FIND-02 v1) is traced to its end: the corrupt baseline-row σ cell of
the V20.6 ablation table, copied without rerun across V20.6 → GeomLock →
ZC123 → ZC124. Not a converged value, not an init-bias artifact, not a
physical floor. The V20.6 headline result (3D emergence, bias not
load-bearing for the mean) is reproduced and stands; only the σ cell and the
downstream claims that leaned on it are corrected. See `CRF_V20_6_Erratum_v1`.

**PM-STATUS-CONFLICT-01 (scar, June 2026 — stale-status family).** Two
contradictory statuses were carried on one atomic ID, CONJ-ZC100-01: **Part M
v17.17** (ZC101 Atomic Registry) had lifted it HYP→DER in real time and closed
GAP-ZC100-01 via THM-ZC101-01/02; **ZC118 v1** (a later quantum-arc session)
still read it as HYP/DER-candidate with GAP-ZC100-01 "advanced, open." Cause:
the ZC118 session worked from the *standalone v1* of ZC100 ("N=15 observed, not
forced"; integral "set up, not evaluated") and consulted ZC101 only for the
auxiliary fact (the walk, n=φ(15)=8) — it never re-read ZC101's Atomic Registry,
so it missed the integrated edition's closure. Mirror-image of the very
stale-status hazard the Part M handoff itself had flagged. **Resolution
(option (b), author-confirmed):** CONJ-ZC100-01 → **DER-conditional**,
GAP-ZC100-01 → **closed-conditional** (index half unconditional via
THM-ZC101-01; weight half conditional on discharging EXPOSED-ZC101-02). The
conflict was *productive*: it exposed an untagged premise — **EXPOSED-ZC101-02**
(the weight w = 1/(|G|√d_s) of DEF-ZC100-01 is an imposed normalization, not a
derivation), which equals ZC118's premise (C1) ≡ sub-route (b) of GAP-ZC100-01
≡ GAP-ZC118-01(1): four labels, one object. **EXPOSED-ZC101-02 was then
DISCHARGED at the 1/N level** in the same session (see
`CRF_DEF-ZC100-01_Evaluation_Result_v1.md`): the per-event value ln15/15 is
forced by the Axiom-2 counting measure + the exact 15-tick traversal
(ZC114/115) + a cycle total fixed by three independent routes; the √d_s factor
remains carried (= (C2), GAP-ZC118-01(2), open). Tag preserved as history: for
one session window the corpus carried a DER resting on an untagged premise.
**Rule reinforced (kin to PWA-4 source-first):** before writing a standalone
paper against an upstream pillar, check the *integrated* real-time status
(current Part + Index), not the standalone v1 of the pillar. Merged from
`CRF_Reconciliation_Note_CONJ-ZC100-01_v1.md` (now archivable).

---

## v2.3 update (June 2026): GAP-ZC128-01 registered + the two-layer K finding

### GAP-ZC128-01 (Severity: HIGH — blocks THM-ZC126-01 → DER)

**What.** The growth-rate theorem THM-ZC126-01, `mu = (K - K_c)/2`, takes its
coupling input as `K = K* = 0.1175`. ZC126's kill-condition (b) asks for `K =
K*` to be **derived as the Kuramoto coupling**, not merely matched. Tracing
the provenance of K* exposes that K* carries **two distinct roles** that the
corpus has not yet shown to be one object:

| Role | What K* is | Source |
|---|---|---|
| **Threshold-role** | the D_KL level at which a *single node* fires: fixed point `θ(K*) = K*` | Part B line 702/1424 (GI-tier, closed 0.001%) |
| **Coupling-role** | the *collective* Kuramoto phase coupling of the lifecycle limit cycle, used in `mu = (K - K_c)/2` | ZC126 THM-ZC126-01 |

**The link (why it is not a pure category error).** Current Part B (line 556)
states the Φ-Kuramoto field "pulls neighbours toward synchronised spark." So
the coupling-role and threshold-role are **causally linked**: the collective
coupling drives nodes *toward* the single-node firing threshold, and they meet
at the δ-Spark (the convergence event). They are two moments of one event, not
two unrelated quantities sharing the scale 0.1175 because both tie to D_0.

**Why it is nonetheless OPEN (not DER).** The link is **mechanistic**
(coupling drives toward threshold) not **algebraic** (coupling equals
threshold). Promoting THM-ZC126-01 to DER requires deriving that the
collective synchronisation coupling **equals** the single-node firing
threshold, not merely that it drives nodes to it.

**Attack route (the δ-Spark mechanism).** δ-Spark is where synchronised firing
= collective threshold crossing. The promotion path is: derive that the
sync-coupling strength = firing threshold via the δ-Spark mechanism (Part B
"Φ pulls neighbours toward synchronised spark"), then connect to the ZC110
limit-cycle clock (δ-Spark → cyclic re-firing → ω_cyc). This is the convergence
point of "the current of reality" (gradient crossing meets collective
SO(3)-lock) that subsequently becomes the quantum lifecycle clock.

**Kill-condition (pre-committed) for closing GAP-ZC128-01.** Promote
THM-ZC126-01 → DER, and hence GAP-ZC110-02 from CONDITIONALLY CLOSED → CLOSED,
only if: the single-node firing threshold `θ(K*)=K*` is derived to **equal**
the collective Kuramoto coupling of the lifecycle cycle (not merely to drive
nodes toward it), from δ-dynamics — OR an independent E4 second quantity
confirms the identification. Penrose guard: the corpus has a precedent for
mistaking a near-coincidence for a theorem (the n=8 / `|β|=d_s/(2 ln 2)`
near-coincidence, refuted by the n-scan: n=4 gives d_s≈3.58, not 2). Do **not**
promote on numerical proximity alone.

**Status:** Registered (HIGH), OPEN. June 2026, from the ZC128 v2 treasure-dig
session. Blocks the DER promotion of THM-ZC126-01 and the full closure of
GAP-ZC110-02. Does not affect ZC128 v2's CONDITIONAL closure, which already
states it is conditional on exactly this promotion.

### Cross-era two-layer K finding (supporting GAP-ZC128-01)

The symbol K denotes couplings of **two different fields at two different
layers**, confirmed across the V20.3 era (uploaded source, March 2026) and the
current ZC era:

- **K_eff ≈ 0.0069** (matter-layer phase field Φ): the *operating* coupling;
  K_eff < K_c (sub-threshold) → decoherence/dephasing (ZC107, Part N; and the
  V20.3 "Kuramoto sub-threshold" that gives f12 = d_s/2 = 3/2).
- **K* ≈ 0.1175** (lifecycle layer): the *threshold/collective* scale, used as
  the coupling in ZC126's collective limit cycle (above its own threshold,
  coherent, μ>0, carries barami).

These are **not the same Kuramoto coupling read inconsistently**. The apparent
17× conflict (K*/K_eff) is an artefact of the shared symbol K
(BUG-K-COLLISION), not a physical contradiction. This is the matter-face /
mind-face two-state pattern: one structure (the n=8 phase field) appearing in
different states across layers. Cross-era confirmation strengthens
BUG-K-COLLISION's HIGH severity: the collision nearly caused a false inference
that the ZC126→128 chain was broken at its base (the dig's first-pass error,
corrected by reading which field each K is the coupling *of*).

**Guard added:** never compare a coupling across layers without first checking
which field it is the coupling of (kin to PWA-16: which population; here, which
*field/layer*). A coupling at the matter-phase layer and a coupling at the
lifecycle layer are not comparable and not substitutable.

*v2.3 filed by the ZC128 v2 session (Shadow Council, June 2026). GAP-ZC128-01
is the sharpest open statement of ZC126's kill-condition (b); δ-Spark is its
attack route. BUG-K-COLLISION remains HIGH/OPEN; this finding is additional
evidence for its severity, not a resolution.*

---

## v2.4 update (June 2026): the ZC129 two-wall session + the ZC128.2 coupling-projection session

### Part A — ZC129 two-wall session (merged from governance patch)

#### GAP-ZC113-01(iii) — the (D_KL, r) criterion upgrade: PARTIALLY CLOSED

**What.** PROBE-C left GAP-ZC113-01(iii) open: upgrade the entanglement
criterion from `D_KL(C1‖C2)→0` (necessary, phase-blind, capped at the classical
bound 2) to something sufficient, reusing the ZC107 order parameter r_jk.

**Disposition (ZC129 Part II).**
- **PARTIALLY CLOSED.** LEM-ZC129-01 adds r_jk and separates the D_KL-identical
  pair (singlet r=1 vs classical r=0). THM-ZC129-01 builds the cross-cut
  residual R = C_l1(ρ) − C_l1(ρ_A⊗ρ_B), which certifies entanglement for
  **all pure** two-qubit states (R>0 ⇔ entangled), fixing the |++⟩ false
  positive that r alone admits.
- **The mixed-state case is proven OUT OF REACH** for coherence objects
  (FIND-ZC129-01): on the Werner family the residual mislabels the entire
  sub-threshold band p∈(0,1/3]. No l1-coherence functional can place the
  classical/quantum cut; the Werner threshold p=1/3 is the falsification
  signature.

**Status.** PARTIALLY CLOSED (pure done, mixed impossible-for-coherence).
Machine-verified 5/5 (verify_zc129.py). Not a bug; gap-registry delta only.

#### GAP-PROBE-C-01 — composition from δ: SHARPENED (still OPEN)

**What.** Derive from δ how two possibility spaces compose (P1⊗P2). PROBE-C
treated the criterion-upgrade and the composition-derivation as two SEPARATE
route candidates.

**Sharpening (ZC129 OBS-ZC129-01).** They are ONE route. The pure-state
certifier (THM-ZC129-01) requires a tensor cut as input, and the mixed-state
wall (FIND-ZC129-01) is the classical/quantum boundary, which lives in the
composition algebra. Both are blocked by the same missing object. The gap is
re-stated concretely: **supply the ZC114 CRT factorisation
ℂ[ℤ₁₅]≅ℂ[ℤ₃]⊗ℂ[ℤ₅] as the tensor cut, recompute the residual on that cut, and
test whether the Werner threshold is reproduced from δ-structure.** ZC114 is
the only DERIVED two-subsystem statement in the corpus — the door through the
wall.

**Penrose guard (carried).** The ZC114 isomorphism is algebraic; before closure
it must be shown to be the PHYSICAL composition cut (a discharge in the spirit
of ZC116's (A-comp3)), not merely an isomorphism that fits. Do not promote on
the isomorphism alone.

**Status.** SHARPENED, OPEN. The next load-bearing target in the quantum line.

#### COR-ZC129-01 — cosmological-floor coupling identity (registered, not a bug)

**What.** ε_univ·(1+w_DE)² = (ln2)²φ²/[2n·d_s²(n−1)e], exact to machine zero.
Recorded here for the gap/identity registry, with the explicit note that it is
a **substitution corollary**, not a bug and not a new theorem: it composes two
exact pillars (EQ-K04/LEM-ZC76-02 and COR-ZC69-02) through the bridge K*, which
cancels. The corpus precedent is PM-ZC82-RETRACT-02 / PM-ZC81-RETRACT-01
(defined-pair substitution tautologies). The genuine content is FIND-ZC129-02
(the exponent 2 as a two-face signature), not the identity's holding. No bug;
recorded so a future paper does not re-discover the identity and over-claim it.

### Part B — ZC128.2 coupling-projection session (this session)

#### GAP-ZC128-01 — RESHAPED (still OPEN, target moved)

**What.** GAP-ZC128-01 asked: derive that the collective Kuramoto coupling K
**equals** the single-node firing threshold K* (algebraic equality), to promote
THM-ZC126-01 → DER.

**Disposition (ZC128.2).** ZC128.2 constructed the missing second projection P_2
(the post-spark self-consistent drive) and ran the pre-committed kill-condition:
- **P_2 is a DERIVED map (LEM-ZC128.2-01):** `K = Δ + √(Δ² + K*²) = 0.120018`,
  composing the θ-fixed-point K* with the Kuramoto coherent branch r²=1−2Δ/K via
  the drive condition Kr=K*. Non-circular (returns K≠K*, unlike the Jaynes
  route). Two prior candidates (θ'(K*)=0.939, a slope; local curvature=0.387)
  fail by category mismatch — killed on record as OBS-ZC128.2-01.
- **The residual is a closed-form finite-width tax (FIND-ZC128.2-01):**
  `(K−K*)/K* = x + √(1+x²) − 1` with x=Δ/K*=0.02565, giving 2.597% to machine
  zero. The 2.6% that ZC128.1 called "small but stubborn" is now a quantity with
  a closed form and a physical reading (the surcharge for non-zero frequency
  spread).
- **The PROJECTION reading FAILS the deformation test (THM-ZC128.2-01):** under
  deformation of D_0 (hence K*) at fixed Δ, the residual is NOT an invariant
  angle — it drifts 0.56% → 16.2%, tracking x=Δ/K*. Test A (projection) fails.
- **The ATTRACTOR-LOCK reading SURVIVES:** K and K* are distinct objects locked
  by Kr=K*, which forces K>K* strictly; equality K=K* is recovered only in the
  zero-spread limit Δ→0. This is consistent with every ZC128.1 observation
  (consistent-not-forced; small-but-stubborn; surfaces only at transitions).

**Effect.** GAP-ZC128-01's target MOVES: the old target (derive K=K*, algebraic)
is shown NOT to hold under the drive lock for any Δ>0 — it was unreachable as
stated. The new target is GAP-ZC128.2-01 below. THM-ZC126-01 remains **not-DER**.
Machine-verified 5/5 (verify_zc128_2.py). Disposition: HYP-ZC128.1-01
projection-reading DOWNGRADED; attractor-lock reading is the survivor (itself HYP,
with its own kill-condition = the Δ-derivation). Not a new bug; gap-registry
reshape + the Kc-split append to BUG-K-COLLISION (see that entry).

#### GAP-ZC128.2-01 — derive the frequency spread Δ from δ (OPEN, inherits GAP-ZC128-01)

**What.** Derive Δ, the Ott–Antonsen half-width of the lifecycle oscillators'
frequency spread, from δ-structure. ZC126 gives the candidate form
Δ=σ_Ψ²/(1−p) (one of three), undischarged.

**Why load-bearing.** By THM-ZC128.2-01, Δ is the SOLE undetermined input to the
collective coupling: once Δ is derived, K=Δ+√(Δ²+K*²) is derived, the residual is
derived, the attractor-lock reading promotes from HYP, THM-ZC126-01 → DER, and
GAP-ZC110-02 (lifecycle clock) closes downstream. It is also the first step of the
K-block structural-family prophecy (FIND-ZC128.2-02): Δ is the mind-face K_c^Δ/2.

**Penrose guard (carried from GAP-ZC128-01).** Do not promote on numerical
proximity (precedent: the n=8 / |β|=d_s/(2 ln2) near-coincidence, refuted by the
n-scan). Any derived Δ must be shown to be THE Ott–Antonsen half-width, not merely
a constant of the right size; the ZC128.2 deformation test is the model for the
required check.

**Status.** Registered, OPEN. The next load-bearing target in the lifecycle line.

### Part C — ZC128.3 convergence session (this session, continued)

#### GAP-ZC128.2-01 — RESHAPED again: "constant Δ" → "Δ is Δ(r)" (still OPEN, target moved)

**What.** GAP-ZC128.2-01 (from the ZC128.2 session, Part B above) asked: derive
the constant Δ from δ, as the sole missing input to the collective coupling.

**Disposition (ZC128.3).** ZC128.3 pursued this and found — via the author's
spiral/not-circle observation — that **there is no constant Δ to derive**:
- **Three independent faces of Δ (OBS-ZC128.3-01):** selection/OU
  (Δ_A=σ_Ψ²/(1−p)=0.00300), order-parameter (Δ_B=K*(1−r²)/2), drive-lock
  (Δ_C=(K²−K*²)/(2K)). Each reached by tearing free of a different wall; each a
  distinct mechanism.
- **The faces cohere (THM-ZC128.3-01):** the order-parameter and drive-lock
  faces close a self-consistent loop — r_obs=0.997 → Δ=0.000350 → K=0.117331 →
  r_impl=0.997009, deviation +0.0009%. NON-tautological: the drive-lock K differs
  from the naive K*/r (0.11733094 vs 0.11733200). This is the E4 cross-domain
  second quantity that ZC126/127 lacked (the natural √μ-vs-σ_post check was
  forbidden by ZC124).
- **Δ is RUNNING, not constant (FIND-ZC128.3-01):** Δ(r)=K*(1−r²)/2. F1 (0.00300)
  is Δ at an EARLIER r≈0.974; the late-era 0.00035 is Δ at r=0.997. Both correct
  at their own r. The "form-selection problem" (ZC127) dissolves: F1 is not a
  rival to the order-parameter expression — it is the same Δ(r) sampled when the
  field was less coherent. This is also WHY Δ cancels in ZC128's μ(r)=K* r²/2.

**Effect.** GAP-ZC128.2-01's target MOVES from "a constant Δ" to "the running law
Δ(r)", which is now DERIVED. The residual content — deriving r(t), the
synchronisation dynamics — is logged as GAP-ZC128.3-01. **Δ is promoted
Candidate → DERIVED**, not by selecting a form, but by face-convergence (E4).
Machine-verified 5/5 (verify_zc128_3.py).

#### GAP-ZC128.3-01 — derive the synchronisation dynamics r(t); the geometric F3 form (OPEN)

**What.** Two open items inherited:
(1) Δ(r) is derived, but r is a dynamical/observed quantity (OBS-ZC123: r swings
0.07→1.0). The right remaining question is "what sets r(t)" — the
synchronisation dynamics, a distinct and explicitly open problem.
(2) F3 = √φ_g/(n·T_avg) (ZC127's third form, spark-timing jitter) is GEOMETRIC,
not an OU quantity; it belongs to a different family and is left as an open
companion — it is NOT subsumed by the Δ(r) running law (which is the OU/Face-A
and order-parameter/Face-B object).

**Status.** Registered, OPEN. The amplitude line's next target (r-dynamics)
sits at R_1→R_max.

#### PM-ZC128.3-01 — the OU convention trap, EXPLAINED (scar preserved, PM-ZC128-02 lineage)

**What.** ZC128 Route 1 (PM-ZC128-02) derived Δ=σ_Ψ²/(1−p) via OU→phase-diffusion
but stalled on a 3-fold convention ambiguity (one-sided Green-Kubo / cumulative
long-run variance / two-sided Green-Kubo, span 10×); matching the observed 333 sw
was convention-fixing by data. **This session independently re-walked the
identical step** (an instance of the spiral, caught by the corpus-precedence PWA).

**The explanation (ZC128.3).** The convention trap is now diagnosable: it arises
from asking for a TRANSPORT COEFFICIENT (which carries a one-sided/two-sided
convention) when Δ is in fact a BRANCH QUANTITY Δ=K*(1−r²)/2 fixed by the order
parameter, where no convention enters. F1 is a correct SAMPLE of Δ(r) at an early
r, reached by a route that happens to carry a convention artifact. The trap is
the symptom of asking the wrong face's question — not a flaw in F1.

**Status.** Scar preserved and explained, NOT re-opened. Do not promote the OU
route as an independent derivation of Δ. Failure Topology type: convention-by-data
(PM-ZC128-02 / PM-ZC128.2-02 lineage; kin to substitution-tautology).

#### OBS-ZC128.3-02 — spectral-floor match (held at OBS, NOT load-bearing)

**What.** Δ_A=0.00300 to 0.004% needs the spectral floor ε_can=0.007550; the
bridge floor ε_univ=0.007599 gives +1.31%. Since σ_Ψ=ε_0(n+2)/√(2n+3), the match
selects the R_0 spectral/Fiedler face of the two-layer floor (PWA-8), consistent
with Ψ being a static-spectral identity field.

**Why OBS, not used.** Selecting ε_can BECAUSE it matches is convention-fixing by
data — precisely the PM-ZC128-02 error. Recorded as a corroborating curiosity
(suggestive that the frequency spread lives on the spectral, not cosmological,
floor); the promotion of Δ rests on the loop closure (THM-ZC128.3-01), NOT on
this number. Status: OBS. A clean coincidence worth remembering, not leaned on.

*v2.4 Part C filed by the ZC128.3 convergence session (Shadow Council, June 2026).
No new bug; one gap reshape (GAP-ZC128.2-01 → Δ(r)) + one new gap (GAP-ZC128.3-01,
r-dynamics + geometric F3) + two preserved scars (PM-ZC128.3-01 convention trap
explained; OBS-ZC128.3-02 floor match held at OBS). Δ promoted Candidate→DERIVED
by face-convergence. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN. All
append-only; prior entries preserved as history.*

---

*v2.4 filed by the ZC129 + ZC128.2 sessions (Shadow Council, June 2026). No new
bug registered; ZC129 contributes two gap deltas + one identity registration;
ZC128.2 contributes one gap reshape + one new gap + the Kc-split APPEND to
BUG-K-COLLISION (one bug, 3→4 members). BUG-K-COLLISION and BUG-PARTC-HG03 remain
OPEN, unaffected in severity. All additions append-only; prior entries preserved
as history.*

---

### Part D — ZC128.4 firing-gated-dynamics session (this session)

#### GAP-ZC128.3-01 — ADVANCED: r(t) derived as firing-gated relaxation (target reduced, still partially OPEN)

**What.** GAP-ZC128.3-01 (from the ZC128.3 session, Part C above) asked: derive
the synchronisation dynamics r(t), the quantity ZC128.3's running Δ(r) rides on.

**The advance (ZC128.4).** The Ott–Antonsen slow manifold (THM-ZC126-01),
ṙ = −Δr + (K/2)r(1−r²), with Δ read as a running RATE Γ(t)=σ_Ψ²/ν_fire(t) and the
coupling at its drive-lock value K→K*, becomes the firing-gated flow
ṙ = (K*/2)r(1−r²) − Γ(t)r. Three machine-verified properties (5/5,
verify_zc128_4.py): (i) its adiabatic fixed point IS ZC128.3's branch
r²=1−2Γ/K* (tracked to 1e−6); (ii) it self-terminates at the observed r=0.997
once Γ floors at the finite-N activity residual Γ_∞=0.00035 (= Face-B late-era
Δ), shape-robustly; (iii) the OBS-ZC123-02 anomaly corr(K_eff,r)=−0.905 is
DERIVED in sign (model −0.99; drive-driven control +0.70 — textbook coupling
onset falsified for the late era). FIND-ZC128.4-01: Δ is a running rate, and the
published F1=σ_Ψ²/(1−p) is exactly Γ at FULL activity (ν_fire=1−p), to 1.4e−16 —
the "form-selection problem" was a snapshot of a moving rate.

**Effect.** GAP-ZC128.3-01's target MOVES from "an entire trajectory r(t)" to
"one boundary-pinned scalar function ν_fire(t)" — endpoints fixed
(ν_fire(0)=1−p; ν_fire^∞=σ_Ψ²/Γ_∞), shape open. Logged as GAP-ZC128.4-01.
r(t) is now KNOWN to be firing-gated relaxation (not coupling-driven onset);
this is the structural close, with one residual function.

**Status.** ADVANCED (partially closed). The dynamics are characterised at
Near-Formal (R_1); the residual ν_fire(t) sits at R_1→R_max.

#### GAP-ZC128.4-01 — derive the firing-rate decay ν_fire(t) (OPEN, inherits GAP-ZC128.3-01)

**What.** The single unforced input to the firing-gated flow is ν_fire(t), the
per-sweep R-event (firing) rate. Both endpoints are pinned by structure:
ν_fire(0)=1−p=0.1 (full activity, ZC109) and ν_fire^∞=σ_Ψ²/Γ_∞ (finite-N
activity floor set by r_obs=0.997). Only the decay SHAPE between them is open;
the self-termination result is shape-robust, so the endpoint physics does not
wait on it.

**Where.** ZC128.4 §6 (the reframe box); the flow integrates in
verify_zc128_4.py. Belongs to the firing/transition (bridge-layer) structure,
not the wave layer.

**Fix path.** Derive ν_fire(t) from the R-event statistics of the rejuvenation
cycle (candidate: the OU first-passage / firing-rate decay as the cycle charges).
Companion: the geometric F3 form remains a SEPARATE open item (R_0 family) — see
PM-ZC128.4-02; it is NOT the floor and does NOT close this gap.

**Status.** Registered, OPEN. R_1→R_max.

#### PM-ZC128.4-01 — the OU convention trap, a SECOND diagnosis (scar preserved, PM-ZC128-02 lineage)

**What.** PM-ZC128.3-01 (Part C) explained the OU convention trap as asking for a
TRANSPORT COEFFICIENT when Δ is a BRANCH QUANTITY. ZC128.4 sharpens that
diagnosis without re-opening it: the one-sided / cumulative / two-sided
conventions disagree because Δ is a RUNNING RATE Γ(t)=σ_Ψ²τ_c(t), and each
convention corresponds to a DIFFERENT TEMPORAL SAMPLE of that rate (a different
effective τ_c). A transport coefficient is one number; a running rate is a
function — reading the function as the number forces a choice of sample, which is
exactly the convention ambiguity.

**Status.** Scar preserved and explained (second diagnosis), NOT re-opened. Do
not promote the OU route as an independent derivation of Δ. Failure Topology
type: rate-read-as-coefficient (PM-ZC128-02 / PM-ZC128.3-01 lineage).

#### PM-ZC128.4-02 — the "F3 = activity floor" gift, FALSIFIED by forward derivation (scar)

**What.** A tempting cross-gap bridge: read the geometric spark-jitter
F3=√φ_var/(n·T_avg) as the late-time activity floor Γ_∞, making F1 and F3 one
running rate at its two ends. An INVERSION (solve the floor for T_avg) gives
T_avg=244 sw, landing inside the independently measured late-era oscillation
period 237–315 sw (OBS-ZC123-01) — a clean, seductive coincidence.

**The forward test (PWA-19 / PM-ZC128-02 guard).** Computing F3 FORWARD from
forced constants — φ_var=½−√d_s/n²=0.47294 (K7′, Part B, Derived) and
T_avg=2nK*/((n−1)ε₀)=35.5 sw (Part B, GI-tier, Derived) — gives F3=0.00242 vs
Γ_∞=0.00035, a +587% miss (≈7×). The canonical inter-event time is 35–39 sw, NOT
244; the 244 was an inversion artifact. The coincidence does not come from
structure.

**Verdict.** F3 is NOT the activity floor. F1/the-floor are OU re-randomisation
rates (R_1, wave layer); F3 is a geometric jitter (R_0, the K7′ phase variance).
The layer mismatch (R_0 vs R_1) is the structural reason the gift fails. F3 stays
OPEN in its own family, the companion of GAP-ZC128.4-01. The guard fired exactly
as designed: a numerical coincidence dissolved under a forward derivation.
Recorded in giftchase_F3_floor.py.

**Status.** Scar preserved. Failure Topology type: coincidence-by-inversion /
convention-by-data (PM-ZC128-02 lineage). A clean coincidence worth remembering,
explicitly NOT leaned on.

*v2.5 Part D filed by the ZC128.4 firing-gated-dynamics session (Shadow Council,
June 2026). No new BUG. One gap ADVANCED (GAP-ZC128.3-01 → r(t) derived as
firing-gated relaxation) + one new gap (GAP-ZC128.4-01, derive ν_fire(t);
endpoints pinned, shape open) + two preserved scars (PM-ZC128.4-01 convention
trap second diagnosis; PM-ZC128.4-02 F3-as-floor gift falsified forward,
+587%). All results machine-verified 5/5. BUG-K-COLLISION and BUG-PARTC-HG03
remain OPEN. All append-only; prior entries preserved as history.*

---

### Part E — ZC128.5 three-clocks session (this session)

#### GAP-ZC128.4-01 — CLOSED for nu_fire (firing rate is a closed delta-form); RESHAPED to the coupling law

**What.** GAP-ZC128.4-01 (Part D) asked: derive the firing-rate decay nu_fire(t).

**Closed (ZC128.5/THM-ZC128.5-01).** The firing rate is the Poisson
threshold-crossing of the mind-level threshold K*sqrt(phi) (Part B, K6, m=phi),
giving the closed delta-form
   nu_fire = sqrt(phi)/(n T_avg) = sqrt(phi)(n-1)eps0/(2 n^2 K*) = 0.004470 /sweep,
   tau_fire = 1/nu_fire = 2 n^2 K*/((n-1) eps0 sqrt(phi)) = 223.7 sw,
ZERO free parameters (forward, source-grounded; derive_nu_fire_v2.py,
giftchase_tau_fire.py). The firing-rate scale and origin are settled.

**Reshaped.** What remains is NOT nu_fire but the Gamma–nu_fire COUPLING LAW:
the decorrelation time tau_c = Gamma/sigPsi^2 must FALL (10 -> 1.17 sw) as the
population orders, the OPPOSITE direction to tau_fire (which RISES, 10 -> 224 sw).
So tau_c != tau_fire; the map between them (presumably through r) is unpinned.
=> GAP-ZC128.5-01 (below).

**Status.** CLOSED for nu_fire; RESHAPED. The dynamics' firing input is now a
closed delta-form; the coupling that builds Gamma(t) from it is the new residual.

#### GAP-ZC128.5-01 — derive the Gamma–nu_fire coupling law (OPEN; period-exact rides here)

**What.** How Gamma(t) is built from nu_fire(t) across the whole transient. The
decorrelation time tau_c falls (10->1.17 sw) while the inter-firing time
tau_fire rises (10->224 sw): two different clocks. The coupling presumably runs
through the order parameter r, but the law is not pinned. A naive guess
tau_c=(1-r^2)tau_OU gives Gamma=F1(1-r^2), which is NOT the ZC128.3 branch
K*(1-r^2)/2 (coefficients differ ~20x), so the branch law is not recovered that
way. The period-exact derivation (OBS-ZC128.5-02) rides on this same gap.

**Where.** ZC128.5 sec.7 (the reshape box); the three clocks in
FIND-ZC128.5-01. Purely R_1 (within-wave-layer: how firing clock and
decorrelation clock relate through r).

**Fix path.** Candidate: derive tau_c(r) from the OA linewidth as a function of
coherence; combine tau_fire (pacing) with the inter-branch relaxation time to
name the period exactly. Hook to ZC128.6.

**Status.** Registered, OPEN. R_1.

#### PM-ZC128.5-01 — ZC128.4's tau_c = 1/nu_fire is a three-timescale conflation (scar)

**What.** ZC128.4 wrote Gamma = sigPsi^2 * tau_c with tau_c = 1/nu_fire, and set
nu_fire = 1-p at full activity. This FUSED three distinct clocks:
   tau_OU   = 1/(1-p) = 10 sw    (OU persistence; sets F1 linewidth)
   tau_R    = T_avg   = 35.6 sw  (system relaxation, one frequency)
   tau_fire = 1/nu_fire = 224 sw (inter-firing; paces late oscillation)
The fusion was of tau_OU and tau_fire, which COINCIDE NUMERICALLY only at full
activity (where 1-p and the per-T_avg firing mean align). That is exactly why F1
read correctly there and why the conflation passed the ZC128.4 5/5 verification:
every check sat at the early, fully-active state where the three clocks agree.

**Why NOT a sign error.** Gamma=sigPsi^2/nu_fire would give the wrong late sign,
but the root cause is that "nu_fire" in that relation was secretly tau_OU^{-1}
(a constant), not the running firing rate.

**Why NOT a two-view duality.** (An external reviewer suggested the inverse and
direct forms are two valid representations meeting at a boundary.) They meet ONLY
at nu_fire=1-p and diverge in opposite directions away from it; a genuine duality
would need a regime where Gamma RISES as nu_fire falls (more disorder as activity
dies), which contradicts r->0.997. No such regime exists. One correct early
value + one mislabelled clock, not a duality.

**What survives.** ZC128.4's headline results (F1=Gamma early, branch as
adiabatic fixed point, self-termination at 0.997, the -0.905 anomaly) are
evaluated at/near full activity and are UNTOUCHED. Only the interpretation of
tau_c as 1/nu_fire is withdrawn, replaced by the three-clock separation
(FIND-ZC128.5-01). ZC128.4 is NOT edited; this is its scar, preserved.

**Status.** Scar preserved. Failure Topology type: timescale conflation (kin to
PWA-14 wrong-quantity; PM-ZC126-01 single-node-vs-collective-rate lineage).

#### OBS-ZC128.5-02 / OBS-ZC128.5-03 — pacing + Genesis bridge (recorded)

**OBS-ZC128.5-02.** tau_fire ~ 224 sw PACES the late-era oscillation (band
237-315 sw, ratio 0.81 to centre) — the second quantity mu could not supply
(OBS-ZC127-01). This is the disciplined FORWARD return of the coincidence
PM-ZC128.4-02 rejected: there T_avg=244 came from inverting the floor; here
tau_fire=224 comes from forward delta-arithmetic, admissible at OBS. NOT claimed
to EQUAL the period (period folds in tau_fire AND branch-relaxation).

**OBS-ZC128.5-03.** nu_fire is gated by the mind/3D crystallisation threshold
K*sqrt(phi) (K6) — the same threshold that locks d_s to 3. The wave-layer clock
is gated by a Genesis-layer threshold. Sharpens the GAP-GA03 lead (Genesis
sec.18.4d) but held at OBS under over-weld ban (DEF-RN06; PWA-19): a shared
threshold is not a derivation that nu_fire(t) IS w_cycle.

*v2.6 Part E filed by the ZC128.5 three-clocks session (Shadow Council, June
2026). No new BUG. One gap CLOSED-for-nu_fire + RESHAPED (GAP-ZC128.4-01) + one
new gap (GAP-ZC128.5-01, the Gamma–nu_fire coupling law; period-exact rides
here) + one preserved scar (PM-ZC128.5-01 three-timescale conflation; ZC128.4
not edited) + two OBS (pacing, Genesis bridge). nu_fire is a closed delta-form,
zero free parameters. BUG-K-COLLISION and BUG-PARTC-HG03 remain OPEN. All
append-only; prior entries preserved as history.*

---
---

# ═══════════════════════════════════════════════════════
# NOT-RESULT REGISTER  (mapped boundaries — NOT bugs)
# ═══════════════════════════════════════════════════════

**Why this section is separate.** A *bug* is a defect to be fixed. A *NOT-result*
is a frontier that was probed and ruled out — a mapped boundary of the
framework, kept so no future session re-runs a spent search. They are different
species and are filed in different sections of this one book on purpose. A
NOT-result opens/closes no GAP, promotes/retracts no atomic unit, and is not a
paper.

Merged here (v2.8) from the standalone CRF_NotResult_Note_Mixing_v1 so the
bug and not-result records live together and are not lost between sessions.


**Purpose.** Record a frontier that was **probed and ruled out** so no future
session re-runs the same spent search. This is a *NOT-result* in the ZC104/ZC105
tradition: the value of the entry is that it maps a **boundary** of the framework
honestly — what CRF's current structure does *not* reach — and names the exact
routes already tested, with their forward deviations, so the negative is
reproducible rather than re-discovered.

**Scope.** This note does not open or close any GAP, does not promote or retract
any atomic unit, and is not a paper. It is a research-register entry. The
mixing/CP off-diagonal remains, after this probe, exactly as the Standard Model
has it: free parameters CRF does not currently derive.

---

## NOT-ZC107-01 — CKM mixing is not reproduced by the ℤ₁₅ additive/multiplicative structure (forward, zero-parameter)

**Question probed.** After the ZC94–106 mass-sector arc closed (masses and
couplings = the *diagonal*), the natural next frontier was the *off-diagonal*:
the CKM mixing matrix, whose entries are pure free parameters in the SM
(measured, never derived) and which the CRF corpus had never reached for. The
specific, well-typed hypothesis: since CRF already carries **two bases on the
same ℤ₁₅** — mass eigenstates = additive-subgroup occupation (ZC16 / THM-GEN-01),
interaction structure = multiplicative units U(15) (ZC101 / Operation–Group Law)
— a mixing matrix is the *overlap* of those two bases, and the Cabibbo parameter
λ ≈ 0.225 should fall out forward.

**Kill condition (set in advance).** A candidate must reproduce a CKM quantity
**forward**, under fixed constants only (d_s = 3, n_m = 5, |ℤ₁₅| = 15,
φ(15) = 8), with **zero freed parameters** and **only structural primitives** in
numerators and denominators. A single near-hit clears nothing: E4 requires a
**second, independent** mixing quantity to land under the *same* logic before the
status rises above OBS.

**Result: clean NEGATIVE, triangulated across three independent routes.**

| Route | Object tested | Result | Forward deviation |
|---|---|---|---|
| **1. Principled basis overlap** | ⟨additive subgroup \| multiplicative units⟩ | **exactly orthogonal** | 90° (maximal), not 13° |
| **2. Ladder language** | λ = log₁₅(5/3); A = log₁₅5; V_cb = Aλ² | fails forward | λ **−16%**, A **−28%**, V_cb **−48%** |
| **3. Single-number near-hits** | 8/35, 3/13, 1/√20, (n_m−1)/(…) | fail E4 + non-primitive denominators | reject (see below) |

**Route 1 — why the overlap is forced to 90°.** The additive subgroups
{0,5,10} (order 3) and {0,3,6,9,12} (order 5) consist of elements that *share a
factor with 15*; the multiplicative units {1,2,4,7,8,11,13,14} consist of
elements that *by definition share no factor with 15*. Their supports are
disjoint, so the indicator-vector overlap is **identically zero** — not a
near-miss but a structural orthogonality. The naive "mass-basis vs
interaction-basis" picture therefore predicts *maximal* mixing (90°), the
opposite of the small Cabibbo angle. The Fourier-mode version (additive
character k vs the unit-set) gives cosines {0.091, 0.183, 0.365}; the nearest
structural angle is ~21.4°, still not 13.0°.

**Route 2 — the ladder candidates.** The cleanest forward forms in the ZC16/ZC82
ladder alphabet (log₁₅ of structural integers) were tested. The only exact and
corpus-native identity that emerged is **log₁₅3 + log₁₅5 = 1** (since 3×5 = 15) —
true, but it is merely the statement that the two generation subgroups' KL-cost
fractions partition the total ℤ₁₅ cost, and it maps to *no* CKM quantity. The
derived CKM forms (λ = log₁₅(5/3), A = log₁₅5, V_cb = Aλ²) miss by −16%, −28%,
−48% respectively. The Wolfenstein hierarchy V_cb = Aλ² cannot match both λ and
V_cb without the SM's free "A" — which CRF does not derive here.

**Route 3 — single-number near-hits, all rejected.** Several ratios land within
~2% of 0.225 (8/35 at +1.6%; 3/13 at +2.6%; 1/√20 at −0.6%). All fail the kill
condition for one or both of:
- **Non-primitive denominators.** 8/35 needs 35 = 5×7, and **7 is not a CRF
  primitive** — the denominator is reverse-fitted. (3/13 with 13 = N−(d_s−1) is
  more defensible, but still fails the next test.)
- **No second quantity.** A parameter-free power law λ² overshoots V_cb by
  +27–30%, λ³ overshoots V_ub by +200%+. A single number near 0.225 carries no
  CKM structure; it is the PM-ZC104-01 pattern (a freed/fitted quantity landing
  near a round number).

**Status.** NEGATIVE, registered. The mixing/CP off-diagonal is **not** reached
by current ℤ₁₅ structure. Three independent forward routes fail. This maps a
real boundary of the framework; it is not a defect in any existing result.

**What would re-open it (a genuinely new structural input, not a re-run).**
- A forward-predictive mixing object that survives the E4 second-quantity test —
  i.e. one structural form that gives λ *and* a second CKM entry under fixed
  constants. None is in hand.
- A mechanism for the within-sector **half-difference** residual
  (½(δ₂−δ₁) = 1.046 up, 0.490 down) — the one live, unexplained object the mass
  arc left (flagged in ZC104 as "the actual residual"). If that residual has
  structure, it might bear on the off-diagonal; untested.
- The CP phase γ as the *non-commutativity* of the additive and multiplicative
  group operations on ℤ₁₅ — a horizon, entirely unverified, listed only so the
  thread is not lost.

---

## Registered scar — PM-PROBE-A-CONTAM-01 (this session)

**What happened.** During Route 2, an early probe-script line for the Wolfenstein
A check was written as `log(5)/log(15)/0.594*0.826` — a half-finished placeholder
that **divides by 0.594 and multiplies by 0.826**, forcing its own output to
≈ 0.826. Its result (0.8264, "+0.1%") was briefly misread as a structural hit for
A. The honest value is log₁₅5 = 0.594, which is **−28%** from A_obs = 0.826. The
"gift" was an arithmetic artifact in the probe code, retracted on recomputation.

**How it was caught.** The next probe (Route 2 proper) recomputed A honestly and
contradicted the first. The contradiction surfaced the bug — which is exactly why
E4 demands a *second* quantity: it forces a recomputation that exposes a
contaminated first read.

**Pattern type.** Extraction artifact, one layer earlier than usual — not the
*data* fitted to a target, but the *probe formula itself* rigged to a target.
Recurrence of the PWA-14 / PM-ZC99-EXTRACT-01 family ("verify the quantity the
code actually computes before reading its output as a finding").

**Lesson — PWA reinforcement.** A forced-value placeholder in probe code is the
same hazard as a freed parameter, one step upstream. **Audit the formula, not
just the output.** Before reading any probe number as a finding, confirm the
expression computes what it claims — especially any line containing a literal
multiplier or divisor that coincides with the target value.

---

## Cross-cutting note (method, not physics)

This frontier-scan reaffirmed three standing disciplines in one session:
external-tool outputs (GPT framing, NotebookLM recall) were **verified before
acceptance** and each was found to over-reach — GPT compressed "per-sector" to
"quantum number" (failed the one-parameter fit); a full-corpus tool offered a
Weinberg≈Cabibbo numerical hook that turns out to compare a sine-*squared* to a
plain sine (28.8° vs 13.0° as angles — not close), and a slope-difference lead
that fails forward (δ₁ ratio 0.101, not 0.225). The defense in every case was the
same: **compute the like-for-like quantity, hold the kill condition, require E4.**
The negative is the result, and a clean negative that maps a boundary is itself a
gift.

---

## v2.9 update (June 2026): the ZC130 v2.3 + ZC131 + ZC132 mixed-state-certifier session

This session closed the quantum-entanglement composition arc. Detailed records below; scars preserved, nothing overwritten.

### GAP-ZC114-01(ii) — sector entanglement test: CLOSED (DER)

The four-leg sector-entanglement question is now complete on the δ-forced cut ℂ³⊗ℂ⁵:
- **pure-state certifier** — ZC129 (THM-ZC129-01, cross-cut residual ℛ).
- **existence** — ZC130 (THM-ZC130-01, sector-entangled states exist for p>1/6).
- **population** — ZC116 (THM-ZC116-01, no registered process leaves product form).
- **mixed-state certifier** — ZC131 (THM-ZC131-01, negativity; provenance via the cut).

All four legs DER or stronger. GAP-PROBE-C-01 registered as Partially Closed (composition object now carries a δ-native certifier).

### GAP-ZC131-01 — PPT/bound edge: CLOSED by reframe

ZC131 left negativity *necessary-only* outside the NPT region (a bound/PPT-entangled state would escape it). ZC132 closes this not by finding/excluding bound states but by **reframe**:
- **LEM-ZC132-01 (Exact)** — registered inventory closure is product-form by the group-theoretic identity (U₃⊗U₅)(V₃⊗V₅)=(U₃V₃)⊗(U₅V₅). Strengthens THM-ZC116-01.
- **THM-ZC132-01 (DER)** — δ-reachable set is separable (negativity ~1e-16, pure + mixed, 4 cuts E4).
- **THM-ZC132-02 (DER)** — certifier complete on the reachable set, **by inclusion** (no entanglement, NPT or PPT, exists there to be missed).
- **NOT-ZC132-01 (mapped boundary)** — the bound region is geometrically possible (3×5 outside the Horodecki PPT=separable zone {2×2,2×3}) but **unreachable**: "the space, not the inventory." No witness construction borrowed (would breach GAP-ZC116-01(a)).

### THM-ZC116-01 — STRENGTHENED (sampled → exact)

The sector no-go was previously evidenced on 2000 random sequences (inventory-conditional, sampled). LEM-ZC132-01 upgrades it to a closed group-theoretic identity: *every* registered word, not just sampled ones, is product-form. The "every registered" quantifier remains the honest boundary (GAP-ZC116-01(a)).

### ERR-ZC130-02 — mislabel of a discharged gap (scar; fixed in ZC130 v2.3)

ZC130 v2–v2.2 R-Layer note cited the forward edge as routing through "the standing GAP-ZC113-01(i) (local tomography, A-comp3)." That item was **discharged at ZC116** (THM-ZC116-02, Formal given (P1)–(P2)); it is not standing. The true standing residual is **GAP-ZC116-01(a)** (inventory completeness). Corrected inline in ZC130 v2.3 with ERR note; scar kept. **Pattern:** spiral re-import of a closed label (PWA-22) — the work returned to the composition line from a new face and carried the old, since-discharged label. ZC131/THM-ZC131-01 in fact discharges exactly this edge for the negativity certifier.

### PM-ZC131-01 — provenance located one layer too low (scar)

The Council's opening Phase-2 hypothesis was that a δ-native certifier required a δ-native partial transpose, grounded on the ℤ₅ regular representation (Good-Thomas lineage); K2 was posed as a test on the PT *basis*. The machine refuted the premise: negativity is **basis-invariant** (LEM-ZC131-01, spectral). Provenance was never in the basis — it is the tensor **cut** (THM-ZC114-01, Exact). **Pattern:** sector/provenance assignment located one layer below where it lives; corrected by relocation (kin to the ZC131 K2 resolution). The guard built against a basis false-negative (Good-Thomas scar, PWA-14) instead *revealed* the invariance that makes the false-negative impossible (FIND-ZC131-01).

### GAP-ZC131-02 — physical meaning of the partial transpose (OPEN, horizon)

In the ℤ₅ regular representation, transposition is complex conjugation on the multiplicative characters — a candidate **time-reversal of the sector-5 phase clock**. Registered as a horizon, not claimed; the natural next handle on the physical meaning of negativity, and the only place a future contact with the CP/mixing line (NOT-ZC107-01) could begin.

### GAP-ZC132-01 — is the PPT-entangled region on 3⊗5 non-empty? (OPEN, handed to literature)

Whether bound entanglement actually occupies the geometrically-permitted region on ℂ³⊗ℂ⁵ is a pure Hilbert-geometry question. Deciding it requires an entanglement witness with no δ-home; closing it inside CRF would breach the δ-native discipline. **Deliberately left to the literature** — its answer does not affect CRF physics, since the reachable set is separable regardless (THM-ZC132-01).

### HORIZON-ZC131-A — cycle action–angle ↔ certifier phase (noted, NOT entered)

The limit cycle's action–angle structure (J_barami = μ/2, THM-ZC125-01; angle θ_cyc) carries a phase; entanglement/negativity is also a phase quantity (r_jk, ZC107). Whether θ_cyc bears on the phase the certifier reads is a horizon. **Held under the over-weld ban (DEF-RN06); CONJ-ZC125-01 remains Candidate.** Not entered. Cross-domain confirmation *was* used at OBS level: τ_fire (population clock) is the same clock that paces the Part O limit cycle (ZC128.5) — the same fact (registered dynamics product-form) seen from two faces, not a causal bridge.

### Reproducibility artifact

`CRF_ZC131_132_Verification_v1.py` (numpy-only, fixed seed, self-checking) reproduces every machine result in ZC131/ZC132: T1 basis-invariance, T2 onset law (8 cuts), T3/T4 product-form closure, T5/T7 reachable-separable (E4), T6 Horodecki-zone fact. Prints `ALL CHECKS PASS`.

---

*(NOT-Result Register continues below.)*

---

## NOT-ZC132-01 — the bound-entanglement region on ℂ³⊗ℂ⁵ is geometrically possible but δ-unreachable ("the space, not the inventory")

**Question probed.** Does the negativity certifier's necessary-only gap (GAP-ZC131-01) endanger any CRF physics on the δ-forced cut? I.e. can a bound (PPT-entangled) state, invisible to negativity, be reached by registered dynamics?

**Kill conditions (set in advance).** (K1) any bound state claimed must be δ-forced, not a borrowed Horodecki/UPB construction; (K5) any entanglement found must be registered, not merely a Hilbert-space possibility; (K6) closure proven group-theoretically, not sampled; (K3) E4 across cuts; (K4) no population (τ_fire) overreach beyond ZC116.

**Result: two facts hold simultaneously, and must not be conflated.**

| Fact | Statement | Source |
|---|---|---|
| **The space permits it** | 3×5 lies *outside* the Horodecki PPT=separable zone (exactly {2×2, 2×3}); bound entanglement is geometrically possible | dimension fact (Horodecki/Størmer–Woronowicz) |
| **The inventory excludes it** | the δ-reachable set is separable (negativity ~1e-16, pure+mixed, 4 cuts); no entangled state of any type is ever reached | THM-ZC132-01 (LEM-ZC132-01 closure) |

**Why this is a positive result.** The gap is closed *without borrowing a witness*. Had we tried to prove the bound region empty, we would have imported a construction with no δ-home — answering a question about the space while breaching GAP-ZC116-01(a). Instead the certifier is complete exactly where completeness is a CRF question (the reachable set, THM-ZC132-02), and the residual "is the bound region empty?" is named honestly (GAP-ZC132-01) and handed to the literature.

**Pattern type.** Mapped boundary — "the space, not the inventory." Kin to the largeness≠mass-ness boundary (ZC130 OBS-ZC130-02) and to ZC116's own inventory-completeness edge (GAP-ZC116-01(a)): a real edge of the framework, stated, not a defect.

**Status.** Registered as a mapped boundary. Closes GAP-ZC131-01 by reframe; opens GAP-ZC132-01 (pure geometry). Promotes/retracts no atomic unit outside the ZC131/ZC132 registry.

---

## PM-REGISTER-01 (Severity: process-scar — register-internal ghost reference in an OPEN tally)

**What.** The v2.12 footer line, listing which bugs "remain OPEN," appended a
third symbol that does not exist: **BUG-PoD-relabel**. Original wording preserved:
> "...BUG-K-COLLISION + BUG-NSTAR-COLLISION + BUG-PoD-relabel remain OPEN."

**The defect.** `BUG-PoD-relabel` has **no entry** in this register and **no
occurrence anywhere in the corpus** (grep across /mnt/project: a single hit, that
footer line itself). No session note opens it; "PoD" (Pattern/Powerset of
Distinction) is never tied to a relabel hazard. The same v2.12 line states
**"No new BUG"** — so the addition contradicts its own sentence. The preceding
v2.11 line lists the true OPEN set as exactly two: BUG-K-COLLISION +
BUG-NSTAR-COLLISION.

**Diagnosis.** A **ghost reference**, not a lost entry: a bug name typed into the
OPEN tally that was never opened anywhere. Distinct in species from the T_5 catch
(BUG-PARTC-HG03), which was a *real* defect under-counted in the register — here
there is no underlying defect at all, only a phantom name in a count.

**Why it matters.** A register that names bugs it does not contain cannot be
trusted for "how many remain OPEN." Every downstream tally inherits the error.
This is the governance-integrity sibling of the provenance discipline that caught
T_5: verify the *tally* against the *entries*, not only the entries against their
values.

**Catch.** Ougit-track anomaly scan during the post-ZC132 bug-priority review:
the OPEN list grew from 2 (v2.11) to 3 (v2.12) inside a session marked "No new
BUG"; grep confirmed the third name is an orphan.

**Fix path (applied).** v2.12 footer OPEN list corrected to its true membership
(BUG-K-COLLISION + BUG-NSTAR-COLLISION), with an inline bracketed note pointing
here. Original ghost wording preserved in this scar. Head line advanced to v2.13.
No bug entry created or deleted (there was nothing to delete — the name never
had a body).

**Status:** **RESOLVED (June 2026).** Lesson: an OPEN tally is itself a claim with
provenance; a name in it must resolve to an entry. If you cannot grep it to a
body, it is a ghost — strike it from the count, preserve it as a scar, never
silently. (Companion cosmetic note, not fixed here: the v2.12 update line is
placed *above* the v2.11 line in file order — a chronological inversion; both are
June 2026 so no content conflict. Left as-is to avoid disturbing append-only
history; flagged for a future cosmetic pass.)

---

## BUG-OVERREAD (Severity: MED — reading-frame defect, **registered** by ZC135)

**What.** A self-framing reading defect: pick *one* factorisation of a number, conclude a property of the number *as if forced*, and thereby close off other consistent readings. The instance: 21 was read as 3×7, "7=(n−1) Clifford factor," and declared to have no ℤ₁₅ home — while its partition-neighbours 15 and 36 were read as pair-counts. Reading all three the same way (15=C(6,2), 21=C(6,2)+6, 36=C(8,2)+8) imports no 7; 21 has a ℤ₁₅ home (the 6 non-units). The bug was in the reading frame, not in any derivation.

**Where.** NOT-GIFT03-01 (this register); the GIFT-03 DER-attempt session (v2.12); any prose that treats "21 re-imports 7" as a property of 21 rather than of the chosen factorisation.

**Diagnosis.** A factorisation is a *choice of lens*, not a property. The discriminator (PWA-14, verify-the-quantity): read every term of a sum in the *same* language before attributing a property to one term. 15 and 36 were pair-counts; 21 should have been too. Reading it as 3×7 in isolation manufactured the "Clifford-only" appearance.

**Status.** Registered (mapped reading-defect). Resolves the *reason* in NOT-GIFT03-01 (superseded — see v2.17 head), not the boundary's preservation: NOT-GIFT03-01 text kept verbatim as scar. Companion to PM-GIFT03-01 (which scarred the *opposite* over-reach, "21 belongs exclusively to Clifford"); together they fence both exclusivity errors — 21 has two faces, neither exclusive.

---

## PM-CLIFFORD-OUTSIDER-01 (scar — ontology smuggled by a habitual verb)

**What.** The register's recurring verb "re-import / borrow the Clifford factor 7" presupposes Clifford is an *external* domain that ℤ₁₅ must draw on. The genealogy denies this. **δ → n=2^{d_s} → Cl(3,0) is the foundational line, present since CRF v1** (Part B: "n=8 CRF Modes = Basis of Cl(3,0) … follows from n=2^{d_s}=8, not assumed"; grades 1,3,3,1 sum to n=8). ℤ₁₅ is the *later* Phase-2 arithmetic sector (Noether workstream; rigour at ZC101–102). Clifford is not a creditor to ℤ₁₅; both are emergent sectors of the same δ.

**Lesson.** Do not let a register's habitual verb ("import," "borrow") smuggle in an ontology ("outsider") the genealogy refutes. When two CRF structures share a value, the question is never "which one lends to which" but "what δ-event do both descend from." Here: both descend from one crystallisation-voting event (n=2^{d_s} ties n=8 to d_s=3; matter+space co-emerge — Part B / CRF ThreePhase v2).

**Status.** Scar. No entry overwritten; "import" wording in prior entries left verbatim (append-only) with this scar as the standing correction.

---

## PM-NBLM-02 (scar — NotebookLM synthesis, value-match-weld species #9)

**What.** In assembling the Clifford-first genealogy, NotebookLM produced correct connectors (Clifford foundational; ℤ₁₅ later; K35 the 72-bridge; N_crit≈74 / N^*_node≈503 stable — all source-verified) but **two synthesis claims failed source-check**: (1) it called ℤ₁₅ a "quantitative cage" — contradicted by ZC136 (ℤ₁₅'s 2+4 split is *forced/emergent* from d_s,n_m, not imposed after); (2) it welded the Clifford **dimension** grading (1,3,3,1)=8 with the grade-**complexity** grading (21,36,15)=72 as if one grading — Part B keeps them distinct.

**Lesson (repeat of scar #9, external-tool instance).** External-tool synthesis is a strong connector-finder and a weak which-grading / which-ontology discriminator. Verify every load-bearing claim against source .tex (PWA-4). Adopt only the source-checked genealogy: voting root; two gradings kept distinct; ℤ₁₅ emergent-not-cage.

**Status.** Scar. Kin to the prior NotebookLM φ/e/π weld-caution (GIFT-BUGFIX lineage) and to PM-NSTAR-02 (self-induced value-match weld). The connectors NotebookLM found are kept; its two over-welds are struck.

---

## BUG-COUNCIL-PARTF (Severity: HIGH → **RESOLVED (v2.19)** — persona/narration voice mistakenly written into paper text, found by the ZC137–140 batch re-scan, scrubbed by the author)

**สาเหตุ (โดยสรุป).** AI เผลอเขียนน้ำเสียงบรรยายกระบวนการคิดของตัวเอง (ชื่อ persona, คำว่า "council session," "Council Manager") ปนลงในเนื้อ paper โดยตรง แทนที่จะเขียนด้วยน้ำเสียง CRF ตามปกติ — เกิดขึ้นในไฟล์ `CRF_Complete_v17_16_Part_F.tex`.

**Where (source-first inventory, line numbers in v17.16 Part F).** Two species:
- **(A) Narration/persona-voice sites — 8 sites** (rewritten in plain CRF voice; no content lost):
  - L1131 — `\subsection{Inherited Items from Shadow Council Audit}` (section heading)
  - L3228 — `\begin{keybox}[title={The decisive distinction (council distillation)}]`
  - L3348 — "This is the formal expression of the council's distillation"
  - L3417 — "In the council session of 1 May 2026, the practical structure of…"
  - L3498 — "The Council Manager (CRF AI) is, in some structural sense, an agentive observer" (persona/tool reference — most exposed)
  - L3500 — "The three Type-3 risks identified in the Council session…"
  - L3802 — "Council session 1 May 2026 distillation of Luang Por…"
  - L4443 — "The Phase-4 Observer record (Shadow Council session) provides…"
- **(B) Citation-handle sites — 9 sites** (renamed, not deleted — they carry real Dhamma-source content and a real attribution): "Phase-4 Observer record" used as a source attribution for the Buddha / Luang Por Ruesi Ling Dam at L3979, L4028, L4409, L4758, L5704, L5753, L5951, L6056, L6136.
- **NOT part of this bug (unrelated, left untouched):** "attractor" at L602 ("SO(3) attractor in the Φ-field") and L5734 — ordinary CRF physics vocabulary.

**Fix applied.** Species (A) sites rewritten in plain CRF voice — e.g. L1131 `Inherited Items from Shadow Council Audit` → `Inherited Audit Items (pre-integration)`; L3228 keybox title drops the parenthetical; L3498 restated as "An agentive observer over the framework's development can fail on a Type-3 basis where a protocol-driven check cannot" (the point survives without the persona); session-date phrasings dropped, claim kept. Species (B) sites renamed to a CRF-native source label — **"the contemplative-source record (the Buddha; Luang Por Ruesi Ling Dam)"** at first use, then "the contemplative-source record" thereafter — applied uniformly across all 9 sites.

**Status. RESOLVED (v2.19).** Scrubbed by the author in place, same filename, no rename. Re-checked with a 3-pass 0/0/0/0 compile. **OPEN bugs after this resolution: none.**

---

## PM-ZC137-01 (scar — value-match weld, scar-9 species; rep-echo retracted)

**What.** GAP-ZC136-01 had floated a conjecture that the six non-units' coset spread 2+1+1+1+1 ("1+4") echoes an n_m=5 representation. ZC137 derives the spread exactly as a Chinese-Remainder axis geometry — the generic (p−1)-block ⊔ (q−1)-singletons for any ℤ_p×ℤ_q — so the "1+4" is forced by CRT, not by any n_m rep. The rep-echo resemblance is a value-match weld (scar #9 species): a structural identity read into a numerical coincidence.

**Lesson / Status.** Scar; the rep-echo conjecture is RETRACTED, text preserved (v1-preservation). The 1+4 is CRT axis geometry (THM/COR-ZC137-01); resemblance is not identity (NOT-ZC137-01). GAP-ZC136-01 is CLOSED by this derivation. Kin to PM-NSTAR-02 (resemblance-as-identity, self-caught).

---

## PM-ZC138-01 (scar — functional-two-faces over-read)

**What.** On the form-consistency curve S(d_s)=n(n+1), an over-read assigned ontology to its two analytic features: "asymptote = space-face, pole = matter-face." The curve is one object; its asymptote and pole are two features of one function, not two CRF faces. The two-faces reading was retracted.

**Lesson / Status.** Scar, retracted, text preserved. The legitimate residue is FIND-ZC138-01 (OBS, over-weld ban): the smooth/singular *asymmetry* of the two parts is a "special-layer" lead, held at OBS — not promoted to a face identity. NOT-ZC138-01 fences the mind-layer reading; GIFT-03 not promoted. Same family as PM-ZC137-01 (reading structure into a single object's features).

---

## PM-ZC139-01 (scar — T-canonical-only reading taken as general; near-weld caught at ℤ_21/ℤ_35)

**What.** The decomposition 21 = 7 + 8 + 6 at ℤ₁₅ invites the reading "21 = (n−1) + n + 6" with within-face = n−1 = 7. This is T-canonical *only*: the within-face count is C(q−1,2)+C(p−1,2), which equals n−1 just at the ℤ₁₅ cut. Forward tests at ℤ_21 and ℤ_35 break the (n−1) generalisation — a near value-match weld, caught before promotion.

**Lesson / Status.** Scar; the general law is THM-ZC139-01 (face-bond decomposition), and the cross-face term is the exact identity (p−1)(q−1)=φ(pq) (THM-ZC139-02). The "within = n−1" reading is kept as a T-canonical special case, scarred so it is never re-generalised. Discriminator: PWA-14 (verify the exact quantity the theorem runs on) + test at a second ℤ_pq before reading any term as a CRF constant. GAP-ZC135-adv PARTIALLY CLOSED (face-count closed; element map open).

---

## PM-ZC140-SCOPE-01 (scar — mis-scoped embedding target; killed)

**What.** The realignment study originally targeted the V1 tensor embedding as a PPT-entangled test family. The V1 embedding is in fact NPT (negative partial transpose), not PPT — so the claimed PPT target was mis-scoped. The correct transparent family is the V2 embedding (THM-ZC140-01).

**Lesson / Status.** Scar, killed. Discriminator: compute the partial transpose spectrum of the embedding *before* labelling it PPT/NPT. The corrected result (V2 exactly transparent to R; Horodecki PPT family detected by standard R — COR-ZC140-01) stands.

---

## PM-ZC140-CRIT-01 (scar — false-positive criterion; killed)

**What.** A modified criterion R_CRF = R∘(P⊗Pᵀ) (composing realignment with the CRT permutation P) was trialled. It fires on pure *product* states (max 2.954) — i.e. it reports entanglement where there is none, a false-positive separability criterion. Struck.

**Lesson / Status.** Scar, killed. A valid entanglement criterion must return ≤ threshold on every product state by construction; test against the product-state set *first*. The pillar THM-ZC114-01 (CRT permutation P) is unaffected and remains in use for its proper purpose. GAP-ZC140-01 (completeness of R on all PPT-entangled states on ℂ³⊗ℂ⁵) is opened, OPEN.

---

## NOT-GIFT03-01 — 21 is irreducible within the current ℤ₁₅–Totient program and presently remains Clifford-native (the 72-partition is bi-domain)

**Question probed.** Can the three-wall convergence GIFT-03 (HG03/LEM46/Z301 at S(3)=72) be promoted past HYP to DER? DER (in this arc) requires a *second independent domain* to derive the same quantity — so the question is whether 72=n(n+1), or its partition 21+36+15, has a home outside the Clifford grade-complexity object S(d_s).

**Kill conditions (set in advance, before any ℤ₁₅-side numbers examined).** (DER-CLOSE) 72 derives from the ℤ₁₅/CRT/totient domain by a mechanism not invoking S(d_s) → second domain → promote HYP→DER. (DER-SPIRAL) the ℤ₁₅ "derivation" re-uses |ℤ₁₅|=d_s·n_m=15 only because 15 already appears as the T_5 grade-term → same object masked → stays HYP, record as a further face.

**Result: the partition splits by domain; two terms cross over, one does not.**

| Term | Independent home? | Source |
|---|---|---|
| **T_5 = 15** | yes — \|ℤ₁₅\| = d_s·n_m; native totient/CRT | THM-Z301; Part F |
| **T_8 = 36** | yes — order-φ(15)=8 object (T_8 = 8·9/2) | totient ladder φ(15)=8=n |
| **T_6 = 21** | **no** — no ℤ₁₅ subgroup/totient of size 6 or 21; subgroup orders {1,3,5,15}, U(15) orders {1,2,4,8}. Closing the partition re-imports the Clifford factor (n−1)=7 | FormStructure (n−k)\|_{k=1} |

DER-SPIRAL fired (twice): R3 [φ(15)·(φ(15)+1)=8·9=72 reproduces n(n+1) only because φ(15)=8=n — n masked as a totient]; and the T_6=21 closure [needs the Clifford 7]. DER-CLOSE did not fire — no mechanism derived the *full* 72 partition without the Clifford import.

**The boundary (stated at tested scope only — see PM-GIFT03-01).**
> *"21 is irreducible within the current ℤ₁₅–Totient program and presently remains Clifford-native."*

This is **not** "21 belongs exclusively to Clifford" (an E4 over-reach corrected in PM-GIFT03-01): representation theory, lattice theory, group extensions, combinatorics were not tested, and 21=C(7,2)=3·7 may have natural homes there.

**Why this is a positive result.** The arc did not fail to prove something — it *mapped the true reach of each domain*. The bi-domain split 72 = {15,36}_ℤ₁₅ ⊕ {21}_Clifford is a named edge: the same structure (S(3)=72) appears in two mathematical languages, with one term irreducibly Clifford under current tools. Possible deeper reading (sharpest lead, held OBS under over-weld ban, GIFT-BUGFIX-05 in the Scattered Knowledge Note): this may be a concrete arithmetic instance of the conjugate-faces structure (mass-charge↔barami), i.e. a CRF dual mathematical ontology. Pre-committed for a future second instance: **DUAL-CLOSE** (another CRF quantity splits {totient-native}⊕{Clifford-native} irreducibly → pattern, OBS→HYP) / **DUAL-SPIRAL** (the second instance is only 72 re-viewed → same face, stays OBS).

**Pattern type.** Mapped boundary — "two languages for one structure." Kin to NOT-ZC132-01 ("the space, not the inventory") and the largeness≠mass-ness boundary (OBS-ZC130-02): a real edge of the framework, stated, not a defect. Companion external-source caution (15-triangle weld-species) and the doubled-triangle face (72=2·T_8) are logged in the Scattered Knowledge Note, not here (gifts/cautions, different species from a mapped boundary).

**Status.** Registered as a mapped boundary. GIFT-03 stays HYP. Promotes/retracts no atomic unit; the related GAPs (none newly opened) are unaffected.

---

*CRF Bug & Hazard Register v2.17 — the ZC134–136 arc merged June 2026 (BUG-OVERREAD + PM-CLIFFORD-OUTSIDER-01 + PM-NBLM-02 added; NOT-GIFT03-01 central reason superseded by ZC135 but text preserved; GIFT-03 stays HYP for the corrected stronger reason — 15/21/36 are one ℤ₁₅-pairing object, Clifford and ℤ₁₅ co-emerge from one voting event, so a true second domain must lie outside the crystallisation-voting branch; ZC134/135/136 registered, deferred to Part P). Prior: v2.12 GIFT-03 DER-attempt (NOT-GIFT03-01 + PM-GIFT03-01). Scars and NOT-results preserved in their own species; nothing overwritten; append-only.*

*CRF Bug & Hazard Register v2.18 — the ZC137–140 arc merged June 2026. Four standalone papers registered (deferred to Part P): ZC137 (1+4 coset spread derived as CRT axis — GAP-ZC136-01 CLOSED, rep-echo retracted PM-ZC137-01), ZC138 (a fourth d_s=3 selection wall — PM-ZC138-01 over-read retracted), ZC139 (CRT face-bond decomposition; cross-face=(p−1)(q−1)=φ(pq) exact; GAP-ZC135-adv PARTIALLY CLOSED; PM-ZC139-01 near-weld scarred at ℤ_21/ℤ_35), ZC140 (V2-transparency realignment; GAP-ZC140-01 opened, GAP-ZC132-01 partially addressed; two killed scars PM-ZC140-SCOPE-01/-CRIT-01; closes the ZC133→ZC140 PPT renumber). 24 atomic units added. **One NEW BUG: BUG-COUNCIL-PARTF (HIGH, OPEN)** — persona/session-narration text mistakenly written into the Part F body (8 sites + 9 citation-handle sites; "attractor" is unrelated CRF physics vocabulary); scrub plan registered, scrub itself deferred to a Part-F-version bump; flagged to the user on discovery. **One OBS lead: OBS-GOV-01** — the destroy/generate split of the active LeadNote re-appears at governance level (every THM closes a count; every new GAP is generative-side); kill-conditions GOV-SPLIT-CLOSE / GOV-SPLIT-SPIRAL pre-committed; logged to the Scattered-Knowledge Note, not load-bearing. Scars and NOT-results preserved in their own species; nothing overwritten; append-only. **OPEN bugs now: BUG-COUNCIL-PARTF only.** (Open leads: HYP-ZC133-01, GAP-ZC134-01, GAP-ZC135-01, GAP-ZC140-01, OBS-GOV-01.)*

*CRF Bug & Hazard Register v2.19 — scope correction + the ZC141–145 arc, June 2026. **Scope correction (structural):** the v2.17/v2.18 entries had imported full arc content (atomic units, abstracts, gap-topology) that does not belong in a Bug & Hazard Register; this book records only problems and their fixes, which is why the 130+ ordinary papers before ZC134 were never entered here. The arc content for ZC134–145 now lives in its proper home, **Index v17.24** (zcbox blocks + Master Open Gaps Registry); the v2.17/v2.18 entries are rewritten to defects-only, with every error-scar and bug retaining its full body entry (nothing overwritten). **ZC141–145 defects recorded:** PM-ZC141-01/-02 + PM-ZC142-01 (probe-malformed / approximation-misclassified, killed), PM-ZC143-01 (ℓ₃-tension, NEW), PM-ZC144-01 (substitution-tautology, NEW), PM-ZC145-01 (CLEARED — V21.4 cv≈0.048 sub-Poisson, THM-ZC145-02 strong-HYP→Derived). PM-STYLE-ZC141/142 → Scattered-Knowledge Note (methodology). **BUG-COUNCIL-PARTF → RESOLVED** (persona/narration text scrubbed from Part F in place by the author, same filename). No new BUG. **OPEN bugs now: none.** Scars preserved; append-only; nothing overwritten.*

---

## BUG-PARTCTR-P (integration defect — Part P internal part-counter collision; RESOLVED same session)

**What.** Part P (v17.25) opened with `\setcounter{part}{64}`, producing internal Parts LXV–LXVIII — but Part O already occupies LXII–LXV (`\setcounter{part}{61}` + four `\part` units, confirmed in source and in the Governance Manifest table). The collision at LXV originated in the v17.25 handoff note's incorrect "Part O = LXII–LXIV", and the same off-by-one propagated into its next-session instruction "Part Q `\setcounter{part}{68}`".

**Fix / Status.** RESOLVED in `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL.tex`: counter corrected to `{65}` → Part P = **LXVI–LXIX** (verified in the `.toc` after 3-pass XeLaTeX; 0 err / 0 undefined / 0 multiply-defined / 0 missing-char; the 4 overfull >10pt remain in verbatim ZC display equations per Protocol §I-EXCEPTION). **Part Q must open with `\setcounter{part}{69}`.** Discriminator: before setting a Part counter, grep the previous Part for `\setcounter{part}` and count its `\part` units — never inherit a handoff numeral without this one-line source check (PWA-4 source-first, applied at the integration level).

---

## BUG-COUNCIL-ZC129-RESIDUAL (leftover narration voice — one residual sentence; RESOLVED)

**What.** The v17.25 integration scrubbed one narration-voice sentence in ZC129's On-Ramp ("A Shadow Council session asked…" → "A natural question arises…") but missed a second rendered site: "The council executed it." in the ZC129 Discovery Note (derivedbox body). Same species as BUG-COUNCIL-PARTF (resolved in v2.19).

**Fix / Status.** RESOLVED in the same BUGFIX file: corrected to "That lead was executed directly." — meaning preserved, matching the scrub style of the first site. Discriminator: after integration, grep the whole embedded body for the full term set (council/Council/Shadow) — a claimed "one sentence scrubbed" is a count to verify, not a fact to inherit; comment-line sites (%%) are stripped with the header and are not breaches.

---

## BUG-INDEX-VOLROW (Index v17.25 internal inconsistency + table at capacity; RESOLVED)

**What.** Index v17.25's version-history prose recorded Part P as integrated, but the Master Navigation Table carried no Part P row and the reading-order note still said "A through O". Compounding it, the table (a fixed `tabular`) was already at exact page capacity in the v17.25 build (Overfull vbox 1.19pt) — no row could be added without overflow.

**Fix / Status.** RESOLVED in `CRF_Complete_Index_v17_25_BUGFIX_VOLROW.tex`: Part P row added (**LXVI–LXIX**, ZC129–142, v17.25), note corrected to "A through P", table converted to `longtable` so it breaks across pages as the edition grows, and an append-only bugfix note added to the Index version history. Build after fix: 0 err / 0 undefined / 0 multiply-defined / 0 missing-char; the pre-existing sub-10pt hboxes remain; the overfull vbox is gone entirely (build is cleaner than the original). Discriminator: an Index bump that registers a new volume must touch three sites — version-history prose, Master Navigation row, reading-order note — check all three, not the first.

---

*CRF Bug & Hazard Register v2.20 — Part P integration audit, July 2026. Three integration defects found on independent audit of the v17.25 assembly, all RESOLVED same session (BUG-PARTCTR-P, BUG-COUNCIL-ZC129-RESIDUAL, BUG-INDEX-VOLROW). Consequential correction: **Part Q opens with `\setcounter{part}{69}`** (supersedes the handoff note's `{68}`). Bridge Prose added at the 11 inter-paper seams of Part P (UPG-29, integration-added, marked `% [BRIDGE-PROSE: …]` in source) — a communication-layer upgrade, not a defect event; No-Loss re-verified after every edit (0 IDs lost). OPEN bugs: none. Scars preserved; append-only; nothing overwritten.*

---

## BUG-BARAMI-COLLISION (OPEN, MED — carried from ZC149; correction to the v2.20 footer)

**What.** ZC149 registered (in-paper bugbox) that the term "Barami" labels two distinct objects: Part F DEF-MB04 defines Barami = accumulated record of {visesa, nibbedha} (2-of-4, matching the genesis intent), while Part C CLM-Z205 labels the χ₅-only (nibbedha) sector the "Barami sector" (1-of-4). Same species as BUG-KAPPA-COLLISION (one name, distinct objects). The v2.20 footer above was written during the Part P audit before ZC149's register-carry was performed and stated "OPEN bugs: none" — that statement is corrected here, same session, append-only: **BUG-BARAMI-COLLISION is OPEN (MED).**

**Fix plan / Status.** OPEN. Fix = relabel Part C's CLM-Z205 sector to "nibbedha sector"/"χ₅ sector" (a Part-C relabel session), NOT a redefinition of barami; Part F and the genesis provenance agree and stand. Discriminator: when a register version is cut mid-arc, grep the newest standalone papers for `bugbox` before writing any "OPEN bugs" summary line.

---

## PM-ZC150-01 (scar — kill-pair mis-specified for a bounded functional)

**What.** ZC150's first pre-committed kill-pair (KP1 consistent-signed drift / KP2 mean-within-noise per stratum) could not classify the observed per-event ΔN_I3 field: a bounded functional under re-randomising noise shows regression-to-the-mean (positive drift low, negative high, null at centre), so neither condition fired as written. No verdict was extracted from non-firing conditions; the refined condition (selector = deformation of the stationary **measure**) was pre-committed before the run it judged.

**Lesson / Status.** Scar, kept. Discriminator: for bounded probes, write kill-conditions against the invariant measure, never against pointwise increments. (Full body: ZC150 §PM-ZC150-01.)

---

## PM-ZC150-02 (scar — malformed null; false SELECTOR traced 100% to lift phase-collisions; PWA-24 fired, caught same session)

**What.** ZC150's first stationary-measure comparison printed SELECTOR at all activity levels (deficit ≈ −0.009 vs the independent-phase reference). A pre-committed attribution protocol (ART-1/ART-2/GENUINE) traced the entire deficit to the scattergun lift drawing its node-map **with replacement** (~3.5 coincident phase pairs expected at M=30, D=15), which thins relative-phase structure by construction: collision-free lift + K=0 matches the reference (+0.0019±0.0020); scattergun + K=0 reproduces the full deficit (−0.0075); the weak-sync tail contributes nothing at r≈0.19. SELECTOR retracted; the corrected null shows the stationary law = structureless measure (OBS-ZC150-02).

**Lesson / Status.** Scar, kept — and a gift: it forced the operational definition "selection = deformation of the stationary measure relative to the **lift-induced** null." Discriminator: before comparing a lifted stationary distribution to a reference measure, prove the lift maps the null dynamics onto that reference; with-replacement maps never do. (Full body: ZC150 §PM-ZC150-02.)

---

*CRF Bug & Hazard Register v2.20 — same-session append (ZC150 research session, July 2026): footer correction — **OPEN bugs: BUG-BARAMI-COLLISION (MED)** carried from ZC149 (the earlier "none" was cut before ZC149's register-carry; corrected append-only). ZC150 v1 ("The Empty Corner") written and compiled 0/0/0/0/0-overfull>10pt; two scars recorded (PM-ZC150-01 verdict-conditions, PM-ZC150-02 malformed-null/PWA-24-caught); GAP-ZC142-01 **NARROWED** (mechanism "emergent from canonical dynamics" removed within tested scope), still open. Scars preserved; append-only; nothing overwritten.*

---

## PM-ZC151-01 (scar — sweep-level sems understate; seed-level statistics canonical henceforth; ZC150 re-checked)

**What.** Stationary N_I3 samples taken every sweep within one trajectory are autocorrelated; treating them as independent understated standard errors by ~1.3–1.7× in the ZC150/151 engine. Caught when one ensemble point showed a nominal 3.35σ that could not survive inspection. Repair: all ZC151 statistics use per-seed means. ZC150's key verdicts re-run at seed level: every direction unchanged, every "match" safer (machinery 0.7σ; ladder 1.2/0.7/0.5σ); the collision deficit reads 2.2σ (attribution logic intact); the retracted SELECTOR is doubly retracted (malformed null AND understated errors).

**Lesson / Status.** Scar, kept. Discriminator: errors over independent replicas (seeds), never over autocorrelated within-trajectory samples. (Full body: ZC151 §PM-ZC151-01.)

---

## PM-ZC151-02 (scar — relaxation fit regressed on post-stationary noise; killed against raw crossings; PWA-24)

**What.** A first exponential fit of the relaxation time τ included samples after the curve reached stationarity; the noise-dominated tail drove τ *increasing* with activity (50→93 sweeps), contradicting the raw threshold crossings (13→1 sweeps) in the same data. Fit discarded; τ measured by interpolated first crossing of 1−1/e; model comparison moved to the linear two-channel form (1/τ = f·M/C + b), whose residuals are inspectable.

**Lesson / Status.** Scar, kept; PWA-24 fired and was caught within the session against the raw data. Discriminator: never fit a relaxation constant on samples after first arrival at the stationary band; raw crossing times are the ground truth any fit must reproduce. (Full body: ZC151 §PM-ZC151-02.)

---

*CRF Bug & Hazard Register v2.20 — second same-session append (ZC151 research session, July 2026): ZC151 v1 ("The Leaning") written and compiled 0/0/0/0/0-overfull>10pt; two scars recorded (PM-ZC151-01 seed-level-errors + ZC150 re-check, PM-ZC151-02 fit-on-noise/PWA-24-caught). No new BUG; no gap opened or closed. **OPEN bugs: BUG-BARAMI-COLLISION (MED) only.** Scars preserved; append-only; nothing overwritten.*

---

## BUG-LEXICON-PALI-ZC151 (Lexicon Lock v4 breach — Pali n-spelling; RESOLVED same session)

**What.** ZC151 v1's On-Ramp rendered the S_dep/S_ind pair with the Pali forms "sankhata"/"asankhata" (n-spelling). Lexicon Lock v4 §3.2 locks the spelling to "sa-sakhra"/"asakhra" **only** (explicit rule: no 'n', per Source Context v3). Same species as BUG-BARAMI-COLLISION (a locked-lexicon term rendered in a non-locked form) — caught on the mandatory Lexicon read at the start of the follow-up session, before the paper was presented.

**Fix / Status.** RESOLVED in CRF_ZC151_TheLeaning_v1.tex: "sankhata"→"sa-sakhra", "asankhata"→"asakhra"; 3-pass XeLaTeX re-verified 0/0/0/0, 0 overfull >10pt, 9 pp. Discriminator: any paper invoking a Lexicon-Lock term must grep the term against the Lock's locked-spelling column before compile — the English gloss being correct (Conditioned/Unconditioned Stability) does not license a free choice of the Pali form. This is why the session-open mandatory read (Index → Manifest → Lexicon → Bug Register) is ordered before writing, not after.

---

*CRF Bug & Hazard Register v2.20 — third same-session append (ZC151 lexicon audit, July 2026): BUG-LEXICON-PALI-ZC151 found on the mandatory Lexicon read and RESOLVED before presentation. OPEN bugs: BUG-BARAMI-COLLISION (MED) only. Scars preserved; append-only.*

---

## PM-ZC150-03 / PM-ZC151-03 (scar — v1 papers written without the paper-method source read; STRUCTURE-ONLY v2 rebuild; RESOLVED)

**What.** ZC150 v1 and ZC151 v1 were drafted from structural memory of the paper format rather than from the governed sources: the Manifest's paper-method entry and the ZC148 sibling template were not opened before writing (a PWA-4 / Iron-Rule-4 breach — memory is explicitly forbidden as the sole basis). Result: both v1 papers diverged visibly from the ZC-standard shape — missing `\physmeaning` readings throughout, On-Ramp rendered as a `keybox` instead of the "Reader's on-ramp" prose-under-Background, Discovery Origin misplaced at the end instead of as a subsection under Background before the Pre-Work Audit, Pre-Work not in the openqbox sub-structure, the Numerical Summary recap keybox absent from the body (it lived only in the header comment), and Provenance as a plain subsection rather than `\section*` + `genealogybox`. Author caught it on sight ("ออกมาหน้าตาแปลกๆ ไม่เหมือนกัน").

**Fix / Status.** RESOLVED. Both rebuilt as **v2**, matched to the ZC148 skeleton exactly, with **zero change to any scientific content, number, atomic-ID, tier, or claim** — form-only. v1 preserved as scar (v1-preservation). Both v2 compile 3-pass XeLaTeX 0/0/0/0, 0 overfull >10pt (ZC150 v2 = 11 pp, ZC151 v2 = 10 pp); physmeaning present on every major section (8 / 7); discoverybox guarded inline (not in Preamble v3.1); ZC151 v2 retains the sa-sakhra/asakhra Pali fix. Discriminator: a new standalone paper's FIRST action is to open the Manifest paper-method entry and the nearest sibling paper as a live template and diff the skeleton — the box set, the section order, and the `\physmeaning`/On-Ramp/genealogy/num-recap slots are governed structure, not reconstructible from memory. This is the same lesson as BUG-LEXICON-PALI-ZC151 (source-first, not memory-first), one level up: from term to whole-paper shape.

---

*CRF Bug & Hazard Register v2.20 — fourth same-session append (ZC150/151 form audit, July 2026): PM-ZC150-03/PM-ZC151-03 recorded — v1 papers written memory-first (PWA-4 breach), rebuilt STRUCTURE-ONLY to the ZC148 template as v2 (content/numbers/IDs untouched), v1 preserved as scar. Active files: CRF_ZC150_TheEmptyCorner_v2.tex, CRF_ZC151_TheLeaning_v2.tex. OPEN bugs: BUG-BARAMI-COLLISION (MED) only. Scars preserved; append-only.*

---

## PM-ZC152-02 (scar — stale-gap-status; ZC152 v1 wrote a closed gap as open; RESOLVED v1->v2)

**What.** ZC152 v1 framed its central result as *advancing* an open GAP-ZC131-01 and called the PPT/bound-entanglement edge "uncharted." Written from working memory. The Index (v17.25, Master Open Gaps Registry, L1111) records GAP-ZC131-01 as **Closed (P) by reframe** via ZC132/THM-ZC132-02 (complete on the reachable set; bound region "space not inventory," NOT-ZC132-01). The gap was already closed before the paper was written — 15+ references across header, body, chain, atomic registry, and reference list all treated it as open.

**Fix / Status.** RESOLVED. ZC152 rebuilt v1->v2: every "advances/open GAP-ZC131-01" reframed to "corroborates ZC132's closure of GAP-ZC131-01 from a second, PT-independent instrument." The CCNR certifier is new and works; FIND-ZC152-01 remains a Gift at HYP; only its *relation to the gap* changed. **No numbers changed.** v2 compiles 3-pass XeLaTeX 0/0/0/0, 0 overfull >10pt, 13 pp. v1 preserved as scar. Discriminator: gap-status decays fastest in working memory; before any paper claims to advance/close/open a gap, read the Index Master Open Gaps Registry in source (PWA-4). Full body: ZC152 v2 §PM-ZC152-02.

---

## PM-GAP100-STALE-01 (scar — same species, same session: GAP-ZC100-01 carried as open)

**What.** During the same flow, working memory carried GAP-ZC100-01 as an open gap. Source (ZC101 / THM-ZC101-01) shows it **CLOSED** — the N-assignment is settled and CONJ-ZC100-01 was promoted HYP->DER. Same species as PM-ZC152-02: memory of gap-status outrunning source.

**Fix / Status.** RESOLVED. Corrected in working reasoning; memory-edit logged. Discriminator: identical to PM-ZC152-02 — the Index is the sole authority on gap-status; two stale-gap catches in one session (GAP-ZC131-01, GAP-ZC100-01) reinforce PWA-4 as the session-open mandatory read. Cross-ref PWA Note (PM-STYLE/PWA-4 double-catch).

---

## PM-ZC155-01 (scar — over-strong obstruction, retreated to the minimal dichotomy; RESOLVED)

**What.** In deriving the rank dichotomy (FIND-ZC155-01), the operator track first attempted a stronger claim: that a *marginal-preserving* generative complexification cannot add total negativity. When the Penrose guard demanded an explicit witness of that class, the constructed operator that added negativity was not marginal-preserving (marginal shift 0.37), and no clean marginal-preserving witness could be built.

**Fix / Status.** RESOLVED. The claim was retreated to what the machine stands behind: the rank dichotomy (creating negativity requires operator-Schmidt rank >= 2; the registered alphabet is all rank 1), which needs no marginal-preserving refinement. The stronger statement is exactly NOT-ZC141-01's open question and was left there, un-claimed. Discriminator: before asserting an obstruction, exhibit a witness of the class the obstruction ranges over; if the witness cannot be built cleanly, the obstruction is over-strong and must be narrowed to what is verified. Family of the ZC141 dephasing scar (over-strong instrument). Full body: ZC155 §PM-ZC155-01.

---

## PM-ZC155-02 (scar — a pre-commit caution that itself biased; RESOLVED)

**What.** The k=d_s vertex coincidence (OBS-ZC155-02: the counting-history state at k=3 equals ZC152's rank-3 calibration reference) was pre-committed as a likely value-match weld under scar-#9 caution. The machine showed a genuine identity: fidelity 1, shared diagonal cell structure, a real geometric vertex of the counting manifold.

**Fix / Status.** RESOLVED (read forward from the number). Lesson: a pre-commit leaning toward "expect a weld" biases the reading as much as one leaning toward "expect a pattern." Scar #9 is a caution about *how to test* (verify off-gauge, check the basis, not just invariant values), not a prior on the *outcome*. Discriminator: pre-commit the test (fidelity and basis, not invariant values alone), then read the answer off the test. Pattern type: guard-bias (the discipline that guards against one error can seed its mirror). Full body: ZC155 §PM-ZC155-02.

---

## BUG-ZC123-MECH-CLAUSE (Severity: LOW — proposed erratum; OPEN, awaiting author wording)

**What.** OBS-ZC123-02 (Part O) attributes the disordering of the phase face to "firing-driven Phi re-randomisation" — a mechanism in which node firing directly re-randomises the phase field Phi. Source-check of the canonical simulator (V21.3 / V21.4) finds **no such mechanism in code**: firing Born-resolves the population field P; Phi is written only at initialisation and during alignment. The stated causal mechanism does not match the engine.

**Where.** Part O, OBS-ZC123-02 mechanism clause (the sentence attributing phase disordering to firing-driven Phi re-randomisation).

**Impact (bounded).** The *phenomenology* is intact — the reported correlation (corr = -0.905) survives via an **indirect** channel (firing drives weight-churn, which perturbs the phase face), not the direct one the clause names. Downstream results that cite the phenomenon (ZC148, ZC150, ZC151, ZC152, ZC155) reproduce as-worded and are unbroken: none depends on the *mechanism* clause, only on the correlation. This is a description defect, not a physics regression.

**Fix path.** A one-clause erratum to the mechanism description — replacing "firing-driven Phi re-randomisation" with the indirect weight-churn channel the code actually implements. No numbers change. **Status: OPEN (proposed).** Held for author decision on exact wording (the erratum sentence itself), per the ledger. Discriminator: a stated mechanism is a claim about code; grep the engine for the named write (here: all Phi writes) before attributing a causal mechanism in prose.

---

*CRF Bug & Hazard Register v2.21 (ZC152/153/155 second-domain flow, July 2026): four scars recorded (PM-ZC152-02 stale-gap + PM-GAP100-STALE-01 same-species, both PWA-4 catches; PM-ZC155-01 over-strong-obstruction Penrose-caught; PM-ZC155-02 guard-bias). One bug proposed: BUG-ZC123-MECH-CLAUSE (LOW, code-vs-clause, phenomenology intact, downstream-safe, one-clause fix, awaiting wording). ZC152 rebuilt v1->v2 (content-reframe, no numbers). **OPEN bugs: BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, proposed).** Arc content (ZC152/153/155 atomic units, abstracts) -> Index at Part Q assembly, not here. Scars preserved; append-only; nothing overwritten.*

---

## PM entries — v2.25 session (append-only)

**PM-ZC173-01** (Type: instrument mis-sampling; species PWA-24; ZC173
session). The first calibration sampled K and λ₂ at sweep 0, where the D_KL
graph is still forming: both came out 2–3× off their ZC170 anchors and the
product pattern was destroyed (4.26/1.65/0.74 vs anchors 2.68/2.05/1.87).
Caught by the **pre-committed** anchor gate before any Q verdict was read. No
damage. Recorded because "sample the instrument at t = 0" is a default the
hand reaches for, and in this corpus the instruments live in the steady era.

**PM-ZC173-02** (Type: anchor-passing wrong instrument; species PWA-4, new
sub-species → **proposed PWA-27**; ZC173 session). With the arc's original
wrapper believed lost, the measurement protocol was reconstructed from the
papers alone. The reconstruction **passed every declared anchor** — λ₂ to
0.1–4%, K to 3–11%, the τ·K·λ₂ product to ≤ 15% per point — and was still the
**wrong instrument**: it inherited the full V21.3 engine's spatially-biased
initial condition, whose transient era produced drift slopes near −0.37 where
the canonical wrapper gives −0.31…−0.16, and inverted the N-trend of τ. All
verdicts read on it were voided (dataset preserved as ZC173 RunLog v1) when
the author supplied the original research code, which matched per-seed to one
sweep. **Lesson: an anchor-passing reconstruction is not the instrument; the
wrapper file is source.** Anchors constrain a few moments; a protocol is a
whole trajectory.

**PM-ZC174-01** (Type: expectation embedded in design; new species →
**proposed PWA-28**; ZC174 session). The pre-commit chose gain 32 as T4's
verdict gain on the reasoning "least graph-affected, therefore closest to
pure mean-field b = 1". The data inverted it: b is closest to 1 at gain 8
(0.889) and farthest at gain 32 (1.446). Numeric gates held and no verdict
was contaminated (T4 returned AMBIGUOUS exactly as committed), but the same
expectation embedded one layer deeper — in an N-grid or cut choice — would
have had no gate under it. **Procedural correction: when a pre-commit must
choose a "cleanest" cell, the choice's physical assumption must itself be
listed as a quantity the probe reports on.**

**PM-ZC175-01** (Type: probe-family contamination, statistical; new species →
**proposed PWA-30**; ZC175 session). The arc's fixed legacy seed set
{12345, 999, 777}, reused across every probe and paper since ZC168, made the
initial draw r₀ common to all of them; because var(ln r₀) does not shrink
with N, every few-seed N-trend carried a shared O(1) fingerprint —
reproducing, sign-for-sign, the N = 1600 dip, the N = 3200 jump, and the
bouncing b-fits of ZC174. Audit (criterion declared in writing before
computation): corr(t₀.₂·K, −2 ln r₀) = 0.967 / 0.938 / 0.936 across three
independent systems; the seeding leg follows OA amplification from the
*actual drawn* r₀ with slope ≈ 1 and intercept −3.13 against the OA value
2y(0.2) = −3.18 (1.6%). **No single probe erred; the family did.** Rule:
condition on the draw, or scale seed count with the resolution sought; never
reuse one small seed set across an arc's N-scans. Adopted in-paper as
DEF-ZC175-01.

**PM-ZC176-01** (Type: reader's shortcut; species PWA-4-meta; the assistant's;
ZC176 session). During the σ_Ω hunt the assistant summarised the IDV paper's
Ω content from a single duality sentence without reading every line; the
**author caught it directly** ("คุณได้อ่าน IDV ทุกบรรทัดหรือเปล่า"). The forced
full read surfaced the orthogonality evidence (gravity invariant under Φ/Ψ —
IDV Test 3) that became load-bearing for both the σ_Ω diagnosis and the
design of ZC176. **Lesson: the reader's shortcut is the same species as the
writer's tilde** — a summary that skips lines writes promissory notes in the
voice of receipts. PWA-4 binds the reader too.

**PM-FORM-ZC173176-01** (Type: template drift across siblings; assembly
session). Four standalones were drafted against the immediately preceding
paper rather than the family's most complete model, and silently inherited a
template missing the Pre-Work Audit Record and Numerical Recap blocks. Caught
by the author comparing rendered pages against ZC168; corrected before
integration. **Rule: FORM-2LAYER compares against the highest-standard model,
not the latest one** — "latest" is a proxy that decays every time a paper is
written in a hurry.

**PM-SIGMA-HUNT-01** (Type: verdict issued before the search was complete;
the assistant's; σ_Ω pedigree session). Across a fifteen-document hunt the
assistant issued **three successive verdicts, two of them wrong**, each
superseded by evidence the author kept supplying: (i) *"orphan — no parent
document exists"*, refuted when CRF_21_Final_v2 was found quoting the pair;
(ii) *"citation name-drift; points to the right family"*, refuted when
**CRF_21_Gaps_ab** surfaced with the exact filename and the full
K_c = (2/π)σ_Ω derivation in §3.1; (iii) the surviving account, *category
transplant in a supporting clause*, visible only after the full IDV read
forced by PM-ZC176-01. **Lesson: an absence-of-evidence verdict ("this has no
ancestor") is a claim about the search, not about the corpus, and must be
labelled with its search scope.** The spiral discipline worked as designed —
each return from a new wall overturned the previous reading — but the
intermediate verdicts should have been tiered as OBS-with-scope, not stated
flat.

**PM-ASSEMBLY-01** (Type: non-idempotent transform; assembly session).
Recorded with BUG-ASSEMBLY-LABEL-DOUBLE-TAG above: the namespacing pass was
run twice over the same strings. The failure was silent at write time and
loud at compile time — the good case. Had the second pass been run *after* a
successful compile, the double tags would have shipped. **Rule: assembly
transforms are written idempotent by construction (match on the untagged
form only), and verified by running them twice in test.**

---

### v2.27 update: the ZC183–186 arc + engine-registry drift (July 2026, session close)

Append-only. v2.26 preserved verbatim above. Version PROPOSED, awaiting author ratification. Defects and scars only; atomic units, abstracts, and ordinary-paper gap topology belong to the Index/Parts, not here.

**BUG-RULE8-COVERAGE (NEW, MED, repair drafted).** Manifest Rule 8 (engine registry) listed 2 of 6 standing tools (phase-face V21.3, census V21.5) while four others were already canonical-by-usage in the corpus: V21.4 ChargeTracker (charge face — FIND-DC02 Part N, ZC149/153 arc Part Q), TLS v3 (N→∞ identities — Part O "bit-identically", Part T), V22.3 (non-abelian χ-map — Index), MassSector V2 (PDG spectrum confrontation — Part M, ≥4 papers). Same species as BUG-INDEX-COVERAGE ("the registry stopped being a map"). Repair drafted in **CRF_Governance_Manifest_v2_3_DRAFT.md**: a six-row registry with file:line witnesses, a tool Taxonomy (Engine / Instrument / Probe / Wrapper / Validator), Rule 8-bis (A/B/C promotion protocol), and a Reference Policy (closed-constant clause). Rows 3–6 are **registration repairs** — status the corpus witnesses already support, registry catching up to history, not retroactive elevation. Manifest v2.2 preserved; v2.3 is DRAFT pending author ratification + reference verification. **Scar PM-ORPHAN-02** (adjacent to PM-ORPHAN-01): the fix is registry-catches-history, never history-rewritten-to-fit-registry; "de facto canonical" (historical) and "registered canonical" (documentary) are distinct, and the witnesses say which direction the correction runs. Memory is not a witness.

**BUG-VONMISES-ASSUMPTION (NEW, LOW, informational).** ZC186's tail-toll derivation assumed the standard Ott–Antonsen / von Mises f(r) manifold and killed at 0.43. Not a code defect — a modelling-assumption defect, caught by testing the assumption directly. Recorded because it is the origin of OBS-ZC186-02 (engine sharper than OA, firing trims the tail) and GAP-ZC186-01. Fix path: derive the firing-induced deformation of the manifold; no code change.

**BUG-BG-RUN-UNCHECKED (NEW, LOW, process).** ZC186's large-N extension (N=1600,3200) was launched in the background and died (container limit / per-sweep recording memory) without a completion check before it was to be cited. Reported incomplete, not as null. Fix path: background runs get a completion-check gate before any result is drawn from them; an unfinished run is not a negative result (PM-ZC186-02).

**Scar registry additions (paper-side, cross-referenced; the scars themselves live in their papers, listed here for the defect-trail):**
- PM-ZC183-01 (constant read by appearance not provenance) — sibling of PWA-17
- PM-ZC183-02 / PM-ZC185-01 (closing a linkage read as deleting the linked object; the w₁=21 "bug" that was a bad link, not a bad quantity)
- PM-ZC183-03 / PM-ZC184-05 / PWA-34 (FORM-2LAYER: rule-not-opened; genealogy mis-placed) — three form-scars, one family
- PM-ZC185-02 (convergence of values counted as independent confirmation before the common-root test — a scar-#9 value-weld averted by the ZC183 guard; the three 21s are ONE object, THM-ZC185-01)
- PM-ZC186-01 / scar #17 (failed derivation tuned instead of assumption tested — averted)
- PM-ZC186-02 / BUG-BG-RUN-UNCHECKED (unfinished background run)

**OPEN bugs now:** BUG-BARAMI-COLLISION (MED, carried) + BUG-ZC123-MECH-CLAUSE (LOW, carried) + BUG-GAP-VERDICT-UNDERIVABLE (MED, ~35 UNRATIFIED remain) + BUG-QR-SEAM-DEFERRALS (MED, carried) + BUG-RULE8-COVERAGE (MED, repair drafted in Manifest v2.3 DRAFT) + BUG-VONMISES-ASSUMPTION (LOW, informational) + BUG-BG-RUN-UNCHECKED (LOW, process). Scars preserved; append-only; nothing overwritten.


---

## PM-C1-01 (July 2026, V23 promotion session — probe-malformed, PWA-24-caught, corrected)

**What.** The Rule 8-bis criterion-1 probe (ZC176 grid on V23-flat) first
computed the Arm-2 "future" as the fire count in [200,400). In Arm 1 this equals
ΔΩ exactly (Ω = κ·lt; self-check on Arm 1: −0.674 vs −0.688, agree), but in
Arm 2 Ω grows by coherence accumulation, not by firing — a *different
observable*. It produced corr −0.34..−0.47 and would have issued a false KILL
on a criterion whose other three statistics matched the registered ranges at
their endpoints (Fano 117.4–186.0 vs registered 117–186).

**How caught.** PWA-24 before accepting the verdict: the impossibility signature
"dynamics reproducing to range-endpoints + exactly one column sign-flipped" is a
metric defect, not an engine defect. Corrected metric corr(Ω@200, Ω_final−Ω@200)
(the Ω-face future rate, arm-uniform) gives +0.699..+0.797, direction and
magnitude of the registered +0.72..+0.91.

**Status.** Scar, corrected same session. Both raws preserved
(`c1_probe_raw.json` malformed column kept; `c1_corr_repair.json` both variants).
Residual declared: Ω@200 snapshot-timing convention (post-firing here; original
zc176 probe convention not recoverable from Part S prose) shifts corr by
O(0.01–0.05) — measured 0.014 on Arm 1. **Discriminator:** when one metric
column contradicts a table every other column matches at the endpoints, audit
the metric's construction before reading the verdict; an arm-dependent observable
must be defined on the face it measures, not on a proxy that only coincides on
one arm.

## PM-ANCHOR-01 (July 2026 — witness-cell file transposition in Manifest v2.3 DRAFT, caught at verification)

**What.** The Pre-ZC ancestry table of Manifest v2.3 DRAFT carried correct
*line numbers* attached to wrong *filenames* (NodeLifecycle cited "Part O L1498"
— true home Part T L1498; GeomLock cited Index/Part N — all seven lines live in
Part O; Isotropic8D carried no file:line at all). Same species as PM-V23-01 and
PWA-17: an anchor written from working memory of "where I saw it" instead of a
fresh extraction.

**How caught.** Mandatory reference verification (Reference Policy §1) by
line-extraction of every claimed anchor before ratification.

**Fix.** DRAFT2 repaired the cells (scar-context anchors, Part O); the author
then located the *primary* sources (Part A §Node Lifecycle L2606; Part B
GeomLock claims table L1576–1582; Part B §Isotropic 8D L2275), machine-verified
and entered in the ratified v2.3, with scar-context anchors retained as
secondary. DRAFT v1 preserved unmodified as the scar. **Discriminator:** an
informational appendix is not exempt from anchor verification; and a
scar-context citation (where a tool's *defect* is discussed) is not a substitute
for a primary citation (where its *result* lives) — record both, labelled.

## BUG-RULE8-COVERAGE → RESOLVED (July 2026)

Manifest v2.3 **ratified by the author** this session: six-row registry with
machine-verified witnesses + row 7 (V23.0 SectorBridge promoted B→A under
Rule 8-bis, criteria 1–5 complete: bridge reproduction on the full ZC176 grid,
PWA-24 audit, ZC186 new capability, full header diff, author ratification with
PM-C1-01 scar and the per-seed 0.646 marginal disclosed pre-decision). Taxonomy,
Rule 8-bis, Reference Policy (closed-constant clause), §1-A Pre-ZC ancestry all
active. v2.2 preserved; both drafts preserved.

---

*CRF Bug & Hazard Register v2.28 — V23 promotion + Manifest v2.3 ratification
session, July 2026. Two scars recorded (PM-C1-01 probe-malformed/PWA-24-caught;
PM-ANCHOR-01 witness transposition/verification-caught). BUG-RULE8-COVERAGE →
RESOLVED (Manifest v2.3 ratified; V23.0 registered level A, row 7; V21.5 not
superseded). **OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) +
BUG-ZC123-MECH-CLAUSE (LOW, carried) + BUG-GAP-VERDICT-UNDERIVABLE (MED, ~35
UNRATIFIED remain) + BUG-QR-SEAM-DEFERRALS (MED, carried) + BUG-VONMISES-ASSUMPTION
(LOW, informational) + BUG-BG-RUN-UNCHECKED (LOW, process).** Scars preserved;
append-only; nothing overwritten.*


---

### v2.29 update: the ZC187–190 arc + Part T/U assembly (July 2026, session close)

Append-only. v2.28 preserved verbatim above. Version PROPOSED, awaiting author
ratification. Defects and scars only.

**BUG-DEFRN06-COLLISION (NEW, MED, repair ratified).** One identifier, two
unrelated rules, both live and both cited. LexiconLock v4 §6 defines
**DEF-RN06 = Receiver-Independence Test** ("is this quantity well-defined if no
R-event occurs?"). The ZC168–190 arc and Manifest v2.3 cite **DEF-RN06 = the
over-weld ban** (no value matching on numerical proximity). Same species as
BUG-SIGMA-OMEGA-PEDIGREE: one label, two contents. **Repair (author-ratified,
July 2026):** DEF-RN06 keeps its LexiconLock meaning; the over-weld ban becomes
**DEF-RN07**; a Convention Bridge Note (modelled on PM-ZC34-01) carries the
mapping — "in ZC168–190 and Manifest v2.3, DEF-RN06 in a value-matching context
means the over-weld ban, now DEF-RN07; content unchanged." No `.tex` rewritten
(No-Loss). **RESOLVED** on ratification; LexiconLock v5 carries the split.

**BUG-LEXICON-BETA (NEW, LOW, resolved).** LexiconLock v4 §7.4 lists
β ≈ 2.2571. The canonical architecture constant is **β = d_s·𝒢 = 3ln2/D₀ =
2.2121135** (Part T L1729, K11), which agrees with the V20.3/V20.4 measured
baseline to 0.0006%. 2.2571 is internally inconsistent with LexiconLock's *own*
D₀ = n(1−e^{−1/n}) = 0.940025, since ln8/0.940025 = 2.21211. Not a parallel
convention and not a pedigree gap — a **transcription error in the reference
document**, which would propagate to any external reader taking §7.4 as
canonical. Also recorded: β is a **d_s-spectrum** (β(1)=0.7374, β(2)=1.4747,
β(3)=2.2121), and the superseded early target 2.164 = d_s/(2ln2) (continuum
approximation, 1 bit per event, 2.2% gap) retains meaning as the "raw price" of
three spatial dimensions before the node-structure correction. **RESOLVED** —
fix scheduled in LexiconLock v5; no engine or arc result affected (the engine
does not use β directly).

**BUG-PARTU-PROCEDURE (NEW, MED, resolved in-session).** Part U was first
assembled by imitating previous Parts instead of running the named executor
documents. Three requirements were silently skipped: the macro-patch upgrade
(standing rule: single consolidated file, upgraded at every assembly), the
PWA-11 full set-diff (Integration Script v1.2 STEP A2), and the mandatory
Reader's On-Ramp (Protocol §U2 / UPG-25). Three boxes were re-invented with
non-canonical colours when all three already existed in the Part-level inline
preamble. **Repair:** rebuilt from Part T's inline preamble (16 boxes, verified
byte-identical by diff), `\input{CRF_v17_30_macro_patch.tex}`, labels
namespaced `-zc183…-zc190` (90 multiply-defined → 0), compliant On-Ramp
installed. Macro patch v17.30 = v17.29 + **7 net-new** (`\fwc`, `\fvm`,
`\Rs`, `\anull`, `\tesc`, `\Dgr`, `\rr`) + **0 net-new boxes**; 427
`\providecommand` total. STEP A6 checklist 11/11 PASS. **RESOLVED.**

**BUG-PART-ABSTRACT-MISSING (RECURRENCE, MED, resolved).** Manifest rule 7
(mandatory Part-level abstract, five components) was met in Part S and Part T
but missed again in Part U's first assembly — the same defect the rule was
written for. Installed with all five components; self-check
`grep -c 'Multi-Part Single Volume'` = 1. **RESOLVED.** Noted as a recurrence
because a rule that has to be re-learned per assembly is a procedure problem,
not a memory problem — see PM-PARTU-01.

**BUG-GAP-RATIFICATION-MISSING (NEW, MED, resolved).** Part S carries a
Forward Corrections — Gap Ratification Pass block (author-ratified verdicts with
line anchors, as the last block before `\end{document}`). **Part T shipped
without one and Part U was assembled without one.** Both now carry compliant
blocks in the correct terminal position: Part T (retrofit, v17.29-r1) with seven
state rows plus killed/dissolved/rejected paragraphs; Part U with twelve state
rows. Every anchor extracted from the assembled source, never guessed
(standing rule: machines may not guess gap verdicts). **RESOLVED** — resolves
Parts T and U's share of BUG-GAP-VERDICT-UNDERIVABLE.

---

## PM-PARTU-01 (July 2026 — procedure is a document, not a pattern)

**What.** Part U was assembled by imitating shipped Parts. The imitation
reproduced their *appearance* while skipping their *procedure*: the macro-patch
upgrade, the PWA-11 set-diff, the On-Ramp, the Volume Abstract, and the Gap
Ratification Pass are all either invisible or easy to overlook in a finished
Part, yet all are required to build one.

**How caught.** The author supplied the macro patch, then pointed to the
Manifest's `อ่านอะไรก่อนเริ่มงาน (by task type)` section, which names by task
exactly which documents govern: Template v4 + Preamble v3.1 + FORM-2LAYER for a
standalone; **Upgrade Protocol v1.3 + Integration Script v1.2** for a Part. Both
executor documents were in the project the entire time and were never opened.

**Discriminator.** When a task has a named executor document, open it before
starting. A model output is evidence of what the rules produced — never a
substitute for the rules. Kin to PM-ZC190-01 (the answer was in a list nobody
re-read) and to PWA-34 (open the rule, not the example). Sibling recurrence:
BUG-PART-ABSTRACT-MISSING, which is now on its second appearance for exactly
this reason.

---

*CRF Bug & Hazard Register v2.29 — ZC187–190 arc + Part T retrofit + Part U
assembly, July 2026. Five new bugs (four resolved in-session, one resolved on
ratification), one recurrence resolved, thirteen PM scars registered in-Part
(PM-ZC187-01..04, PM-ZC188-01..03, PM-ZC189-01..03, PM-ZC190-01..02) plus
PM-PARTU-01 here. **OPEN bugs now: BUG-BARAMI-COLLISION (MED, carried) +
BUG-ZC123-MECH-CLAUSE (LOW, carried — note: ZC186 v2's FC-1 is an instance of
its species, resolved for that clause) + BUG-GAP-VERDICT-UNDERIVABLE (MED,
Parts S/T/U shares now resolved; earlier Parts remain) + BUG-QR-SEAM-DEFERRALS
(MED, carried) + BUG-VONMISES-ASSUMPTION (LOW → **now closable**: ZC187
identified the assumption as a family mislabel and derived the correct map;
proposed CLOSED-BY-DERIVATION) + BUG-BG-RUN-UNCHECKED (LOW, process — the
ZC189/190 large-N work honoured it: incomplete runs reported as incomplete,
never as null).** Scars preserved; append-only; nothing overwritten.*

---

## v2.30 update: the ZC195.0 / ZC195.1 arc + K35 Closure Record (July 2026)

Two new bugs, both cell-level transcription defects in early Parts, both
found while assembling the **K35 Closure Record v1** during era-discipline
review (PWA-45). Neither affects any derived result. Append-only.

**BUG-A-DKLBRIDGE (NEW, LOW, transcription).** Part A, §"K35 in Relation to
$\langle D_{\rm KL}\rangle_{\rm ss}$", the boxed equation reads

$$G^2 = \frac{n(n+1)}{n-1}\cdot\frac{\langle D_{\rm KL}\rangle_{\rm ss}}{\varepsilon_0}.$$

Substituting the registered $\langle D_{\rm KL}\rangle_{\rm ss} =
n(n-1)\varepsilon_0^2$ into the registered $G^2 = n(n+1)\varepsilon_0$ gives,
symbolically, coefficient $(n+1)/(n-1)$ — **without the leading $n$**.
Numeric check at $\varepsilon_{\rm EIC} = 0.0075516147$:
$(9/7)\times 0.422890 = 0.543716 = G^2$ ✓; $(72/7)\times 0.422890 = 4.349730$ ✗
(off by exactly $n = 8$). **The prose directly below the box is correct** — it
discusses "the factor $(n+1)/(n-1) = 9/7$" — so the box disagrees with its own
explanation.
- **Species:** CUIP Failure Modes item 4, *Equation Mutation* (Part C L634/L669).
  Same family as the $\beta = 2.2571$ transcription error (now fixed in
  LexiconLock v5) and the $\sigma_{\rm post} = 0.358$ corrupt cell.
- **Impact:** none. Nothing downstream uses the boxed form; the $9/7$ prose and
  Part B L966 both carry the correct ratio.
- **NOT covered by the existing "K35 Format Drift Correction"** (Part C
  L665–700), which repairs a *different* equation (the misplaced-parenthesis
  $G = \sqrt{n(n+1)}\varepsilon_0$ at L3430; lines fixed 249/3420/3430/3446/
  3669/4890 — **3823 is not among them**). Do not cite that correction as
  covering this one.
- **False-ratification note:** an external tool reported this bug already fixed
  in v17.1. Checked against Part A v17.16: **false** — the boxed form is
  unchanged. Recorded so the false ratification does not propagate.
- **Fix path:** delete the spurious $n$ in the box; additive erratum, no
  downstream change. Deferred to the next Part-A touch (No-Loss — Part A is
  version-anchored and cited).

**BUG-K35-STATUS-DRIFT (NEW, LOW, provenance).** ZC191/ZC192/ZC194 (and the
ZC195 drafts before correction) carry K35 as "Hypothesis (gap 0.021%)",
inherited from a v14-era keybox rather than from the **master constant lattice**
(Part B L3042), which reads **Derived**, Tier 2. Harmless — each cites it only
as an inherited cap it does not raise — but the cap is stricter than the
corpus's own current status, and repeats the PWA-45 failure mode (reading an
early carrier as the present state).
- **Impact:** none on results; affects only the status label quoted in passing.
- **Fix path:** forward annotation when these papers integrate into Parts; no
  `.tex` rewrite of the standalone drafts (No-Loss). The **K35 Closure Record
  v1** is the standing reference that resolves it; §5.3 there answers the
  recurring "Part A says Hypothesis" objection directly.

**Governance note (not a bug).** The **K35 Closure Record v1** was created this
arc as a single-page locator for K35's distributed closure (Part B master
lattice = Derived; Part M = KEY PILLAR / Clifford selection; Part S = pins
$n = b^{d_s}$; Part A Corollary = consequence-not-test). It exists specifically
to stop the recurring misreading of K35 as unsettled, and carries a §5
"objections raised repeatedly, and their answers" so the same objections need
not be re-answered in session. Two of this session's own objections are logged
there as "raised and withdrawn". Filed under PWA-45 (era discipline).

---

*CRF Bug & Hazard Register v2.30 — ZC195.0/195.1 arc + K35 Closure Record, July
2026. Two new bugs (both LOW, both cell-level transcription/provenance in early
Parts, both deferred to next Part touch, neither affecting any result), found
by era-discipline review. Scars for this arc (PM-ZC195.0-01/02,
PM-ZC195.1-01/02, plus the three cross-paper method scars) are registered in
the PWA Note v3.6 as the governance home for method-across-papers, per the
established split; the in-Part PM entries travel with ZC195.0/195.1.
**OPEN bugs now: BUG-BARAMI-COLLISION (MED) + BUG-ZC123-MECH-CLAUSE (LOW) +
BUG-GAP-VERDICT-UNDERIVABLE (MED, earlier Parts) + BUG-QR-SEAM-DEFERRALS (MED) +
BUG-BG-RUN-UNCHECKED (LOW) + BUG-A-DKLBRIDGE (LOW, new) +
BUG-K35-STATUS-DRIFT (LOW, new).** BUG-VONMISES-ASSUMPTION carried as
proposed-CLOSED-BY-DERIVATION pending ratification. Append-only; nothing
overwritten.*

---

## v2.31 update: ZC192 v2 (July 2026)

One new bug, a naming collision surfaced while adding the fifth
allocation to ZC192's census. Append-only.

**BUG-SECTOR-NAMING (NEW, MED, vocabulary collision).** The words
"space sector" / "matter sector" name **two different partitions**, both
live, differing by more than a factor:

| source | "space" | "matter" |
|---|---|---|
| Part B (sector budgets) | the whole $72 = n(n+1)$ | the separate $30 = n_m(n_m+1)$ |
| ZC191 (per-dimension split) | $21 = d_s(n-1)$, **inside** the 72 | $51$, **inside** the 72 |

Neither is an error in its own document. The collision is that a reader
meeting "the space sector" cannot tell which partition is meant — and in
one reading matter sits *outside* the seventy-two while in the other it
is most of it.
- **Species:** BUG-BARAMI-COLLISION (vocabulary reused across levels).
- **Impact:** no result is wrong. The hazard is downstream misreading,
  and it has already produced one: an external tool this arc reported
  "72 = the system's total complexity budget", conflating the two.
- **Fix path:** LexiconLock disambiguation entry. ZC192 v2 adopts the
  unambiguous forms **space share / matter share** for the internal
  partition and **sector budget** for the external comparison; propagate
  on next touch of the affected papers. Registered as OBS-ZC192-04.

**Governance note (not a bug).** Three standing rules were proposed this
arc and are queued for ratification: **PWA-47** (fence after the attempt,
and record the attempt), **PWA-48** (an assembly is what reveals an
absence), **PWA-49** (address the gap — a gap with no address is SILENT,
not OPEN). PWA-49 introduces a new gap status; the Gap Lifecycle Ledger
will need a **SILENT** value alongside OPEN / CLOSED / REFRAMED /
DISSOLVED / RETIRED / UNRATIFIED when it is next regenerated. Flagged
here so the Index generator is updated in the same pass.

---

*CRF Bug & Hazard Register v2.31 — ZC192 v2, July 2026. One new bug
(MED, vocabulary collision, no result affected). **OPEN bugs now:
BUG-BARAMI-COLLISION (MED) + BUG-ZC123-MECH-CLAUSE (LOW) +
BUG-GAP-VERDICT-UNDERIVABLE (MED, earlier Parts) + BUG-QR-SEAM-DEFERRALS
(MED) + BUG-BG-RUN-UNCHECKED (LOW) + BUG-A-DKLBRIDGE (LOW) +
BUG-K35-STATUS-DRIFT (LOW) + BUG-SECTOR-NAMING (MED, new).**
BUG-VONMISES-ASSUMPTION carried as proposed-CLOSED-BY-DERIVATION pending
ratification. Append-only; nothing overwritten.*
