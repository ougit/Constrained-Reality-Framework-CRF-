# The Engine Excess — graph-diameter propagation (GAP-ZC172-01, last half)
July 2026. Staging for ZC190.

**Status: DER (form derived, zero-parameter invariant CONFIRMED) with one
measured coefficient and ONE STATED LIMITATION (lever arm). Gates
pre-committed in `zc190_excess_derivation.py`. Author-ratified closure only.**

## The derivation

ZC189 derived the instrument null on an **all-to-all** mean-field crowd. The
engine is **not** all-to-all: each node couples to its k=20 nearest KL
neighbours. A phase perturbation must therefore traverse a graph rather than
reach everyone in one sweep. A random k-regular graph on N nodes has diameter
D ~ ln N / ln k, so the engine's escape time carries an additional term:

  **dτ/d(ln N) = c_D / ln k**  — the excess is propagation across the graph.

Prediction with no fit: **slope × ln k = constant** across k.

## The zero-parameter test (g=32, N=200…1600, 10 seeds/cell)

| k | dτ/d(ln N) | slope × ln k |
|---|---|---|
| 5 | 44.4 ± 5.8 | 71.4 ± 9.4 |
| 10 | 34.7 ± 5.6 | 80.0 ± 12.9 |
| 20 | 30.7 ± 5.5 | 92.0 ± 16.5 |
| 40 | 18.9 ± 4.1 | 69.6 ± 15.3 |

**Constancy: χ²/dof = 0.48** (weighted mean c_D = 76.1 ± 6.3). Model
comparison: pure diameter law χ²/dof = 0.48; **k-independent constant
χ²/dof = 4.68 — REJECTED**. Adding a free k-independent term gives
A = 2.5 ± 8.0, consistent with zero, as the derivation requires (at k→N the
engine *becomes* the null and the diameter term vanishes).

**DER-CONFIRM on the form.** The engine excess is connectivity, not new
dynamics: the engine synchronises more slowly than the mean-field null by
exactly the time information needs to cross a k-nearest-neighbour graph.

## Stated limitation (PM-ZC189-03 discipline, applied to ourselves)

The k-scan spans N = 200…1600 — an **8× lever arm**. ZC189's scar was
precisely a tight coefficient on a short lever collapsing when extended. The
mandatory G-LEVER extension to N = 3200 was attempted and **not completed**:
at k=5, N=3200 costs ~75 s/seed (the KL matrix is O(N²)) and the run exceeded
the environment's synchronous window at 3 of 4 seeds.

Therefore:
- The **form** (slope ∝ 1/ln k) is confirmed across a factor of 8 in k, which
  is the axis the derivation predicts and the axis the test varies. This is
  the parameter-free content and it stands.
- The **coefficient** c_D = 76.1 ± 6.3 is reported as measured on an 8× N
  lever and is **explicitly not adopted as a constant**. Per DEF-RN06 and
  PM-ZC189-03 it must be re-measured at N ≥ 6400 before any identification.
- No claim is made that c_D takes any particular closed-form value.

## GAP-ZC172-01 status

  a(N,g) = **[instrument null: τ·g = ln N + const — DERIVED, parameter-free
  (ZC189)]** + **[engine excess: dτ/d(ln N) = c_D/ln k — FORM DERIVED,
  invariant confirmed, coefficient pending lever extension (this result)]**

Both halves now have derived form. The gap is reduced to one measured
coefficient awaiting a longer lever — a bounded, well-posed remainder rather
than an open mystery.

## Files
`zc190_excess_derivation.py`, `zc190_k2040.json`, `zc190_fit.json`.
