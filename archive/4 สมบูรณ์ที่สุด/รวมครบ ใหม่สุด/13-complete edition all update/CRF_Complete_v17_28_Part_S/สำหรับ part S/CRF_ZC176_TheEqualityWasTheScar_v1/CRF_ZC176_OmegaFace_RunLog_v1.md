# ZC176 OMEGA-FACE RUN LOG v1 — vs CRF_ZC176_OmegaFace_PreCommit_v1.md
Date 2026-07-17. Dynamics verbatim from zc171_loop.run (Arm1 'count' =
canonical; Arm2 'coherence' = the V18-style restored Phi->mass loop, source
recovered from the arc research code — PWA-4 satisfied, Arm 2 NOT
improvised). Fresh seeds 2000+i (PWA-30). Verdicts read once after both
arms complete; no tolerance widened.

## Arm 1 (canonical mass = 1 + kappa*local_time)
  N=100 : CV(Omega)=0.045  Fano=0.024  ISIcv~0.39  corr(Om,future)=-0.62
  N=400 : CV=0.054  Fano=0.027  ISIcv~0.37  corr=-0.66
  N=1600: CV=0.069  Fano=0.033  ISIcv~0.35  corr=-0.54

Q1 (sub-Poisson): CONFIRM. Fano = 0.024-0.033 << 0.5 at every N; the
  population is ~30x more homogeneous than independent firing (Poisson
  Fano=1). The near-uniform Omega is a REAL dynamical fact, not sampling.
Q2 (refractory M-3): CONFIRM. median per-node ISI CV ~ 0.35-0.40 < 0.5
  at every N -> nodes fire quasi-periodically (drift-dominated Phase I,
  consistent with #21a's 2muK/sigma^2 = 15.5 >> 1). Clock-like, not
  memoryless.
Q3 (threshold equalizer M-1): CONFIRM. corr(Omega@200, fires@[200,400])
  = -0.50 to -0.69 < -0.10 at every N -> heavy nodes fire LESS after,
  the sqrt(mass) threshold is a genuine negative-feedback equalizer.
=> OBS-ZC176-01: canonical Omega population is strongly sub-Poisson,
   produced BOTH by refractory quasi-periodicity AND by mass-threshold
   negative feedback (both mechanisms confirmed, neither promoted to
   sole cause). The homogeneity the author flagged is real and MECHANISED.

## Arm 2 (coherence mass = 1 + kappa*sum cos(dPhi)*D_KL — restored loop)
  g=8 : CV(Om) N100:1.196  N400:1.437  N1600:1.638
  g=32: CV(Om) N100:0.695  N400:1.136  N1600:1.715
  Fano ~ 120-186 (vs ~0.03 canonical); ISIcv ~ 1.1-1.4 (memoryless-like);
  corr(Om,future) = +0.72..+0.91 (POSITIVE — rich-get-richer).

THE INVERSION (the headline): restoring the Phi->mass loop flips every
  Arm-1 sign. Canonical: sub-Poisson (Fano 0.03), negative feedback
  (corr -0.6), clock-like (ISIcv 0.37). Loop: super-Poisson by ~4000x
  (Fano ~140), POSITIVE feedback (corr +0.85), bursty (ISIcv ~1.2). The
  coherence loop is a rich-get-richer amplifier: coherent nodes gain
  mass, mass eases nothing (it enters only threshold via sqrt), but the
  coherence accumulator w compounds -> runaway heterogeneity. This is
  what the arc's engines LOST when V20.3 replaced the loop with a counter
  (HYP-ZC171-01), and it is why the wrapper population looks uniform.

Q4 (B-hypothesis: does the mass face carry a g-readable shadow?):
  Delta CV(g8->g32): N100 +0.50 (6.7x sem), N400 +0.30 (12.6x sem),
  N1600 -0.08 (1.1x sem). A REAL g-dependence exists (CONFIRM at
  N<=400) but the N-trend of CV has OPPOSITE signs at the two gains:
  g8 CV rises then the gap closes; g32 CV rises faster and CROSSES.
  Pre-commit Q4 CONFIRM-B required one sign at both gains -> NOT met.
  Verdict: Q4 = AMBIGUOUS (real g-signal, inconsistent N-structure).

## NET (honest ledger)
1. The author's instinct was correct: node uniformity in the wrapper is
   NOT normal to CRF. It is an artifact of the SEVERED loop (count mass).
   The framework's heart -- history/mass diversity, speciation -- lives
   in the coherence loop, which the measurement wrapper does not run.
2. This does NOT damage ZC170-175: those measure phase-face sync timing,
   where Phi is the driver and mass enters only weakly (sqrt in
   threshold). The endgame law DER-ZC174-01 is phase-face and untouched.
   Confirmed by design: Arm-1 Phi trajectories are gain-invariant.
3. The B-channel (mass face shadowing a(N,g)) is REAL but not cleanly
   g-monotone -> HYP-ZC176-01 OPENED, not confirmed: the loop couples
   phase coherence into mass statistics (Q4 shows g touches CV), but the
   link to a(N,g) needs its own pre-commit and the loop-restored engine
   as instrument. This is a concrete forward door, exactly the author's
   "back door into a(N,g)".
4. HYP-HISTORY (author's "chapter didn't need it, kept by habit"):
   consistent with the evidence -- the wrapper family is a phase-face
   instrument that never needed coherence mass -- but NOT adjudicated
   here (needs V20.3-era document trail). Recorded, unverified.

## Proposed atomic/status (governance step, Part S):
- OBS-ZC176-01 (canonical Omega sub-Poisson; dual mechanism) — Measured.
- OBS-ZC176-02 (loop restores super-Poisson rich-get-richer; full sign
  inversion of Fano/corr/ISIcv) — Measured.
- HYP-ZC176-01 (mass-face g-shadow of a(N,g); Q4 real but non-monotone)
  — HYP, own pre-commit required.
- Annotation to HYP-ZC171-01: the severed loop's cost is now quantified
  on the Omega face (Fano 0.03 vs ~140), not only the phase face.
