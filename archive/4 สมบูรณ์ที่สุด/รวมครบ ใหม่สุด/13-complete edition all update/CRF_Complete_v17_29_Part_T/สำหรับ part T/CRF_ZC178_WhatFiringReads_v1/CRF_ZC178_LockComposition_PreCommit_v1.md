# CRF_ZC178_LockComposition_PreCommit_v1.md
Written 2026-07-19, BEFORE any probe output is read. Tolerances final.

## CONTEXT (what is settled, what this tests)
Settled by ZC177 (run log 2026-07-18): f_12 read at the firing instant is
LOCKED (median 1.5023, CV 5.8%, n=6825 events, stationary) and does NOT
track d_s/2 (flat to 0.009 while d_s moves 0.512; corr -0.12; KILL-Q3).
Settled by the pedigree close (this session, source-verified): the phrase
"f_12 = d_s/2" was born as a LABEL. The derivation content (WaveDeriv v2,
CRF_21_Gaps_ab) is the dimension-free sub-threshold value: K_eff < K_c is
structural, phases at fire ~uniform, Var[cos] = 1/2, f_12 = 3/2. The label
"d_s/2" was attached at CRF_21_Final_v2 (chain step 1, marked "Derived")
and propagated by CRF_V20_4_Paper as "the Kuramoto prediction". There is
therefore NO independent geometric lineage through f_12 in the corpus.
Independent geometric touchpoints that DO exist and are NOT tested here:
K3 ((H_a+H_b)/2 = sqrt(d_s), FourFixedPoints/PatternMining) and the
Delta-beta-per-dimension reading (ThreePhase). Whether geometry appears in
the PRICE beta is the live question this probe decides.

## QUESTIONS AND MECHANISM CANDIDATES (stated before data)

### Q-A: composition of the lock
Measure phi_var(fire) and psi_grad(fire) SEPARATELY (engine log columns 2
and 3), crystallised tier (mass > 2.0), per dim.
  A-1 (uniform-phase): phi_var(fire) ~ 0.500 at every dim; psi_grad(fire)
      ~ 0.002; the product 1.502 is phase alone. Firing reads a locally
      still-unordered neighbourhood; the field-level correction
      -sqrt(d_s)/n^2 (WaveDeriv v2) is a population effect absent at fire.
  A-2 (WaveDeriv-v2-at-fire): phi_var(fire) ~ 1/2 - sqrt(d_s)/n^2 (0.4729
      at dim 8) and psi_grad(fire) in [0.015, 0.045], product 1.502 by
      partial cancellation; geometry present in the components.
  A-3 (conspiracy): components vary with dim but the product stays flat.
      Fine-tuning signature -> PWA-24 instrument audit before any physics
      reading.
Gates (per dim with >= 500 crystallised events, pooled over seeds):
  CONFIRM-A1: |median phi_var(fire) - 0.500| < 0.010 at ALL qualifying
    dims AND median psi_grad(fire) < 0.010.
  CONFIRM-A2: |median phi_var(fire) - (1/2 - sqrt(d_s)/n^2)| < 0.005 at
    dim 8 AND median psi_grad(fire) in [0.015, 0.045].
  FLAG-A3: per-dim spread of median phi_var(fire) > 5x per-dim spread of
    median f_12(fire).
  Else AMBIGUOUS.
Recorded, NOT gating: the WaveDeriv v2 cancellation condition at fire,
  psi_grad*(1+phi_var) vs d_s/2 - 1 - phi_var, evaluated per dim.

### Q-B: is geometry in the price? (the beta n-scan)
Per-event beta (engine log column 7), crystallised tier, per dim. Three
predictions, all declared now:
  P-phase  : |beta| = f_12(fire)/ln 2 = 2.168 (using ZC177's 1.5023),
             FLAT across dims.
  P-geom   : |beta| = d_s/(2 ln 2) using each run's own measured d_s;
             with ZC177-era values approx 2.16 / 1.99 / 1.87 at dims
             8/10/12.
  P-energy : |beta| = 2 n^2 K*(n)/(n-1), K*(n) = 1 - e^{-1/n} (K1/K2 +
             Wald + energy conservation): 2.148 / 2.115 / 2.093.
Gates (median |beta_ev| over crystallised events, per dim, pooled seeds):
  CONFIRM-GEOM: corr(median|beta|, d_s/(2 ln 2)) > 0.8 across dims AND
    mean absolute deviation < 0.08.
  KILL-GEOM: median|beta| flat (spread < 0.06) while d_s/(2 ln 2) spans
    > 0.25 across dims.
  Else AMBIGUOUS.
  Phase-vs-energy: predictions differ by <= 3.5%, likely inside
    engine-era scatter; declared now as probably UNDECIDABLE on this
    instrument; will be reported, never forced.
  Instrument guard (PWA-24): beta_ev is nan when |Delta Omega| < 1e-6.
    If > 30% of crystallised events are nan at any dim, audit before
    reading any Q-B verdict at that dim.

### Q-C: the F ledger clash (0.593 vs 1.502)
Two corpus quantities both claim to be "F at fire": F_implied = 0.593
(#21 Full, V20.3, from AGGREGATE beta_sim/beta_{H,m}) and f_12(fire) =
1.502 (ZC177, per-event product). Same-log test: from the V20.5 tier log
compute per event
  F_led,ev = beta_ev * kappa / [H_a,ev ln(1+m+kappa) - H_b,ev ln(1+m)]
using logged H_before (col 0), H_after (col 1), mass (col 4), and compare
its distribution with f_12,ev (col 6) event by event.
Gates:
  CONFIRM-LEDGER (aggregation artefact): median(F_led,ev / f_12,ev) in
    [0.80, 1.25] -> 0.593 was a mean-of-ratios / covariance artefact
    (same species as the March covariance correction in
    CRF_21_Closure); the clash dissolves; ZC177 and #21 Full reconciled.
  CONFIRM-SUPPRESS: median ratio in [0.40, 0.70] consistently across
    seeds -> the suppression is real at event level; since the identity
    Delta IDV = F * bracket is exact-by-construction in the engine, a
    real event-level mismatch means the ledger and the log disagree
    about what enters beta_ev -> PWA-24 audit, no physics verdict.
  Else AMBIGUOUS.

## INSTRUMENT
CRF_Hybrid_V20_5.py, dynamics VERBATIM. All quantities from the engine's
own tier_events log (columns 0-8); no measurement code added. Grid:
dim in {8, 10, 12}, N = 500, 550 sweeps, fresh seeds {4000, 4001, 4002}
(PWA-30; the 3000-family is spent on ZC177). Optional budget cell: dim 6
at 1200 sweeps, seed 4000, reported separately and never gating (ZC177
found 2 events at 550 sweeps). Crystallised tier = mass > 2.0 throughout.

## VERDICT LOGIC (decided now)
- A-1 + KILL-GEOM: the lock is a phase-regime constant and geometry is
  absent from the price at this layer; the "d_s" in the f_12 route of
  beta = d_s/(2 ln 2) is a label at every step; the geometric entry via
  K3 (entropy channel) remains open and requires its own pre-commit.
- A-2 + CONFIRM-GEOM: geometry present in both composition and price;
  a genuine two-lineage convergence candidate at n = 8 revives (the
  single-door reading), promotable only under a later E4 test.
- Mixed outcomes: record per-question OBS; no cross-question inference.
- Q-C resolves independently of Q-A/Q-B and is read last.
- E4 cap: single engine family; nothing promoted past OBS.
- DEF-RN06: no numerical-proximity matches beyond the tests declared
  above; in particular no matching of any measured value to phi, 1.527,
  or corpus constants.
- No verdict read until the full grid completes. Tolerances final.
