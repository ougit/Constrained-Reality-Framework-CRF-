# CRF Session Handoff — ZC196–197 arc (the joint field and the touching point)

**Paste this at the top of the new section to resume.**

**Read order at start:** Complete Index v17.30 (what exists) → this note →
Governance Manifest v2.4 → PWA Note v3.7 → LexiconLock v5.1 → Bug
Register v2.31 → then the ZC191–195 handoff (the arc this one continues).

Iron rules unchanged: form-before-value, E4, scar discipline, PWA-4
source-first, No-Loss, gap verdicts not machine-ratifiable.

**One-line summary:** the coupling budget's four grade entries turned out
to be one field under two complementary projections; that field's middle
entry (18) had no reading until it was found to be the value at the single
integer where the allocation determinant's curve touches the mode line
n=2^d — and that touch is at d_s=3.

---

## 1. What this session produced

### Papers (standalone, FORM-2LAYER, 0/0/0/0/0/0 XeLaTeX ×3, PDF-scan clean)

| paper | pp | content |
|---|---|---|
| **ZC196.v1 — The Field Both Faces Read** | 19 | THM-01 (grade weight w_k and ZC193's cost-swapped vector are k·M_k and (d_s−k)·M_k, one field M_k=C(d_s,k)(n−k) under complementary projections); THM-02 (split is forced, rival fails); COR-01 (M_0=n, M_{d_s}=n_m); **COR-02 (M_1=d_s(n−1) = ZC191's space share; the unexplained 7 is n−1, defined one level below the budget)**; REFRAME-01 (ZC193's moving zero = "no axis present" vs "no axis absent"); OBS-01 (Σw=n(n+1) at d_s=3 only) |
| **ZC196.v2** | 22 | additive over v1 (No-Loss). **THM-03 (M_k/C(d_s,k)=n−k, binomial profile on a unit ramp n→n_m; M_k+M_{d_s−k}=C(d_s,k)(2n−d_s))**; NOT-03/04 (refuse the "plane interaction capacity" and "1:2 inversion through 18" readings — both apply to every entry or cancel M_k); PM-04/05; **GAP-01 → Addressed** (not closed) |
| **ZC197.v1 — The Touching Point** | 17 | THM-01 (F(3,n)=(n−8)(n³−2n²+3n−3), n=8 the unique rational root); **THM-02 (KILL-T1 fired: the asymptotic branch belongs to the allocation determinant, NOT to M_2)**; THM-03 (branch condition (a−1)³=a² ⇔ n_m³=d_s·n²; a*=3.1479…, irreducible cubic, disc −31); COR-01 (2^d below/on/above the branch at d=2/3/4⁺, exactly one integer contact); REACH-01 (PWA-43 Type 3); NOT-01 (a*≠π, ≠√2+√3, refused by algebraic degree not tolerance) |

**Numbering:** ZC196, ZC197 are new integer IDs (not a .n spiral — each is a
distinct object, unlike the ZC195.0/.1/.2 family).

### Probes (Probe class, Manifest §0; no Rule 8 registration)

`zc196_field_probe.py`, `zc197_touch_probe.py`. Exact symbolic/integer
arithmetic; no engine, no RNG, no seeds; four pre-committed kills each,
verdicts read once. `zc197`'s KILL-T1 fired (that firing IS THM-197-02).

---

## 2. The science, in order

**The joint field (ZC196).** Part B's grade weight
w_k = C(d_s,k)·k·(n−k) and ZC193's cost-swapped vector
w'_k = C(d_s,k)·(d_s−k)·(n−k) share the factor **M_k = C(d_s,k)(n−k)**
exactly. So they are one field under two projections: ×k (active, "axes
present") and ×(d_s−k) (passive, "axes absent"). At the gauge
M=(8,21,18,5), w=(0,21,36,15), w'=(24,42,18,0).

**Why COR-02 is the load-bearing result.** ZC191 got the space share 21
by dividing 72 by d_s and splitting the quotient 7+17, leaving the 7
unexplained. Under THM-196-01, 21 = M_1 = d_s(n−1) is just the second
entry of the field, family-wide, and **7 = n−1**. The seven was never
inside 72; it is one level below, before any division. This is not a
promotion of a coincidence — it is family-wide and it matches ZC191's own
factorisation 3×7.

**M_2 = 18, the entry without a reading.** ZC196 left it as GAP-196-01.
ZC192 v2 independently contains 18: the determinant of the allocation
table |AD−CB| = |51·30 − 72·21| = 18, which ZC192 flagged ("the striking
number is 18") and left. ZC197 puts both on one page.

**The touching point (ZC197).** With n free, F(d,n) = |AD−CB| − M_2 is a
quartic in n. At d_s=3 it factors as (n−8)(n³−2n²+3n−3), so n=8 is the
unique rational root — the two 18s agree *as a root*, exactly, not as a
rounding. The asymptotic branch of F=0 is (a−1)³=a² i.e. n_m³=d_s·n²
(slope a*=3.1479…). The family line n=2^d is exponential, so it crosses
the linear branch once: below at d=2, **on at d=3**, above from d=4 on,
never returning. 18 is the value carried at that single integer contact.

**Two things the touch is NOT** (both refused with pre-committed kills):
- The branch is not M_2's — it survives replacing M_2 by anything
  (KILL-T1 fired, THM-197-02). The determinant owns the curve; 18 is only
  the value where the *other* structure touches it.
- a* is not π (transcendental) nor √2+√3 (degree 4). a* is degree-3
  algebraic; these are excluded *by contradiction*, not by tolerance.
  KILL-T3 declared proximity inadmissible before the value was computed.

**Not claimed:** that the gauge is in the asymptotic regime — it is not
(a=8/3=2.667 vs a*=3.148; n_m³=125 vs d_s·n²=192). GAP-197-01 = the
near-contact regime between the exact point and the far branch.

---

## 3. The methodological spine of this arc (READ — it recurred all session)

Every wrong turn this session was the **same shape**: over-caution, not
carelessness. And every one had a governing rule already in the corpus
that was not opened. In order of occurrence:

- **σ vs τ (PM-196-01).** There are TWO involutions on the grade index:
  σ:k↦n−k (symmetry of the cost factor, sends the window OUT to where
  weights vanish) and τ:k↦d_s−k (symmetry of the binomial, stays INSIDE
  the window on real content). Neither is a symmetry of the product w_k.
  A guard placed on σ (correct for the before/after work) structurally
  concealed τ. **A search organised around a symmetry has a blind region
  shaped like the symmetry it is not organised around.**
- **d≠d_s as negative evidence (PM-197-01).** PWA-23: d_s=3 is an
  attractor; other dimensions are NOT test cases; "it breaks at d=4" is a
  named red flag. Evaluating a crystallisation-defined object away from
  d_s and reading disagreement as refutation is the error. Read as a
  *curve measurement* instead, the same d≠3 values PROVE COR-197-01.
- **DEF-RN07 cited without reading (PM-197-02).** It is a WARNING, not a
  ban, and it covers only: measured value + numerical proximity + no
  structural derivation. Symbolic-exact agreement of two derived
  quantities is outside its scope entirely. **Author's standing
  correction: DEF-RN07 is a caution, and some systems are spirals / one
  object in two systems — don't let it close a live question.**
- **Convergence deflated to "coincidence" (PM-197-03).** PWA-43 has three
  categories and none is "coincidence." Two independent chains reaching
  18 at the gauge = Type 3, reach of the root — a positive record.
- **Handoff-as-source (PM-196-05, PM-197-04).** 18-in-ZC192 was asserted
  from a handoff summary, not the file (PWA-4 breach). Opening the file is
  what produced ZC197.

**Author's framing that unlocked the result (record for reuse):** d_s=3
is a *spark*; what crosses it at the moment matter dimensions form has
meaning in itself; values off d_s are readings of the same object off the
attractor, not counter-evidence. "Caution must not be allowed to destroy
what is correct." The kill tests this session were run to *locate* the
correct part, not to demolish — and each one moved a claim to firmer
ground rather than killing it outright (the one exception, KILL-T1, split
"18 owns the curve" (dead) from "18 is the value at the contact" (kept)).

---

## 4. Governance debt opened this arc (NOT yet integrated)

**Papers not yet in any Part.** ZC196 v1+v2, ZC197 join the standing
Part V queue (ZC191, ZC192 v2, ZC193 v3, ZC194, ZC195.0/.1/.2). Part U
ends at ZC190. All still directly editable until integrated; then No-Loss
binds. Index v17.30 Master Ledger covers ZC10–190; regenerate after
Part V exists.

**PM stream:** PM-ZC196-01/02/03/04/05, PM-ZC197-01/02/03/04.
**NOT-Result Register:** NOT-ZC196-01/02/03/04, NOT-ZC197-01/02.
**Reach records (PWA-43):** REACH-ZC197-01 (Type 3, exponential×rational
layer, shared root = crystallisation).
**Gap transitions** (ratify with line anchors AFTER integration into a
Part — not machine-ratifiable):
- GAP-ZC196-01 → **ADDRESSED** (by ZC197; a contact-event reading, not an
  identity reading — so addressed, not closed; open part = whether an
  identity-type reading of M_2 exists)
- GAP-ZC196-02 → OPENED (is M derivable from δ, or an artefact of writing
  w as a product?)
- GAP-ZC197-01 → OPENED (the near-contact regime; a=8/3 not in the
  asymptotic a* regime)

**New bug + tooling (proposed, author ratifies):**
- **BUG-TCB-SILENT-OVERFLOW** — tcolorbox `breakable` does NOT report when
  a `tabular` inside it overruns the page: content escapes the frame, or
  the whole box jumps leaving a near-blank page, or a split-table's
  repeated header appears mid-box — and the 6-metric XeLaTeX tally shows
  0/0/0/0/0/0 through all of it. Fix pattern used this session: split long
  tabulars into ≤~8-row pieces inside one box (drop the interior
  \toprule+header+\midrule so it reads continuous), and set
  `lines before break=2` on breakable boxes.
- **Three post-compile PDF checks** (proposed as governance metric 7, run
  via pdftotext, no TeX log needed):
  1. any page with <200 characters (box jumped / stranded),
  2. any word below the bottom margin via `pdftotext -bbox` (silent
     overflow; ignore the page-number word),
  3. any table header row (`Description`/`Result`/`Cost-T`/…) appearing
     >1× on a page (split-table artefact).
  All three fired this session where the 6-metric tally did not.

---

## 5. On the horizon (unchanged priority order, with this arc folded in)

1. **Part V assembly** — now ZC191, ZC192 v2, ZC193 v3, ZC194,
   ZC195.0/.1/.2, **ZC196 v1+v2, ZC197**. Then ratify all gap/PM/NOT/REACH
   transitions with line anchors; regenerate Index Master Ledger.
2. **Zero-free-parameter audit Phase 2** — start with Part T; five tags
   (PARAMETER-FREE / MEASURED-MARKED / NEEDS-NULL / NEEDS-LEVER /
   NEEDS-RESEED). Run jointly with the PWA-43 retroactive recovery sweep.
   **Note: the K coupling constant K in Part A's T_μν was flagged as a
   candidate free parameter this session, then found already closed in
   Part B ("last free parameter closed", two routes) — a PWA-45 era-error
   caught by the author. Audit must read Part B before tagging anything in
   the gravity chain.**
3. **Multiplicity Registry** (draft produced this session, file
   `CRF_Multiplicity_Registry_v1.md`) — every CRF object with >1 form,
   assembled once. Needs the **two-axis extension** the author approved
   for PWA-43: {same root / different root} × {same function / different
   function}, giving four cells (notation / reach-of-root / independent
   witness / unrelated). The current PWA-43 classifies *paths* but not
   whether the endpoints do the *same job*. **Queued to update PWA-43.**
4. **The k=4 thread** (not written up; live). On the complexity curve
   c(k)=k(n−k) over k=0..n, the window [0,d_s] and its σ-mirror [n_m,n]
   cover every index except k=4=n/2, the sole σ-fixed point, which has
   position and value (16=2n=72−56, the "self-reference price") but no
   object. k is **linear not cyclic** (engines have no ω_i, no winding —
   confirmed in code). Two candidates for what sits at the peak,
   Cl(d_s+1) and Cl⁺(d_s), related as M₂(ℍ) to ℍ — "one object, two
   systems," m²=2^m at m∈{2,4} (THM-ZC195.2-02). Underdetermined; needs a
   map sending *index* to *object*, not number to number.
5. **The simulator's half-clock finding** (not written up; Derived from
   code). Engines V21.3/V21.5/V23.0 are **real-only / arrow-only**: phase
   law has no ω_i so Φ flows to consensus and stops (not a cyclic clock);
   `1j` appears once, immediately killed by `abs()`; no I₃ anywhere. Per
   ZC144 the CRF clock has three faces (count/phase/arrow); the engine
   implements count and arrow, not phase (the compact I₃ face). This is a
   **tool-scope statement** — declares what the engine structurally cannot
   test — and it explains why the entanglement arc's *dynamical* evidence
   (ZC132/152 "empty dynamics") comes from an engine with no I₃, while the
   *algebraic* rank theorem (ZC155) stands independently. **V23.0 is now
   Level A (Canonical), frozen — dynamics changes prohibited; any ω_i/I₃
   addition must be a new branch with a bit-identity bridge, not an edit.
   Output-only recorders (consume no RNG) are allowed in the frozen
   engine.**
6. **GR / metric thread** (not written up; Candidate, has a stated kill).
   Part A already derives Schwarzschild, full G_μν=8πG/c²·T_μν,
   Newtonian limit, G=ln2·c²/D₀ — GR is reached via a scalar C(r) chain,
   NOT via holonomy (holonomy/curvature appear nowhere; "light bending is
   R-events read as curvature"). What's missing is tensor structure. The
   author's route: **Axiom 3 makes C a distribution (C≡Pr(s|C)), Axiom 8
   is ∇Pr (a gradient on that space), Axiom 12 is D_KL→0 (a distance on
   it)** — three axioms are geometric statements on the distribution space
   and none names its metric, which is forced (the 2nd-order form of D_KL,
   already in the corpus). ε₀ is injected coordinate-isotropically but the
   space isn't isotropic in D_KL. **KILL registered:** must separate "the
   metric on P-space" from "the crystallised spatial geometry d_s" — if
   they can't be separated the proposal contradicts the core (geometry
   crystallises, a metric-from-the-start does not). Must not become "CRF is
   information geometry" (outsider move, PM-CLIFFORD-OUTSIDER-01) — δ is
   the source, external theorems are *checks* only. Not yet built.
7. **ε₀ ↔ Σ (suffering) correspondence.** Axiom 9: Σ=f(Perception(I),α),
   α=dC/dM; "biological pain without a perceiving subject is a pre-mind
   gradient signal; suffering is its mind-layer counterpart." So ε₀ and Σ
   are one object at two layers: ε₀ (the structural cost S_dep pays to
   exist, keeps D_KL from reaching 0) → Perception → ×α → Σ. First
   Correspondence Ledger entry candidate, at level **ANALOGOUS** (role
   match, no object map yet — DEF-RN07 as written). Do NOT promote on role
   match alone.

---

## 6. External-tool discipline (this arc's tally)

External AI analyses (NotebookLM / Gemini / GPT, given only chat screens,
no corpus) produced this session: a correct core (the joint field M, the
k/(d_s−k) projections, τ as the right axis) wrapped in three refused
readings (plane-interaction capacity, 1:2-inversion-through-18, "18 has
its own curve" — all refused with what-they-passed recorded); a "spiral"
gloss that conflated three different k's (BUG-K-COLLISION); and a drift-
vector construction whose arithmetic was exact but derivation inverted
(NOT-ZC196-01). **Confirmed pattern: an unreliable source is not
uniformly unreliable; check one claim at a time, arithmetic is the
separator.** The whole ZC196 field entered from such a source and the
whole ZC197 followed. Leads, never load-bearing; always check the claimed
anchor against source.

---

## 7. Files carried from this session

**Papers:** `CRF_ZC196_TheFieldBothFacesRead_v1.tex/.pdf`,
`CRF_ZC196_TheFieldBothFacesRead_v2.tex/.pdf`,
`CRF_ZC197_TheTouchingPoint_v1.tex/.pdf`
**Probes:** `zc196_field_probe.py`, `zc197_touch_probe.py`
**Working draft:** `CRF_Multiplicity_Registry_v1.md`
**This note:** `CRF_Session_Handoff_ZC196-197.md`

*Handoff written July 2026, end of the ZC196–197 arc. The arc began by
asking whether the corpus's dead results could be assembled into
something living, and ended with two of them — a determinant ZC192 left
and a field entry ZC196 could not read — turning out to be the same 18,
sitting at the one integer where two counting systems last see each
other before the exponential one leaves the linear one behind for good.*
