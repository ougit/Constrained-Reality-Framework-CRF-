# GIFT OBSERVATION (candidate) — ε₀ family spread across Parts E/F/G

**Status:** CANDIDATE OBSERVATION ONLY. Not a FIND, not a CONJ, not integrated
into any .tex. Surfaced as a side-effect of the v17.16 Communication-Layer
retrofit (the cross-Part bird's-eye reading). Logged for Ougit to triage per
"probes before papers" and "AI confidence ≠ reliability signal".

## What the bird's-eye view showed
Scanning every `0.0075xx` literal in the three source Parts:

| value     | appears in (count)                        | likely identity (UNVERIFIED) |
|-----------|-------------------------------------------|------------------------------|
| 0.007538  | Part G ZC45 (5×)                          | chain-formula value; PM-ZC45-01 calls it the inherited Wald residual (GAP-ZC42-02) |
| 0.007542  | Part F ZC38-02 (2×)                        | bracketing midpoint (path A/B mean) |
| 0.007548  | Part E (1×)                               | ??? not obviously a named rung |
| 0.007551  | Part E (4×)                               | near ε_can 0.007550 |
| 0.007553  | Part E ZC37/38 (31×)                      | the dominant "canonical" working value |
| 0.007580  | Part E (4×)                               | ??? not obviously a named rung |
| 0.007593  | Part F ZC38-02 (1×)                        | path-B (wave side) bracket endpoint |
| 0.007599  | Part E (10×)                              | ε_univ |

Spread min→max = 0.000061 (≈0.81%).

## Why it might matter (the WHY, not the WHAT)
The known canonical lattice in memory has THREE rungs
(ε_univ 0.007599 / ε_SC 0.007605 / ε_can 0.007550). But the source corpus for
E/F/G shows EIGHT working values, and at least two of them (0.007548, 0.007580)
do not map cleanly onto those three rungs. Either:
  (a) they are already-named residuals/brackets (e.g. the Wald residual, the
      path-A/B endpoints) — in which case the lattice is fine and this is just
      bookkeeping that the retrofit made visible; OR
  (b) the lattice is under-counted and there are intermediate structural values
      that were never registered as atomic units.

The honest move is NOT to guess which. (a) is the null hypothesis and is the
likely answer for most of the eight.

## Suggested probe (IF worth Ougit's time)
A small Python script that, for each of the eight values, recomputes it from
T-canonical constants via the candidate route (R0 canon = |I_eff−ln2|;
chain-formula = 2n K*²/((n−1)eF); bracketing endpoints A/B; sector-specific
d_s/n_m vs n_m/d_s prefactors) and reports which route reproduces it to machine
precision. Anything that NO route reproduces is the real anomaly worth a paper;
anything that a known route reproduces is closed as bookkeeping.

## Cross-domain discipline reminder (PWA-7)
Keep physics-domain ε floors (TLS, Spontaneous Mode) separate from any
mind-domain weight; do not conflate while classifying.
