# CRF_ZC178_RunLog_v1.md — vs CRF_ZC178_LockComposition_PreCommit_v1.md
Date 2026-07-19. Instrument: CRF_Hybrid_V20_5.py, dynamics VERBATIM; all
quantities from the engine's own tier_events log (columns 0-8), audited
before the run (PWA-24): column layout confirmed; beta_ev nan-guard at
|dOmega|<1e-6 confirmed; idv_before (V_int) confirmed computed with the
SAME sweep's phi_var/psi_grad (source line 178). Fresh seeds 4000+i
(PWA-30). Grid dim {8,10,12} x seeds {4000,4001,4002}, N=500, 550 sweeps;
optional budget cell dim 6, seed 4000, 1200 sweeps (reported separately,
never gating). Verdicts read once after the grid completed (PWA-19).

## RAW GRID (crystallised tier, mass > 2.0; medians pooled per dim)

dim  8: n=6987   phi_var=0.4765  psi_grad=0.01757  f12=1.5047
        |beta|=2.2592  nan=0.000  ds_late=3.053  F_led/f12=1.0000
        seeds: pv .4765/.4768/.4685  pg .01788/.01757/.01741
               f12 1.5053/1.5047/1.4958  |b| 2.237/2.267/2.259
               ds 3.059/3.089/3.010
dim 10: n=18638  phi_var=0.4753  psi_grad=0.01757  f12=1.5037
        |beta|=2.2664  nan=0.000  ds_late=2.680  F_led/f12=1.0000
        seeds: pv .4753/.4783/.4735  f12 1.5037/1.5078/1.5030
               |b| 2.299/2.254/2.266  ds 2.680/2.727/2.634
dim 12: n=34046  phi_var=0.4703  psi_grad=0.01765  f12=1.4993
        |beta|=2.2367  nan=0.000  ds_late=2.576  F_led/f12=1.0000
        seeds: pv .4714/.4703/.4674  f12 1.5000/1.4993/1.4960
               |b| 2.249/2.231/2.237  ds 2.608/2.603/2.518
dim  6 (budget, 1200 sw, 1 seed): n=1631  phi_var=0.4743
        psi_grad=0.01735  f12=1.5024  |beta|=2.386 (IQR 1.30, broad)
        ds_late=3.393+-0.524  F_led/f12=1.0000

## Q-A (composition of the lock) — CONFIRM-A2 at its gate
A-1 gate NOT met: phi_var(fire) is not 1/2 (0.470-0.477 everywhere).
A-2 gate MET at dim 8: |phi_var(fire) - (1/2 - sqrt(d_s)/n^2)| =
|0.4765 - 0.4727| = 0.0038 < 0.005, AND psi_grad(fire) = 0.0176 in
[0.015, 0.045]. No A-3 flag (spread pv 0.0062 vs spread f12 0.0053).

**The composition, measured for the first time.** Field vs fire:
  phi_var : 0.473 (field) -> 0.4765 (fire)   — UNCHANGED
  psi_grad: 0.036 (field) -> 0.0176 (fire)   — HALVED
The entire event-time reduction of F (1.527 field -> 1.502 fire) is
carried by the Psi channel. Firing nodes carry the population's phase
variance but HALF its speciation gradient: what selects the firing
instant is Psi-alignment with neighbours, not phase stillness.

Recorded, not promoted (DEF-RN06): (i) the numerical "half"
(0.0176 vs 0.036) is recorded without a mechanism; (ii) phi_var(fire)
is nearly FLAT across dims (0.470-0.477, incl. dim 6) and does NOT
follow the formula's n-dependence (1/2 - sqrt(d_s)/n^2 predicts 0.484
at n=10, 0.489 at n=12) — A-2 is confirmed at the gauge point only;
the correction term's n-scaling is unsupported; (iii) the WaveDeriv v2
cancellation condition does not hold at fire even at dim 8
(lhs 0.026 vs rhs 0.053).

## Q-B (is geometry in the price?) — KILL-GEOM
|beta| by dim: 2.2592 / 2.2664 / 2.2367 — spread 0.0297 < 0.06 (flat)
d_s/(2 ln 2):  2.2022 / 1.9333 / 1.8584 — span 0.3437 > 0.25
corr = 0.479, mean|dev| = 0.256. KILL clause fires on its own terms.
**The price of becoming real does not track the measured geometry.**
Phase-vs-energy: UNDECIDABLE as declared (measured dim8->12 slope
-1.0%; P-phase predicts -0.35%, P-energy -2.6%; seed scatter +-1.5%).
Note (recorded): |beta| = 2.24-2.27 sits ~3.7% above f12/ln2 = 2.17 —
the bracket is not kappa/ln2 exactly at event tier; consistent with
the March closure (0.67%, field tier, covariance-corrected).
Sweep of flat quantities at fire across dims 6-12: f12 (1.499-1.505),
phi_var (0.470-0.477), psi_grad (0.0173-0.0177), |beta| (2.24-2.27 on
the gated dims). The event-level exchange bookkeeping is
geometry-blind on this engine; only d_s itself moves. The per-dimension
cost reading (Delta-beta = 1/ln2 per dim, ThreePhase) finds no support
at event level here. E4 cap: single engine family; OBS only.

## Q-C (the F ledger clash) — CONFIRM-LEDGER, exact
median(F_led,ev / f12,ev) = 1.0000 to machine precision at every dim
(q25/q75 also 1.0000). Source-verified reason: V20.5 computes
idv_before with the same sweep's phi_var/psi_grad, so the per-event
identity Delta-IDV = F * bracket is exact by construction. Therefore
F = 0.593 (#21 Full) can NEVER be an event-level fact on this engine
family: it is an aggregate-substitution artefact — beta_sim/beta_{H,m}
built from MEAN H_before (1.764) and MEAN mass (1.619) substituted
into a nonlinear bracket (mean-of-ratios / Jensen-covariance species,
kin to the March covariance correction that closed the bracket
identity). **The clash dissolves; ZC177's 1.502 and #21 Full's 0.593
were never measuring the same object.**
Governance consequence (queued): HN-03's evidence line "F = 0.593 < 1
=> firing nodes are the most synchronised" loses its stated numerical
basis — AND gains a cleaner replacement from Q-A: firing nodes carry
HALF the population psi_grad. The mechanism survives; the number that
carried it was an artefact. Scar-and-replace, to be registered.

## VERDICT (per pre-committed logic)
CONFIRM-A2 + KILL-GEOM is a mixed outcome under the pre-commit's
verdict table (A-2 anticipated CONFIRM-GEOM; A-1 anticipated
KILL-GEOM). Per the mixed-outcome rule: each question recorded as its
own OBS; no cross-question inference. What the mix says, stated
plainly: geometry appears in the COMPOSITION at the gauge point (the
phi_var correction term at dim 8) but does NOT appear in the PRICE
anywhere, and the composition's geometric term fails to scale with n.
The single-door reading is NOT revived (that required A-2 +
CONFIRM-GEOM). The "d_s" in beta = d_s/(2 ln 2) now has no supported
route through either f12 (ZC177) or the event-level price (this run)
on this engine family; the entropy channel (K3) remains the only
untested route and requires its own pre-commit.

## Honest scope notes
- dim 6 is one seed at extended budget; reported, never gating; its
  broad |beta| (IQR 1.30) is noted without interpretation.
- d_s carries this era's scatter (+-0.5); the KILL clause was met on
  span 0.34 > 0.25 regardless.
- Q-C's exactness makes the V20.5 same-log test partially tautological
  as an engine check; its evidential content is precisely that the
  discrepancy cannot live at event level, which is what the gate
  concludes. An engine whose idv_before used stale F would have shown
  ratio != 1; the audit line is recorded for the successor era.
- No promotion past OBS; DEF-RN06 obeyed throughout (the "half" and
  the 3.7% offset are recorded, unmatched).
