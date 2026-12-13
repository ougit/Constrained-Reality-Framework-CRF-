# CRF Bug & Hazard Register — v2.25 (paste-ready delta, append-only)
# Supersedes CRF_BugRegister_v2_25_DELTA_INTERIM_superseded.md (kept as scar:
# it was written mid-arc, before Part S assembly and before the σ_Ω hunt
# closed; its content is fully contained here).
# Insert the "### v2.25 update" block directly above "### v2.24 update".
# Body entries go in the PM section, append-only. Nothing overwritten.

---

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

---

## Body entries — PM section (append-only)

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
