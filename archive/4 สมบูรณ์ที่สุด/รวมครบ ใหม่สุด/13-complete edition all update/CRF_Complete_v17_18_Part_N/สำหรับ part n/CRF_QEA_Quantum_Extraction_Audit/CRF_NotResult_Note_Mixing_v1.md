# CRF NOT-Result Note — Mixing Sector (CKM) from ℤ₁₅ Structure — v1
### Surfaced by Shadow Council (June 2026, post-ZC106 frontier-scan session)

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

*CRF NOT-Result Note — Mixing Sector v1 — June 2026. Companion to
CRF_Bug_Register_v1.md. Records a probed-and-ruled-out frontier; opens/closes no
GAP and is not a paper.*
