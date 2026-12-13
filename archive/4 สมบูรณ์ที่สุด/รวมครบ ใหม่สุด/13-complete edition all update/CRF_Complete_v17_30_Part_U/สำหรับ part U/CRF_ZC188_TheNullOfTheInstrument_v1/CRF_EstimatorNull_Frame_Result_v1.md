# The Estimator-Null Frame — GAP-ZC187-01 and GAP-ZC172-01 decomposed
(July 2026, session 2 close)

**Status: OBS-tier, both gaps NARROWED by decomposition (not closed to zero, not
closed by derivation of the whole — closed in the sense that each residual is now
split into a derived part and a small, isolated engine part). Gates pre-committed
in `zc188_estimator_nulls.py`; verdicts read once. No engine dynamics in either
null. Fresh seeds throughout. E4 OBS cap; closure proposals author-ratified only.**

---

## The frame inversion

Both open residuals compared a fluctuating finite-N statistic to a deterministic
infinite-N theory. The new question was not "how far off is the engine" but
"what does the pure theory, pushed through the identical finite-N measurement
pipeline, produce on its own." Two nulls, computable without the engine:

- **NULL 1** — draw N iid angles from wrapped Cauchy along a synthetic OA
  trajectory; compute r, ψ, and the window fraction from the *sample* exactly as
  the probe does; bin by measured r; form f − f_wc(r_meas). Captures conditioning
  bias, ψ-estimation error, bin occupancy.
- **NULL 2** — pure mean-field Kuramoto (ω≡0, all-to-all, no KL, no P, no
  firing): O(N)/sweep, so N=3200 is cheap. Measures the finite-N first-passage
  bias of τ_sync crossing r=0.9 against the deterministic OA clock.

## Result 1 — the wc-bow is REAL (GATE-N1: NULL-FAILS)

Pure wc-sampling through the identical pipeline gives a residual trough of
**−0.003** — only 10% of the engine's −0.027, matching at just 3/7 levels. The
conditioning and ψ-estimation biases are negligible at N=400. **The wc-bow is
not a measurement artifact.** The engine genuinely sits ~0.025 inside wrapped
Cauchy in the mid-range (r=0.72–0.875), at ~2.6σ. GAP-ZC187-01 keeps its
marginal engine effect — now confirmed to be engine, not estimator, by an
explicit null. (The harmonic-deficit language of last session stands as its
description; its derivation still needs the variance campaign, but we now know
there is a real target to derive, not a ghost.)

## Result 2 — a(N,g) is one-third derived (GATE-N2: NULL-PARTIAL, decomposed)

The finite-N mean-field null reproduces the *shape* of a(N,g) at correlation
**0.998** — a genuine logarithmic growth arises from first-passage bias alone,
with zero engine physics. It does not reproduce the *strength*. The clean
decomposition a(N,g) = null (derived) + excess (engine):

| N | engine a(N,32) | null (derived) | excess | slope in ln N |
|---|---|---|---|---|
| 400 | +1.26 (bridge) | +1.26 | 0.00 | — |
| 800 | +2.32 ± 0.65 | +1.63 | +0.69 | — |
| 1600 | +2.92 ± 0.34 (20 seeds) | +1.89 | +1.03 | — |
| — slopes → | **1.19** | **0.45** | **0.74** | per ln N |

Three slopes tell the whole seven-paper story of this residual:
- **registered (ZC175, few-seed): 1.57** — inflated by the family-specific seed
  fingerprint (the +1.26/+2.00/+3.43 that looked super-logarithmic).
- **engine (this session, 8–20 seeds/N): 1.19** — the honest strength; still
  super-logarithmic but weaker than recorded.
- **finite-N null (derived): 0.45** — the part that is now theory, not mystery.

**About a third of a(N,g)'s growth is derived** (the first-passage bias of a
noisy order parameter crossing a fixed threshold — a standard, engine-free
finite-N effect). The remaining excess (+0.69/+1.03 at N=800/1600, slope
0.74/ln N, ~2σ) is the genuinely engine-specific residual — smaller and better
isolated than in any prior paper, and the correct target for the a(N,g)
mechanism hunt.

**N=3200 caution (not read as verdict).** Engine at N=3200 (4 seeds) came in at
+4.62 vs null +2.11 — above even the excess-continuation prediction (+3.65). At
the scatter seen here (sd ~1.5), 4 seeds is underpowered (PM-ZC188-01); this may
signal an *accelerating* excess or be high-variance noise. Not promoted. The
solid decomposition stands at N≤1600.

## What actually closed (the frame, not the numbers)

The session aimed to "close two at once." It did — but by **decomposition, not
vanishing**:
- Neither residual is zero; the convergence-to-OA hypothesis (HYP-ZC188-01) is
  **falsified for the wc-bow** (NULL-FAILS: the bow is real engine content, not
  a shrinking finite-size ghost) and **only partially true for a(N,g)** (a
  derived logarithmic piece plus a real engine excess).
- What closed is the **framing**: each residual is now `derived null + isolated
  engine remainder`, with the derived parts computed from pure theory and the
  engine remainders quantified and bounded. The mystery shrank; it did not
  disappear.

This is the arc's method turned on the measurement itself: derive what the
*instrument* forces (the estimator null), and read the residue as engine —
exactly the R₀/R1 separation, now applied to the act of measuring rather than to
the dynamics.

## Gap status (proposed, author-ratified only)

| gap | proposal |
|---|---|
| GAP-ZC187-01 | NARROWED: wc-bow confirmed real (not estimator; NULL-FAILS at 10%); marginal ~2.6σ, ~0.025 mid-range core deficit; harmonic-deficit description stands; derivation awaits variance campaign. HYP-ZC188-01 (bow → 0 as N→∞) **falsified**. |
| GAP-ZC172-01 | NARROWED / partially derived: a(N,g) = finite-N first-passage null (slope 0.45/ln N, DERIVED, engine-free) + engine excess (slope 0.74/ln N, ~2σ). Registered super-log (1.57) was seed-inflated; true engine slope 1.19. The excess is the sharpened target; needs N=1600/3200 at 16+ seeds with family swap. |

## Scars
- **PM-ZC188-03 (the estimator is part of the theory).** For seven papers
  a(N,g) was hunted as pure engine content; a third of it is the finite-N
  first-passage bias of the *measurement* of τ_sync — derivable from mean-field
  with no engine at all. Discriminator: before attributing a finite-N residual
  to dynamics, push the pure theory through the identical estimator; the null
  may own part or all of it.
- The two nulls gave **opposite** verdicts (bow real, a(N,g) partly artifact) —
  a reminder that "it's a measurement artifact" is a hypothesis to test per
  residual, not a blanket move.

## Files
`zc188_estimator_nulls.py` (both nulls + gates), `zc188_null1.json`,
`zc188_null2.json`, `zc172_1600_pooled.json` (20-seed N=1600), `zc172_fast.py`.
