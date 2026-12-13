# CRF_GAP-ZC179-01_CandidateC_PreCommit_v1.md
Written 2026-07-19, BEFORE the conditioned statistic is read.

## QUESTION
Is the psi_grad halving (OBS-ZC178-01, dated to percolation by
OBS-ZC179-02) actually a MASS/TIER-COMPOSITION confound? The PRE bin
contains only young nodes (mass_med 1.15); POST is dominated by mature
nodes (mass_med 1.90). If young nodes ALWAYS read the full field
psi_grad regardless of era, the "percolation switch" is an artefact of
who fires when, not of space appearing.

## TEST
Reproduce the ZC179 runs deterministically (same seeds 5000/5001/5002,
same grid; audit: n_events must match 5673/5670/5748 exactly, else
STOP). Within POST (sweeps >= s*+3), select YOUNG-POST events:
mass_before in [1.00, 1.30] (bracketing the PRE median 1.15).
Statistic: median psi_grad(fire) of YOUNG-POST, pooled over seeds.
Reference points: PRE = 0.0404 (full field), POST-all = 0.0176
(halved).

## GATES (final)
  CONFIRM-C (confound real): median psi_grad(YOUNG-POST) > 0.030
    -> the halving follows node maturity, not percolation;
    OBS-ZC179-02's dating is annotated as confounded (scar, not
    erased); GAP-ZC179-01 re-aims at the mass channel.
  KILL-C (confound excluded): median psi_grad(YOUNG-POST) < 0.024
    -> young nodes in the percolated world ALSO read half; the
    transition dating survives; candidates (a)/(b) live.
  Else AMBIGUOUS (recorded).
  Minimum n(YOUNG-POST) >= 200 pooled, else UNDECIDABLE.

## RECORDED, NOT GATING
- Mass-resolved psi_grad(fire) curve in POST (bins [1.0,1.3),
  [1.3,1.6), [1.6,2.0), [2.0,2.5), [2.5,inf)) — the shape, whatever
  it is.
- Same conditioning for phi_var and f12 (does anything else follow
  mass?).
- Symmetric check: PRE events with mass >= 1.3, if any exist (n
  reported; likely tiny).
- DEF-RN06: no matching of any conditioned value to constants.
- E4 cap: single engine family; OBS only. Verdict read once after all
  three seeds reproduce and pass the determinism audit.
