# α = 1/2 — the a(N,g) null is parameter-free (GAP-ZC172-01, null half CLOSED)
July 2026, session 2 close. Staging for ZC189.

**Status: DER, zero free parameters, confirmed at three couplings. Gates
pre-committed in `zc189_alpha_derivation.py`. Engine-free (pure mean-field
Kuramoto). Closure proposal author-ratified only.**

## The derivation (complete)

At small r the mean-field map gives dr/ds = (g/2)·r, so climb time from seed
r₀ to threshold is s = (2/g)·ln(r_thr/r₀). A uniform start puts r₀ on the
incoherent floor, r₀ ~ N^(−1/2). Therefore

  **τ_escape · g = ln N + const**,  i.e. A·g = 1 exactly (α = 1/2).

## Confirmation (N = 400 … 409,600; 1000× range)

| g | A·g measured | predicted |
|---|---|---|
| 0.04 | 1.062 ± 0.065 | 1.000 |
| 0.08 | 0.965 ± 0.069 | 1.000 |
| 0.16 | 1.101 ± 0.068 | 1.000 |

All three consistent with 1.000. **DER-CONFIRM.**

## The scar that mattered: PM-ZC189-03 (finite-range exponent illusion)

Fitted over N = 400–25600 only, the same law returned A·g = 0.715 ± 0.009 — a
tight, reproducible, *wrong* constant, which invited an exponent α = 0.357 and
a "noise-lifted climb" story. Extending to N = 409,600 (16× further) collapsed
it to 1.000. The 0.715 was the constant term B masquerading as slope over a
short lever arm.

**Discriminator:** a power-law exponent fitted over <2 decades is not a
measurement of the exponent, however small its error bar. The error bar reports
scatter about the assumed form, not the form's validity. Before adopting any
exponent, extend the lever arm until the fitted value stops moving. DEF-RN06
saved this one: 0.715 was near 2/e = 0.736 and 3/4, and welding it to either
would have hard-coded a finite-range artifact into the corpus.

## GAP-ZC172-01 status

  a(N,g) = **[null: (1/g)·ln N + const — DERIVED, parameter-free]**
         + [engine excess: slope ≈0.74/ln N at g=32, ~2σ — OPEN]

The null half is closed. The residual engine excess is the sole remaining
target, now cleanly separable by subtracting a known law.

## Files
`zc189_alpha_derivation.py`, `zc189_alpha_taus.json`, `zc189_alpha_windows.json`,
`zc189_alpha_final.json`.
