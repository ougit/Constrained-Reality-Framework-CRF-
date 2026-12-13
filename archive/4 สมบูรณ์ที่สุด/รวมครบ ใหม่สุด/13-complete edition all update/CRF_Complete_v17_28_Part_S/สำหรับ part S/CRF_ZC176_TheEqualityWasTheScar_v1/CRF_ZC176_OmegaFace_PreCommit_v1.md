# CRF_ZC176_OmegaFace_PreCommit_v1.md
Written 2026-07-17, BEFORE any probe output is read. (File named
"OmegaFace" to avoid collision with CRF_ZC176_PreCommit_v1.md, which is a
historical instrument of ZC175.)

## THE QUESTION (author's, verbatim spirit)
"node เท่ากันทุกตัวมันไม่ดูผิดปกติกว่าหรอ" — the Omega population in the
arc's wrapper measured CV(Omega) ~ 6% at sweep 400 (std 0.076-0.082 over
5 seeds, <Omega> = 1.32). A framework whose heart is speciation and
node-lifecycle diversity should not casually exhibit a near-uniform
history population. Is this homogeneity (A) a structural property of the
engine family, or (B) an N/g-dependent signal — possibly the mass-face
shadow of a(N,g)?

## MOTIVATING FACT (from already-collected data; framing only, no verdict)
Poisson null: independent firing at equal rates gives CV = 1/sqrt(<N_eff>)
= 1/sqrt(8.8) = 34%. Measured: ~6% — the population is ~5-6x MORE
homogeneous than independent random firing. The homogeneity is dynamical,
not sampling noise. (To be re-verified inside the probe, not assumed.)

## STRUCTURAL FACT (stated before running; constrains design)
In the zc170_tau wrapper family, Phi is a passenger: gain g touches ONLY
the phase sector; P/KL/firing/mass trajectories are IDENTICAL across g at
fixed seed. Therefore std(Omega) CANNOT depend on g in Arm 1 by
construction — any g-dependence test REQUIRES the loop-restored variant
(Arm 2). The B-hypothesis is only falsifiable in Arm 2.

## MECHANISM CANDIDATES (each with a distinct signature)
M-1 (threshold equalizer): firing threshold ~ sqrt(mass) penalizes heavy
  nodes -> negative feedback -> corr(Omega_i, future firing rate) < 0.
M-2 (collective synchronized firing): the F = 0.593 species — firing
  happens in synchronized clusters, equalizing counts collectively;
  signature: cross-node firing-time correlations, and in Arm 2 a
  g-dependence of CV(Omega).
M-3 (refractory quasi-periodicity): Born reset drops a node's KL to ~0;
  Phase-I drift is drift-dominated (#21a: 2*mu*K/sigma^2 = 15.5 >> 1) ->
  each node fires quasi-periodically -> per-node ISI has CV << 1 ->
  sub-Poisson counts without any collective effect.

## PROBE
Arm 1 (canonical wrapper, dynamics verbatim, fresh seeds 2000+i per
  PWA-30): N in {100, 400, 1600} x 3 seeds, 400 sweeps, g = 8 (g
  irrelevant by the structural fact; stated). Record per node: N_eff,
  full firing-time list. Derive: CV(Omega), Fano F_O = Var(N_eff)/<N_eff>,
  per-node ISI CV, corr(Omega at t=200, fires in [200,400]).
Arm 2 (loop-restored VARIANT, only if the ZC171 loop-probe source is
  recoverable verbatim from the arc's research code — PWA-4; otherwise
  Arm 2 is deferred, not improvised): same grid x g in {8, 32}. Derive:
  CV(Omega)(N, g).

## PRE-COMMITTED TESTS
Q1 (sub-Poisson): CONFIRM if F_O < 0.5 at every (N); NULL-DISSOLVE if
  F_O in [0.8, 1.2] everywhere (homogeneity = trivial sampling, the
  observation dissolves); else AMBIGUOUS.
Q2 (M-3 refractory): CONFIRM if median per-node ISI CV < 0.5 at every N;
  KILL if median ISI CV > 0.8 (memoryless-like); else AMBIGUOUS.
Q3 (M-1 equalizer): CONFIRM if corr(Omega, future rate) < -0.10 at every
  N (seed-mean); KILL if |corr| < 0.03 everywhere; else AMBIGUOUS.
Q4 (B-hypothesis, Arm 2 only): CONFIRM-B if CV(Omega) acquires a
  monotone g-trend with |Delta CV(g8->g32)| > 3x seed-sem at N >= 400
  AND the N-trend of CV has one sign at both gains. KILL-B if
  |Delta CV| < 1x seed-sem at every N (the loop does not transmit the
  phase face into mass statistics at this order). Else AMBIGUOUS.

## VERDICT LOGIC (decided now)
- Q1 CONFIRM establishes OBS-ZC176-01 (sub-Poisson Omega population) as
  a real dynamical fact of the family.
- Q2/Q3 apportion it between refractory periodicity and threshold
  feedback; both can be true; report shares, promote neither to
  mechanism-of-a(N,g).
- Q4 CONFIRM-B opens (not closes) HYP-ZC176-01: the mass face carries a
  g-readable shadow; any link to a(N,g) needs its OWN pre-commit.
  Q4 KILL-B: the shadow channel dies; the phase-face arc stands as a
  complete self-contained face (the author's framing: "มุมมองด้านหนึ่ง").
- Author's historical hypothesis (wrapper reduction = chapter-driven,
  kept by habit) is recorded as HYP-HISTORY (unverified; testable against
  V20.3-era documents later); nothing in this probe adjudicates it.
- E4 cap; DEF-RN06 (no CV/Fano value may be matched to corpus constants);
  DEF-ZC175-01 does not apply (no phase-timing measured) but fresh seeds
  are mandatory per PWA-30. Tolerances final. Verdicts read once, after
  both arms (or Arm 1 + deferral note) complete.
