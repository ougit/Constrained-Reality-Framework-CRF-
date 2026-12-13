# CRF Session Handoff — ZC198 · the rank/k=4 investigation · the absence sweep

**Session date:** 31 July 2026
**Author:** Ougit Jarittum (ORCID 0009-0009-4451-6811, Zenodo 10.5281/zenodo.18977059)
**Covers:** ZC198 produced (v1, v2 compiled) · rank-1/k=4 investigation carried to
its exact current obstruction · absence-assertion sweep opened (1 of 155 attempted,
1 theorem returned) · six scars registered · governance debt listed.

---

## 0. READ THIS FIRST — why this handoff is written the way it is

The single most expensive failure of the previous session was **reading handoffs
instead of sources**. It happened five times and each time produced either a
rediscovery of a registered result or an attempt to reopen a closed case.

The diagnosis was: **a handoff gives balances, a source gives the ledger.** A
balance says "GAP-X is open". A ledger says "GAP-X was opened here, narrowed
there, its item (i) closed by THM-Y, its item (ii) closed by reframe, and the
reason item (iii) is still open is Z." Only the ledger lets a new question be
posed; the balance invites re-asking a question that already has an answer.

So this document carries **status WITH REASON** in every row, and marks
**FENCED / REJECTED items with the reason they were fenced or rejected** — that
is the field a handoff drops first and the field that prevents reopening.

**Standing rule for the next session:** this file is an index of which .tex to
open. It is not a source. Before posing any research question about an object,
open the papers that own it and read Discovery Origin, Scars, What Is Refused,
and the Genealogy Map — not only Results. Every error last session came from
reading Results alone.

---

## 1. DELIVERABLES COMPLETE

| File | State |
|---|---|
| `CRF_ZC198_TheArcThatEnteredAsASum_v1.tex` | preserved, unmodified (No-Loss) |
| `CRF_ZC198_TheArcThatEnteredAsASum_v2.tex` / `.pdf` | **final**, 19 pp, XeLaTeX ×3, 0/0/0/0/0/0, no clipped rows |
| `zc198_coefficient_probe.py` | companion probe; all claims verified |

**v2 delta over v1:** road rebuilt as stepboxes with an "In words." paragraph per
step (ZC196/197 practice); "Verdicts, read once" added to the Pre-Work Audit;
Master Status Table in Item/Result/Status form with kills inline and a Layer
note; Atomic Registry descriptions written as full sentences; Genealogy Map
extended with **Convergence / Not an ancestor / Descendants owed**; physmeaning
added to COR and OBS; derivation chain rebuilt in ZC197's narrow-middle `rcl`
form; both tables in ZC197's **two-consecutive-tabular** form.

**Formatting lesson, load-bearing:** ZC197 is the template, not the written
rules. Style Guide v3.2's "longtable mandatory" was written for Complete Edition
Parts; applying it to a standalone broke the layout. ZC197 does not even load
`longtable` — it splits a table into two consecutive `tabular` blocks inside one
breakable `tcolorbox`, and the join is where the page break happens.

---

## 2. ZC198 SCIENTIFIC CONTENT (what the paper actually claims)

ZC197 built `F(d,n) = |AD−CB| − M₂` and read it **only in factored form**
`F(3,n) = (n−8)(n³−2n²+3n−3)`. ZC198 opens the expanded form.

```
F = n⁴ − 2[d²−(d−1)²]n³ + [d³−(d−1)³]n² − [6Σarc + C(d,2)]n + 6Σarc
Σarc(m) = Σ_{k=0..m} k(m−k) = m(m²−1)/6 ;  Σarc(3)=4 ;  Σarc(8)=84
```

- **THM-ZC198-01 (Exact):** all five coefficients resolve into registered
  objects; every line an identity in `d`, not a gauge value.
- **THM-ZC198-02 (Exact):** `F` is the **first corpus formula carrying the arc as
  an unweighted total**. Every prior formula reads the arc pointwise — `w_k`,
  `M_k`, the peak `c(4)=16`, and Part B's `S(d_s)` (binomially weighted, `k ≤ d_s`
  only). **This is why the peak 16 appears nowhere in F: a total does not
  remember where its maximum was.**
- **COR-ZC198-01 (Exact):** `|c₁| − |c₀| = C(d_s,2)`.
- **OBS-ZC198-01 (DEF-RN07 held):** `c₃` contains `2d−1` (the Key Identity line
  `n_m = 2d−1`), `c₀` contains `d²−1` (the share-lock line `n = d_s²−1`,
  ZC191 OBS-01). **No map claimed** — an expression in common is not a mechanism
  in common.
- **NOT-ZC198-01 (KILL-C1 fired):** the power-difference ladder stops at two
  rungs; `|c₁| ≠ d⁴−(d−1)⁴` (65 vs 27 at d=3). **The frame failed, not the
  observation.** The divisor the kill forced is what produced THM-02.
- **GAP-ZC198-01 (opened):** `Σarc` enters `F` at argument `d` while the arc is
  defined on the **mode** index. Structure, or `d(d²−1)` wearing a coat?

**REFUSED, with reasons (do not reopen without new grounds):**
- `|c₁| = d_s³ = 27` — gauge-only (d=4 gives 66 vs 64). Fenced.
- the `6` of `6Σarc` welded to ZC194's five paths to six — the 6 comes from the
  summation closed form `m(m²−1)/6`, present at every m. DEF-RN07: value
  agreement without a map is not a connection.

---

## 3. THE rank-1 / k=4 INVESTIGATION — full ledger

### 3.1 The author's frame (carried verbatim, this is the research direction)

> rank-1 is the tool that cannot reach the entanglement / void space in CRF —
> blind there. PPT only knows it exists; what is missing is a rank-2 operator.
> The candidate is **k=4**, the one index not yet classified by the axioms.
> If not mistaken, **the k=4 object itself will not change, but its system will
> work** — as with the 70 objects that stay fixed while generating the whole
> ladder.
>
> And on the half-old/half-new reading: *what existed in the past assembles only
> half of k=4; the mirror half did not exist before. Combined, it is not the old
> system. It is a spiral on the same axis.*

### 3.2 What was established, in order, with sources opened

| Step | Finding | Source |
|---|---|---|
| rank vocabulary | operator-Schmidt rank on the cut `C³⊗C⁵`; rank-1 = local, cannot create entanglement; **creating cross-cut entanglement needs rank ≥ 2, and the whole registered alphabet is rank-1** | Part R |
| the cut's home | `C³⊗C⁵` lives on **charge space**, `C[Z15] ≅ C[Z3]⊗C[Z5]` via CRT, dim 15 = d_s·n_m | THM-ZC114-01 (Part N) |
| k=4's home | **mode lattice**, dim 8 = 2^d_s. Different ground set | ZC193 / Part B |
| first bridge found | `φ(15) = φ(3)φ(5) = 2·4 = 8 = n` — force-sector count is multiplicative across the factors. **Runs charge → mode, the wrong direction for the proposal** | COR-ZC114-01 |
| the same signature on both sides | FIND-ZC114-01: mass generator = diagonal `(1,1)`, χ-map = axes, `(1,1) = (1,0)+(0,1)` — **sum of two cross-axis terms**, the rank-2 signature, but on charge space | FIND-ZC114-01, now **Formal** |
| **GAP-ZC114-01(i) — CLOSED** | the two Z15's ARE one instance. **THM-ZC115-01 discharges it** (three legs; Leg 1: Z201's group built verbatim from THM-Z101's singleton/non-singleton split of P({x,y,z})). FIND-ZC114-01 promoted Near-Formal → Formal by COR-ZC115-01 | Part N |
| **GAP-ZC114-01(ii) — CLOSED (DER)** | sector entanglement: existence confirmed for p > 1/6 (THM-ZC130-01); certifier complete pure+mixed | Part P, ZC129–131 |
| **the wall** | **THM-ZC132-01: the δ-reachable set is separable to machine precision (negativity ~10⁻¹⁶)**, over pure orbits and mixed states, across four cuts. "The natural CRF state across its own cut carries no entanglement — the certifier arc ends in a wall, not a resource" | ZC132 (Part P) |
| **why it is separable** | **LEM-ZC132-01: every one of the 14 registered generators is product-form `U₃⊗U₅`, and the monoid closes exactly.** Separability follows from the OPERATORS, not from the space | ZC132 |
| the side door | **ZC156 reframes GAP-ZC116-01(a)** from "can δ register a rank-two letter" to "does any δ-register keep which-tick coherence across a registration event". Result: a rank-1 operator conditioned on a coherent third register, read in the conjugate basis, yields cross-cut negativity **with no rank-2 operator**. *"the sentence is rank-two, spelled entirely in rank-one letters"* | ZC156 (Part R) |

### 3.3 The current obstruction, stated exactly (this is where the next session starts)

ZC132's separability proof covers exactly the **14 registered generators**
(additive mass walk 1, U(15) couplings 8, sector phase rotations 2, χ axes 3),
all product-form. **Set complementation — the involution σ under which k = n/2 is
the unique closed level — is not in that list.**

**Probe run this session (`k4_complement_probe.py`, exact, KILL-P1 pre-committed):**

The registered map (THM-ZC115-01 Leg 1) sends the **two parts** of the powerset
of the 3 axes — 3 singletons and 5 non-singletons — to the **two factors** `C³`
and `C⁵`. Under complementation:

```
[]        -> [x,y,z]   N -> N   stays
[x]       -> [y,z]     S -> N   CROSSES
[y]       -> [x,z]     S -> N   CROSSES
[z]       -> [x,y]     S -> N   CROSSES
[x,y]     -> [z]       N -> S   CROSSES
[x,z]     -> [y]       N -> S   CROSSES
[y,z]     -> [x]       N -> S   CROSSES
[x,y,z]   -> []        N -> N   stays
```

**6 of 8 elements cross the 3|5 partition. KILL-P1 DOES NOT FIRE.**

- **SHOWN:** complementation does not respect the partition that defines the two
  tensor factors, so it cannot be written as `U₃⊗U₅` acting factor-wise. It is
  not in ZC132's inventory and ZC132's proof does not cover it.
- **NOT SHOWN:** that it creates entanglement. A map can fail to be product-form
  and still be local (a relabelling). **Do not promote this.**
- **ALSO NOT SHOWN:** that it descends to charge space at all. Complementation
  acts on the **8 elements**; the registered map carries the **2 parts**. These
  are different levels.

**The gap, in its own terms:** what is needed is **a map defined on operators,
not on carriers**. No such map is registered. This is the exact next target, and
it is what would let KILL-P2 (compute the negativity of complementation applied
to a product seed) actually run.

### 3.4 What is dead, what is alive — do not re-litigate either

**DEAD (with reason):**
- "k=4 IS the rank-2 operator" as a direct identification — index vs dimension,
  and two different ground sets. This was PM-ZC198-02, registered.
- "k* = n/2 = dim_R(Cl(d_s)f)" as an axiom bridge — **withdrawn**. The
  discriminator that appeared to support it was testing a question about
  dimensions, not indices. Not an ancestor of anything in ZC198.
- "map mode↔charge does not exist" — **wrong, it does**: THM-ZC115-01.

**ALIVE (with reason):**
- Complementation is outside ZC132's tested inventory and is not product-form on
  the powerset. Real, exact, and unexamined by the corpus.
- The three-way "sum of two cross-axis terms" signature: k=4's mirror closure
  (mode side) / FIND-ZC114-01's `(1,1)=(1,0)+(0,1)` (charge side) / the rank-2
  requirement (cross-cut). **Same structural signature on three grounds.**
- **k=4 as ZC156's coherent third register** — a Candidate never tested.
  KILL-T1: if the mirror pair has no across-tick structure it cannot be that
  register. KILL-T2: ZC156 already names an event-order count as the mediator;
  if k=4 is that same object, this is reach (Type 3), not a new result.
- **GAP-ZC193-02 remains open** and is the bottleneck: a reading of `k` derived
  from the axioms rather than assigned. **The standard to meet is
  THM-ZC101-01**: there the index was fixed by the OPERATION each process
  performs (mass = accumulation = addition → Z15 order 15; force = coupling =
  multiplication → order 8). The question to answer is therefore: **what process
  performs the counting that c(k) = k(n−k) counts?**

### 3.5 The three faces of k = n/2 (proved this session, not yet written up)

Three properties, all reducing to the condition `2k = n`, were first collapsed
into one and then **proved distinct** by independent perturbation:

| face | mechanism | perturbation result |
|---|---|---|
| symmetry | σ: k ↦ n−k closes the level | change the involution → fixed level moves to 8 or vanishes; other two hold at 4 |
| weight | c(k) = k(n−k) is maximal | tilt the weight → argmax moves to 5 or 8; other two hold at 4 |
| operation | meet+join generate the whole ladder | change the operation → generating level becomes {}, {3,4}, {3,4,5}, {4,5,6,7}; other two hold at 4 |

**Scope found in the same run (record it):** argmax = n/2 holds for **every
symmetric weight**, not only k(n−k) — so the weight axis is independent only
under non-symmetric replacement. And generation requires **a pair** of
operations; meet alone or join alone gives the empty set.

**Evidence standard reached** (measured against ZC118/ZC119, which is the corpus's
own bar): form ✓, mechanism ✓, rigidity scan ✓, discriminator ✓ — but the
**axiom bridge is absent**, which is exactly what kept ZC118 at
HYP-strengthened until ZC119 evaluated the integral. **Proposed status:
HYP-strengthened, all three faces. Do not promote past this.**

Position result, rigidity-checked over d ∈ [1,40]: `k* − d_s = 2^(d−1) − d` reads
0, 0, **1**, 4, 11, 26, 57 — **d=3 is the unique dimension where the σ-fixed
level has separated from the grade window by exactly one step** (d ≤ 2: the peak
is inside the window; d ≥ 4: far outside and receding). Value result:
`c(k*) = 2^(2d−2)` equals `2n = 2^(d+1)` iff `d = 3`; neighbours miss by −50%,
+100%, +300% — the discriminator has teeth.

---

## 4. THE ABSENCE-ASSERTION SWEEP — opened, 1 of 155 attempted

**The instrument:** grep the corpus for sentences asserting that something does
not exist / was never shown / has no derivation, then **attempt the derivation**.
Scar #27's own words: *an absence is checked by attempting the derivation*, and
nobody had ever run it.

**Yield so far: 155 absence-assertions found. One attempted. One theorem
returned.**

**GAP-ZC195.0-01 CLOSED BY IMPOSSIBILITY.** ZC195.0 wrote that the index set
`(0, 2d_s, n, n_m)` "has no generating rule, which is the honest weakness of
THM-ZC195.0-01". Attempted:

```
2w_k = 2·C(d,k)·k(n−k)  is LINEAR in n for every k
a polynomial square is never linear in n
=> no polynomial m_k(d,n) with w_k = T_{m_k} identically exists, for any k ≥ 1
```

Verified k = 1..6: odd total degree kills half the cases; a leading form
`d^k · n` that is not a perfect square kills the rest; the two parity-passing
cases fail an explicit linear ansatz.

**The reversal is in the reason:** not "not yet found" but **"cannot exist in
that class"** — and that is *why* ZC195.0's four grade conditions come out as
**lines rather than identities**. An index equation cannot be an identity, so it
can only be a locus.

*Scope:* non-polynomial rules (roots, floors, per-k definitions) are not
excluded. `m_k = (−1+√(1+8w_k))/2` always exists as a formula; it is not an
identity and is integral only on the locus.

**KILL-A (pre-committed): did not fire.** PM-ZC195.1-01 is a species, not a
single case. Scar #27 is not downgraded.

**Not yet written up. This is a paper (proposed ZC199 or later).**

**154 remaining.** The highest-value target named by the author:
*"every CRF object was said to be unable to cross rank 1 — but I am not sure that
is fully true."* This is the corpus's widest absence-assertion. Status after this
session: **it stands** — ZC156 does not refute it, it shows rank-1 suffices when
read in the right basis. The complementation finding (§3.3) is the first crack
that is not yet resolved either way.

---

## 5. THE BOARD PICTURE (author's image, now a working instrument)

> A chessboard with infinitely many intersections, each meaning a `d_s`. Only one
> point can pass through the board into physical existence: `d_s = 3`. Objects
> float above the board; some send one beam straight through the opening, some
> send several beams of which one lands on it, some **illuminate the whole board
> and pass through as well** — and that last kind used to be dismissed as
> coincidence, until I realised **that is simply how that object works.**

This is now formalised and checked. Four beam types, decided by polynomial form
and integer solution set — no dynamics needed:

| type | test | examples found |
|---|---|---|
| whole board (identity in d,n) | is it an identity? | M_k, w_k = k·M_k, w_k+w′_k = d·M_k, w_ds = d·n_m, the descent identity, AD−CB = CD−B(C+D), c(k)=c(n−k) |
| clean (single lattice contact) | integer solution set = {3} | half-powerset, Lorentz closure, ZC138 smooth, share-lock, K35 curve, grade-2, form-consistency, grade-one triangularity |
| stowaway (extra lattice contact) | solution set ⊋ {3} | Key Identity {1,3}; **w_ds = T_nm also {1,3} — a second stowaway, appears unrecorded**; grade-one triangularity has a root at d=0 as well |
| no passage | solution set = {} | the matter-free line 2^d = d — **and THM-ZC195.0-02 evaluates grade conditions ON that line**, i.e. the framework measures itself against a ruler it can never touch. Fourth instance of "space, not inventory" |

**Completeness caveat, honest:** the forward-difference closure argument works
for 6 of 8 loci (D = 4 onward). Two of them — grade-2 and top-grade — contain
`2^(2d)` and the argument does not apply; those rows remain a scan, not a proof.

**Real-root reading (FIND-ZC160-03's actual criterion is second REAL root, not
integer contact):** share-lock has three real roots; grade-2 has an off-lattice
root at 5.591; **form-consistency `S(d) = n(n+1)` has exactly one real root in
the whole range — the cleanest locus in the table.**

**The author's key correction, load-bearing:** *"true at every dimension" is not
a reason to discard. `d_s = 3` does not select these; **`d_s = 3` selects them
INTO itself as components.** They are the R₀ "no joint" rows that ZC197's
R-Layer table already separates. Discarding them is discarding the audit output
that ZC194's zero-free-parameter programme is looking for.* Two categories, not
one: **selector** (locates the opening) vs **component** (what comes through and
becomes the substance).

---

## 6. SCARS REGISTERED THIS SESSION

| ID | content | species |
|---|---|---|
| PM-ZC198-01 | the factored form of F hid the coefficients for four papers | tidiness (ZC191 R-Layer) |
| PM-ZC198-02 | index k*=n/2 set equal to dimension dim_R(Cl(3)f)=n/2 | BUG-K-COLLISION, 3rd in one session |
| PM-ZC198-03 | a kill registered in a form that could not fire (an identity in (d,n) holds at every (d,n) including the gauge) | PWA-24 applied to the kill, not the instrument |
| PM-ZC198-04 | three properties at k=n/2 collapsed because they share the condition 2k=n | the twenty-one species |
| PM-ZC198-05 | post-compile checklist run on the log only; "all table rows present (no clipping)" skipped; a `tabular` in a breakable box overran the page **with a clean log** | silent-defect |
| PM-ZC198-06 *(to register)* | Style Guide's longtable rule, written for Edition Parts, applied to a standalone; ZC197 uses two consecutive tabulars and does not load longtable | PWA-45 era discipline, applied to format not content |

**Directional finding, stated because it is a fact about the collaboration:**
every one of roughly ten errors this session fell in the **collapse / close /
kill** direction. None fell in the over-open direction. The author named this
explicitly: *"your system tends to make things die rather than be born."* The
counter-discipline is not to weaken guards but to match them:
**guard-strength must equal connection-strength.**

**Discriminators installed this session (candidates for PWA promotion):**
1. **Shared condition ≠ shared machine — perturb before collapsing.** If one
   mechanism moves while the others hold, they are distinct systems.
2. **Name the currency of both sides in the same sentence before writing an
   equality** — index / dimension / count / weight. Different kinds, no equality,
   whatever the values.
3. **Fire a kill at already-ratified results before installing it.** If it kills
   something registered, the kill is misaimed, not the result.
4. **A kill must be checked for the possibility of firing** before registration.
5. **Verify output, not the log**, for silent layout defects.

---

## 7. GOVERNANCE DEBT (do NOT touch governance files during paper production)

- **LEM-ZC52-02 missing** from AUD-ZC194-02's "five paths to six" — it is the
  sixth, and the only one that **divides** six: `(n_m−1)+(d_s−1) = 4+2`.
- **φ(|Z|) = n has a second solution at d=4** while FIND-ZC102-01 reports the
  product-formula scan as unique at 3 — the scan ran on the product formula, the
  claim is about the totient. → Bug Register.
- **Second stowaway of `w_ds = T_nm` at d=1** — appears unrecorded; it shares the
  Key Identity's solution set exactly, which is itself evidence for
  COR-ZC195.1-01's claim that the two fifteens are one object.
- **ZC197 does not cite ZC160** (PM-ZC193-02 species, 4th occurrence) — ZC197's
  central argument is convexity/monotonicity, which is FIND-ZC160-01/02/03.
- **K-box → LexiconLock vocabulary hazard.** K1–K38 is a registry of numerical
  IDENTITIES (K1: K*=D₀/n; K7: ln N/(N√d_s); K11: β=ln n/D₀; K35: G²/ε₀=n(n+1)).
  **It is not a family of indices.** It collides symbolically with index-k, and
  an external AI summary already made exactly that error, placing `k = αG`
  (a field gradient VALUE) in the same table as the κ and K families.
- **Two symbol species need separating in LexiconLock:** `k` as a VALUE
  (k = αG) and `k` as an INDEX (grade / mode). No document currently separates
  them.
- **35 collision:** `C(8,4)/2 = 35` (mirror pairs) vs `n_m(n−1) = 35` (ZC192) vs
  the K35 label. First two agree at the gauge only (d=4: 6435 vs 180). Record so
  a later reader does not weld them.
- **PM-ZC198-05 / -06** into the Bug Register PM stream.
- **BUG-CHAIN-PLACEMENT:** Style Guide UPG-33 places the Direct Derivation Chain
  after the Atomic Registry; ZC196 and ZC197 as shipped place it before the
  Master Status Table. Author decides which governs; no shipped file edited.
- **GAP-ZC198-01 OPENED** — line anchors to be extracted after integration.

---

## 8. BATCH STATUS

**Ten papers complete: ZC191, ZC192 v2, ZC193 v3, ZC194, ZC195.0, ZC195.1,
ZC195.2, ZC196 v2, ZC197, ZC198 v2.** → **Part V can be assembled** (§7.5
checklist: Part-level abstract, Reader's On-Ramp, Gap Ratification Pass as the
final block, macro patch, namespaced labels, Index Instrument Layer regenerated).

**Index registry checked:** 107 gap rows — 65 UNRATIFIED, 27 CLOSED, 14 OPEN,
1 ADVANCED. **ZC191–197 gaps are PRE-REGISTRY, not stale** — the Master Ledger
covers ZC10–190 only. GAP-ZC131-01 confirmed CLOSED; GAP-ZC172-01 and
GAP-ZC187-01 confirmed OPEN.

---

## 9. NEXT SESSION — recommended order

1. **Open ZC156 in full** (Part R). It is the only paper that has already done
   "the object does not change, the system works" for rank, and the k=4-as-third-
   register candidate cannot be tested without its exact definition of the
   mediator register. **Not yet read in full — only the passages that surfaced
   in Part R greps.**
2. **Then KILL-T1/T2** on k=4 as ZC156's coherent third register.
3. **In parallel, continue the absence sweep** — 154 remaining, mechanical and
   symbolic, one theorem already returned. Write up GAP-ZC195.0-01's closure by
   impossibility as its own paper.
4. **Write up the three faces of k = n/2** at HYP-strengthened, with the scope
   note (symmetric weights, operation pairs) and the ZC118 comparison stated
   honestly.
5. **Part V assembly** and the governance batch in §7 — as a separate pass, never
   during paper production.

**ZC199 candidate (author's idea, now has a second instance so it is no longer a
single case): the two ledgers — witness vs system.** ZC194 separated the evidence
axis from the audit axis; the author's addition is that the audit axis splits
again into *chains that close on the axioms* and *laws that run when d is set
free*. The board picture's "whole board / passage" distinction is the same
distinction seen geometrically.
