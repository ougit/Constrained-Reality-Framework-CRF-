# CRF Session Handoff — ZC191–195 arc, governance integration, K35 Closure Record

**Paste this at the top of the new section to resume.**

**Read order at start:** Complete Index v17.30 (what exists) → this note →
Governance Manifest v2.4 → **K35 Closure Record v1** → PWA Note v3.7 →
LexiconLock v5.1 → Bug Register v2.31.

Iron rules unchanged: form-before-value, E4, scar discipline, PWA-4
source-first, No-Loss, DEF-RN07 over-weld ban, gap verdicts not
machine-ratifiable.

---

## 1. What this session produced

### Papers (all standalone, FORM-2LAYER compliant, 0/0/0/0/0/0 XeLaTeX ×3)

| paper | pp | content |
|---|---|---|
| **ZC195.0 — The Triangular Grades** | 20 | THM-01 (four grade triangularity conditions as curves); **THM-02** (top grade factorises identically in $d_s$; grade two borrows it); **GAP-ZC192-01 CLOSED BY REFRAME** |
| **ZC195.1 — The Fifteen That Was Always Forced** | 15 | COR-01 ($w_{d_s}=\|Z_{15}\|$ iff Key Identity); **first retroactive recovery under PWA-43**; PM-ZC193-01 corrected |
| **ZC195.2 — The Mirror Half** | 19 | THM-01 (mirror of grade block $=[n_m,n]$; separation $=n-2d_s-1=1\iff$ half-powerset); **THM-02** (the peak names $\mathrm{Cl}(d_s{+}1)$ twice); **16 defined, not fenced** |
| **ZC192 v2 — The Halving of the Budget** | 17 | fifth allocation ($72{:}30$); **NOT-ZC192-02** (unimodular pairing killed); census scar |
| **ZC193 v3** | 24 | additive correction of PM-ZC193-01 (v1/v2 text preserved verbatim) |

**Numbering:** ZC195.0/.1/.2 follows the **ZC128.1–128.10 precedent** for a
spiral on one object. Gap IDs take the form `GAP-ZC195.0-01`.

### Governance (all integrated — these were NOT in the project before)

| doc | change |
|---|---|
| **Complete Index v17.30** (.tex + .pdf, 102 pp) | `index_registry_blocks_v17_30` **spliced in** (lines 944–2225 of v17.29 replaced). Narrative layer untouched, box balance 21/21. **This closed a debt standing since the previous arc.** |
| **PWA Note v3.7** | +PWA-43 (uploaded block, verbatim), +PWA-44/45/46/47/48/49, scars #24–#29 |
| **LexiconLock v5.1** | uploaded v5 integrated + §9.3 (two root species) |
| **Bug Register v2.31** | +BUG-A-DKLBRIDGE, +BUG-K35-STATUS-DRIFT, +BUG-SECTOR-NAMING |
| **K35 Closure Record v1** | NEW standing reference — see §3 |

### Probes (Probe class, Manifest §0; no Rule 8 registration)

`zc195_triangular_probe_v2.py` (3 pre-committed passes),
`zc195_2_mirror_probe.py`, `zc192_v2_probe.py`. Exact symbolic/integer
arithmetic throughout; no engine was run this session.

---

## 2. The science

**GAP-ZC192-01 — CLOSED BY REFRAME.** There were never two counts agreeing
at 36. There is one quadratic $2w_2 = 2T_n$ whose roots at the crystallised
dimension are $\{d_s,\,2^{d_s}\} = \{3,8\}$ — the matter-free configuration
and the realised mode count. The lower root lands on the diagonal iff
$d_s(d_s-3)(2d_s-1)=0$; Vieta then forces the upper to $4(d_s-1)$, which is
$2^{d_s}$ iff $2^{d_s-2} = d_s-1$ (half-powerset, index-shifted).

**The load-bearing algebra (no R-layer joint — holds whatever crystallises):**
- $2w_{d_s} - 2T_{n_m} = (n-d_s)(3d_s-n-1)$ — the top-grade condition splits
  into the matter-free line and the Key-Identity line, **identically in $d_s$**
- the three-way grade asymmetry on $n = d_s$: grade 1 **never**, grade 2
  **conditionally**, top grade **freely**
- $\sigma([0,d_s]) = [n_m, n]$ and separation $= n-2d_s-1$

**16 defined rather than fenced (PWA-47's first exercise).** Candidate A
($16 = 72-56$) REJECTED — universal arithmetic. Candidate B ADMITTED:
$2n = 2^{d_s+1} = \dim\mathrm{Cl}(d_s{+}1)$, a named object reached by
ZC161's registered doubling map; condition $2d_s-2 = d_s+1$ is linear in the
exponents. The peak's **position** gives that algebra's axis count, its
**value** the blade count — equivalently $m^2 = 2^m$, $m\in\{2,4\}$.

**NOT-ZC192-02 — the unimodular pairing killed.** $17/7$ and $12/5$: three
"agreements" reduce to one content ($a/b-c/d = (ad-bc)/bd$); reduced
det $=1$ is a consequence of unreduced $18 = \gcd\cdot\gcd$; and the relation
is **orientation-dependent** (flip either fraction → 169). The two ratios are
also different species (split vs comparison) by ZC192's own taxonomy.
**The conjecture passed one of four tests** (the determinant is a genuine
function of $(d_s,n)$) — recorded, because a death report listing only
failures gets rediscovered.

**COR-ZC195.1-01.** The group order equals $d_s n_m$ family-wide
(COR-ZC159-01); that it is *additionally* the triangular number $T_{n_m}$
holds on one line, the Key Identity. So the root bears weight on the two
fifteens **being the same number**, not on either of them.

---

## 3. K35 — read the Closure Record before questioning it

**K35 is closed. Master lattice (Part B L3042) reads DERIVED**, Tier 2. The
"Hypothesis, gap 0.021%" labels in ZC191/192/194 are v14-era keyboxes.

**Its empirical content:** $\alpha \to D_0$ (K2) $\to \mathcal{G}$ from $n$
alone $\to$ predicts $\varepsilon_{\rm EIC}$; simulation measures it
independently; **gap 0.04%**.

Two objections were raised **and withdrawn** this session — both are logged
in the Record's §5 with answers, so they need not be re-answered:
(a) "$\varepsilon_{\rm EIC}$ is defined by K35 inversion, so K35 is
circular"; (b) "the 0.021% gap is a rounding artefact, so K35 is empty".
**If either recurs, the Record was not read.**

Vocabulary hazards around K35 (Record §4): $\varepsilon_0$ is overloaded;
**"Wald K35" is a different object** (COR-ZC61-01 derives Wald's formula, not
K35); the existing "K35 Format Drift Correction" covers a *different*
equation than BUG-A-DKLBRIDGE.

---

## 4. New standing rules (all proposed, ratification is the author's)

| rule | one line |
|---|---|
| **PWA-44** | when an equality dies as an identity, **write its solution set** — it may still stand as a condition |
| **PWA-45** | **era discipline** — read the latest carrier first; importance weights the prior. A **prior, not a gate**; examining old documents stays productive |
| **PWA-46** | a crystallised outcome is **not a lottery winner**. Say "closes at the crystallised gauge", not "only at $d_s=3$". Guard: state what does *not* depend on crystallisation |
| **PWA-47** | **fence after the attempt, and record the attempt.** Resolves in both directions; a kill must report tests the conjecture passed |
| **PWA-48** | **an assembly is what reveals an absence.** Ask completeness in the paper that builds the shape; no counts in titles until tested |
| **PWA-49** | **address the gap.** State what pre-existing structure fixes its position and shape. No address → record **SILENT**, not OPEN |

**PWA-44/47/48 share one shape:** a locally correct disposition applied
*one question too early*.

**PWA-49 needs an Index change:** the Gap Lifecycle Ledger needs a
**SILENT** status value. Update `crf_index_gen_v2.py` in the same pass.

---

## 5. Scars — three recurrences worth watching

- **PM-ZC193-02 fired THREE times this arc** (search conducted in the
  searcher's vocabulary). Misses were Part A, Part C, and **Part R**. The
  third is the instructive one: COR-ZC159-01 sits under a different subject
  with different vocabulary, and **no keyword this arc owned would have
  found it** — it surfaced only when the author asked whether the
  ZC159–161–162 timeline was understood. **Discriminator now: for an object
  with a history, walk the lineage in order via the Index genealogy entries.
  Keyword search over the Parts is necessary and insufficient.**
- **Scar #27 (absent-derivation).** A *negative* claim ("no forced relation")
  stood for several papers. An absence is checked by attempting the
  derivation, not by rereading the assertion — and nobody attempts it,
  because a closed case is the one place a corpus does not look.
- **A correct technical marker does not protect the prose** (scar #26). A
  paper's R-layer table can correctly mark $d_s=3$ a crystallisation joint
  while its prose treats it as a selection among rivals.

**Most corrections this arc were opened by the author's review, not by the
instrument.** That is recorded in each paper's Provenance section.

---

## 6. Open threads, in the order agreed

1. **Governance batch, this arc's residue** — PM-ZC195.0-01/02,
   PM-ZC195.1-01/02, PM-ZC195.2-01/02, PM-ZC192-03/04 into the Bug Register
   PM stream; ratify PWA-44/45/46/47/48/49 with occurrence counts; ratify
   the GAP transitions with line anchors **after integration into a Part**
   (gap verdicts are not machine-ratifiable):
   - GAP-ZC192-01 → CLOSED BY REFRAME
   - GAP-ZC195.0-01/02/03, GAP-ZC195.1-01, GAP-ZC195.2-01/02/03,
     GAP-ZC192-02 → OPENED
2. **Part V assembly** — ZC191, ZC192 v2, ZC193 v3, ZC194, ZC195.0/.1/.2
   are **not yet in any Part** (Part U ends at ZC190). They are therefore
   still directly editable; once integrated, No-Loss binds. Index v17.30's
   Master Ledger covers ZC10–190 only; regenerate after Part V exists.
3. **Zero-free-parameter audit, Phase 2** — start with Part T. Five tags:
   PARAMETER-FREE / MEASURED-MARKED / NEEDS-NULL / NEEDS-LEVER /
   NEEDS-RESEED. Classify only; do not re-derive. Run **jointly with the
   PWA-43 retroactive recovery sweep** (GAP-ZC195.1-01) — both read the same
   derivation chains. **65 UNRATIFIED gaps** cluster in Parts D/E/H/I/M/N,
   the same chains.
4. **GAP-ZC172-01 engine-excess coefficient** — needs $N\ge6400$, 8 seeds,
   $k=5$. Synchronous attempts failed twice in a previous session. Check for
   persistent/background compute before attempting.
5. **GAP-ZC187-01 variance campaign** — 64+ seeds, paired-difference
   estimator against analytic wrapped-Cauchy control, before any mechanism
   proposal.
6. **Book I (ปฐมบท δ)** — foundational, does not depend on the audit; can
   start anytime. Books II–V wait on Phase 2.
7. **Correspondence Ledger** — build incrementally. Natural first entry:
   $\varepsilon_{\rm EIC}$, the one MEASURED-MARKED junction.

---

## 7. Live science questions (the interesting ones)

- **GAP-ZC195.0-01** — is total triangularity equivalent to the conjunction
  of the selector family? Needs a derivation of the index map
  $k\mapsto m_k$; at present $(0,2d_s,n,n_m)$ has no generating rule. This
  is the honest weakness of THM-ZC195.0-01.
- **GAP-ZC195.2-02** — is the peak's double naming of $\mathrm{Cl}(d_s{+}1)$
  a **map** or a dimension match? Settled by a map of the kind ZC161
  exhibits; killed by showing $2d_s-2=d_s+1$ and $2^{d_s-1}=d_s+1$ are the
  same condition in disguise.
- **GAP-ZC195.2-03** — is there a **before/after-actuality involution** on
  CRF objects? Candidates on record: the roots $\{d_s,2^{d_s}\}$; the grade
  block and its mirror; Part B's own naming of the two zeros as *choose
  nothing* / *choose everything*. **Standard fixed in advance: a map, plus a
  pre-committed kill a rival pairing fails.** Agreement of positions, values
  or narrative shape is refused under DEF-RN07.
- **GAP-ZC195.2-01 / GAP-ZC193-02** — does the mirror block carry objects
  under a mode-indexed reading of $k$? Currently *space, not inventory*
  (ZC132's category). Note $c(k)\to0$ and $D_{\rm KL}\to0$ ($S_{\rm ind}$,
  Axiom 12) are **different quantities** — shapes agree, no equation joins
  them, no weld made.
- **GAP-ZC192-02** — is the census of allocations closable? Needs a
  derivation of what *form* an allocation can take, turning the census into
  a theorem rather than a search.

**Precedent pair for any "return" claim:** ZC161 (return **with** a map —
$\mathrm{Cl}(4)$ re-enters as the source of the fifteen) versus ZC162 (no
return — the $\{3,7\}$ intersection dissolved into one congruence
$d\equiv3\pmod 4$; the working seven is $2^{d_s}-1$ **at the gauge**, and
that reading was forced by a bridge dying on contact, $64{:}63$ not $4{:}3$).

---

## 8. External-tool discipline (four false confirmations this session)

Results from NotebookLM/GPT are **leads, never load-bearing**. This session
they produced: a fabricated attribution (ZC126 as "flow-rate ratio" — it is
the Collective Rejuvenation Rate); a false "already fixed in v17.1" claim
about BUG-A-DKLBRIDGE; an inversion of ZC161's content (claiming it forces
$d_s=3$ when the source says the construction holds at **every** dimension);
and a "two faces of one object" pairing whose first face
($d_s^2-5d_s-4$) **does not vanish at $d_s=3$**.

**The recurring failure mode:** taking a real, adjacent, already-closed
record and reporting it as covering the new thing. Always check the claimed
anchor against source.

**But:** the arc's whole triangularity result entered from a document three
of whose four substantive claims were wrong. **Check claims one at a time
rather than assessing the source.** An unreliable source is not uniformly
unreliable, and the discipline that separates the two is arithmetic.

---

## 9. Files carried from this session

**Papers:** `CRF_ZC195_0_TheTriangularGrades_v1.tex/.pdf`,
`CRF_ZC195_1_TheFifteenThatWasAlwaysForced_v1.tex/.pdf`,
`CRF_ZC195_2_TheMirrorHalf_v1.tex/.pdf`,
`CRF_ZC192_TheHalvingOfTheBudget_v2.tex/.pdf`,
`CRF_ZC193_TheZeroBetweenTwoScales_v3.tex/.pdf`

**Governance:** `CRF_Complete_Index_v17_30.tex/.pdf`,
`CRF_PWA_Scattered_Knowledge_Note_v3_7.md`,
`CRF_Reference_LexiconLock_v5_1.md`, `CRF_Bug_Register_v2_31.md`,
`CRF_K35_Closure_Record_v1.md`

**Probes:** `zc195_triangular_probe_v2.py`, `zc195_2_mirror_probe.py`,
`zc192_v2_probe.py`

---

*Handoff written July 2026, end of the ZC191–195 arc. One-line summary: the
grade decomposition turned out to carry the framework's own selectors one
per grade, GAP-ZC192-01 closed by reframe, the coupling arc's unread far
half proved to be the grades' mirror beginning at the matter count, and the
governance backlog — Index paste, PWA, LexiconLock, Bug Register — was
cleared.*
