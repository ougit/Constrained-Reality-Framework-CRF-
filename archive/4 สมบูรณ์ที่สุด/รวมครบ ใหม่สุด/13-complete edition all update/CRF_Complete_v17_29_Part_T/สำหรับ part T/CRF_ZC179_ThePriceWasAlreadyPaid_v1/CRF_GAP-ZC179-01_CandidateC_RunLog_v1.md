# CRF_GAP-ZC179-01_CandidateC_RunLog_v1.md
Date 2026-07-19. Deterministic reproduction of the ZC179 runs (seeds
5000/5001/5002); determinism audit PASSED (n_events and s* match the
ZC179 record exactly, all seeds). Verdict read once.

## GATED RESULT — KILL-C
YOUNG-POST (mass_before in [1.00, 1.30], sweeps >= s*+3):
  n = 357/370/337 (pooled 1064; gate >= 200 met)
  median psi_grad(fire) = 0.01829/0.01811/0.01693 -> pooled 0.01811
References: PRE = 0.0404 (full field), POST-all = 0.0176 (halved).
0.01811 < 0.024: **KILL-C. The mass/tier-composition confound is
excluded.** Young nodes firing in the percolated world read the HALVED
identity gradient, same as mature nodes. OBS-ZC179-02's dating
survives: the halving is a property of the percolated era, not of node
maturity. Candidates (a) (crystallised-neighbourhood conditioning) and
(b) (mass-dependent threshold) remain live.

## Recorded (not gated)
1. Mass-resolved psi_grad(fire) across POST is FLAT:
   mass [1.3,1.6): 0.01810 (n=2564)   [1.6,2.0): 0.01764 (n=4500)
   [2.0,2.5): 0.01737 (n=4500)        [2.5,+):   0.01828 (n=2091)
   No trend toward the field value at low mass. Read as a LEAD (not a
   verdict): a mechanism keyed to the firing node's own mass (candidate
   (b)) would be expected to leave a mass trend; none is visible. The
   environment reading (candidate (a)) is the standing favourite,
   pending its own pre-commit.
2. Demographic note: POST contains zero events with mass < 1.30 — by
   sweep ~46 every node has >= 2 prior events (~2.8 events/node
   cumulative). The gated bracket [1.00, 1.30] therefore captured
   exactly the mass = 1.30 stratum; the PRE median is 1.15 (one prior
   event). The maturity match is one event-count apart; the flat mass
   curve above is what closes that residual gap.
3. phi_var and f12 in YOUNG-POST are indistinguishable from POST-all
   (0.469-0.481; 1.499-1.510): nothing else follows mass either.
4. mature-PRE (mass >= 1.3 before percolation): n = 49/61/61 — too few
   for a reverse test; reported only.

## Standing state of GAP-ZC179-01
The halving is: dated to percolation (ZC179), not a maturity artefact
(this log), mass-flat within the percolated era (recorded). What
remains is WHY the percolated neighbourhood halves the identity
reading — which is exactly the territory of the V21.5 coherence bridge
(HYP-ZC176-01: mass accrual weighted by neighbourhood coherence).
Proposed next arc: carry GAP-ZC179-01(a) into the V21.5 /
HYP-ZC176-01 probe as a shared pre-commit.

E4 cap: single engine family; OBS only. DEF-RN06 obeyed.
