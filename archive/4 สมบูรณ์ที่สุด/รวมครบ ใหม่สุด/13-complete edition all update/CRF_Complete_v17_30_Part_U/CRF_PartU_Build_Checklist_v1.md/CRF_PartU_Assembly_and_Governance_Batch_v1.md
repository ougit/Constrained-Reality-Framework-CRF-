# Part U Assembly Plan + Governance Batch — closing the ZC183–190 arc
July 2026. **All items PROPOSED; gap verdicts and ratifications are the
author's, not the machine's (standing rule).**

---

## 1. Part U structure (proposed)

Eight papers, three natural groupings, following the Part T pattern
(`\part{Title (ZCxxx–yyy)}` + Synthesis + Cross-Part Map + Closing):

| Part | papers | title (proposed) | the through-line |
|---|---|---|---|
| **LXXXII** | ZC183–185 | **The Bridge and the Angles** | face individuation, the orphan reader, and the collection of the d_s=3 selector family; GAP-ZC183-01 closed by THM |
| **LXXXIII** | ZC186–187 | **Naming the Family** | the reader coefficient derived; then the shape that looked like a deformation turns out to be membership of the correct manifold |
| **LXXXIV** | ZC188–190 | **What the Instrument Owes** | the estimator null; the escape law; the graph crossing — a residual returned, piece by piece, to places that are not the engine |

**Part U Synthesis** — the arc's single finding, stated once: across eight
papers the corpus's open residuals were pursued and, in every case, their
derivable share grew and their engine-specific share shrank. Three named
layers now exist where two did before (R₀ / R1 / instrument), and the third
was discovered by asking what the *measurement* forces.

**Cross-Part Connection Map** — ZC183–190 against Parts A/B (the pre-ZC
ancestry now primary-anchored), N (κ-block), O (GeomLock lineage, ZC123
mechanism clause), S (ZC175 a(N,g), ZC176 census), T (ZC177–182).

---

## 2. Governance batch (for ratification)

### 2a. Gap transitions asserted (each needs a line anchor at integration)

| gap | before → after | by | successor |
|---|---|---|---|
| GAP-ZC183-01 | Open → **CLOSED** | ZC185 (THM-ZC185-01) | — |
| GAP-ZC183-02 | Open → **REFRAMED** | ZC184 | GAP-ZC184-01 |
| GAP-ZC157-01 | Open → **ADVANCED** | ZC185 (THM-ZC185-02) | — |
| GAP-ZC184-01 | new → **HALF-CLOSED** | ZC186 (DER-ZC186-01) | GAP-ZC186-01 |
| GAP-ZC186-01 | Open → **CLOSED by reframe + derivation** | ZC187 (DER-ZC187-01) | GAP-ZC187-01 |
| GAP-ZC187-01 | new → **NARROWED** (real, ~2.6σ, not estimator) | ZC188 (OBS-ZC188-01) | — |
| GAP-ZC172-01 | Open → **DECOMPOSED** → **both halves derived in form** | ZC188/189/190 | one coefficient pending lever |
| ZC183 Q3 | INCONCLUSIVE → RESOLVED (SATURATED) | ZC184 | — |

### 2b. New atomic units (ZC187–190)

DER-ZC187-01, DER-ZC189-01, DER-ZC190-01; OBS-ZC187-01/02/03,
OBS-ZC188-01/02/03, OBS-ZC189-01/02, OBS-ZC190-01/02;
HYP-ZC188-01 (**falsified**, recorded as such).

### 2c. Scars for the Bug Register (v2.29)

PM-ZC187-01/02/03/04 · PM-ZC188-01/02/03 · PM-ZC189-01/02/03 ·
PM-ZC190-01/02 — thirteen entries, each with its discriminator. The three
that generalise beyond their paper and are proposed as **standing rules**:

- **PM-ZC188-03** — assume an instrument component in every finite-size
  residual until a null rules it out.
- **PM-ZC189-03** — an exponent or coefficient fitted over under ~2 decades
  is not measured, however tight its error bar.
- **PM-ZC188-01** — before reading any N- or g-trend as structure, hold N
  fixed and swap the seed family.

### 2d. Forward Corrections carried to Part level

- **ZC186 FC-1** (leptokurtic, not tail-trimmed) — applied in ZC186 v2.
- **ZC186 FC-2** (reference family: von Mises → wrapped Cauchy; engine is ON
  the manifold) — applied in ZC186 v2.
- **ZC175 note (proposed):** the registered a(N,g) slope 1.57 is decomposed,
  not corrected — measured values stand; the excess over the honest 1.19 is
  attributed to seed-family inflation and documented (ZC188 OBS-03).

### 2e. Manifest / instrument registry

- **New category proposed: "Null Generator (non-dynamic instrument)"** with
  three entries (wrapped-Cauchy pipeline null; mean-field Kuramoto null;
  kNN graph-diameter counter). Standing obligation: output may only be
  subtracted from or compared to engine output, never promoted as engine
  content; each header must declare exactly which canonical dynamics it omits.
- `zc172_fast.py` is **not** a null generator — it is canonical dynamics with
  a stopping rule, and needs a bridge check if used beyond τ_sync.
- Canonical engine V23.0: **no upgrade required** (see Simulator Status Report).

---

## 3. The zero-free-parameter question — RESOLVED against source

The author asked whether free parameters have slipped in. Traced to primary
source this session (Part A, Part S):

| constant | pedigree (witness) | verified |
|---|---|---|
| **I_eff = 0.7007** | Part A L1487–1491 (EIC §): **SINDy inference** from the emergence toy model; used as *confirmation* of α = ln 2 (gap 1.1%) | measured quantity, not a set parameter |
| **ε₀ = 0.0075528** | = \|I_eff − ln 2\| — the **Instability Floor**, the gap itself (Part A L1489) | 0.0075528 ✓ |
| **D₀ = 0.9403** | Part A L2957 **Identity 1: D₀ = 1 − n·ε₀**; also D₀ = n(1−e^{−1/n}) (L572); formally D₀ = 1 + n(ln 2 − I_eff) | 1−8(0.00755) = 0.93958, gap 0.077% ✓; n(1−e^{−1/n}) = 0.94002, gap 0.029% ✓ |
| **κ = 0.15** | Part S L2013: **√3·ln 2/8 = 0.15007**, "derived from δ" (K7, pinned) | 0.15007 ✓ |
| protection | Part S L6617: *"Both enter the engines verbatim; neither is refitted anywhere in this Part"* | standing no-refit clause |
| k = 20, gain, 0.05 | declared modelling choices; ZC190 varies k deliberately as a probe axis | declared, not claimed |

**Result: none of the engine's constants is a free parameter.** All three
dynamics constants reduce to **ln 2** and **n = 8**. Part A states the
significance of Identity 1 itself: it is *"the first equation in CRF that
unifies EIC (ε₀) with SO(3) (n = 8)... Two derivation tracks, previously
separate, meet here."* The T-canonical core (3d_s = 2^{d_s}+1, |ℤ₁₅| = 15,
φ(15) = 8) is arithmetic identity and has no room for a hidden parameter.

**NEEDS-PEDIGREE is withdrawn for I_eff and D₀** — both now have witnesses
(Part A L1487, L2957, L572). The tag remains available for Phase 2 as a
category, with no current entries at the engine level.

**What is actually missing** is not soundness but **locatability**: the check
above took four searches and was never recorded. Phase 2's product is a
constants ledger where every number in the corpus answers "where do you come
from?" with a file:line, on demand.

**The honest framing.** A free parameter did enter this arc — from the
machine's own hand, two papers ago: 0.715 ± 0.009, tight, consistent across
three couplings, near 2/e, and wrong. It was stopped by DEF-RN06, a rule the
author wrote in advance, not by anyone's vigilance in the moment. That is the
right lesson: the corpus's protection is structural and it works. Phase 2 does
not prove absence — it makes every number answerable.

## 4. Immediate next actions (author's call)

1. Ratify the gap transitions above (line anchors after integration).
2. Approve Part U groupings and titles, or amend.
3. Approve the three standing-rule promotions (2c).
4. Approve the Null Generator registry category (2e).
5. Green-light Phase 2 (constants ledger + five-tag classification sweep),
   starting with Part T — the largest body of simulator results never checked
   against the instrument-layer standard.
