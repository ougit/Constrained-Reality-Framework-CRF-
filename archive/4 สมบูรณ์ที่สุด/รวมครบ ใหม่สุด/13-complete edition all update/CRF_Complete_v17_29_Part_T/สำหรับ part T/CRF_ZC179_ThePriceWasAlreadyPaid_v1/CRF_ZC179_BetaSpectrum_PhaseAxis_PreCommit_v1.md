# CRF_ZC179_BetaSpectrum_PhaseAxis_PreCommit_v1.md
Written 2026-07-19, BEFORE any probe output is read. Tolerances final.

## CONTEXT (what is settled, what this tests)
ZC177 killed the tracking claim f12(fire) ~ d_s/2 across embeddings.
ZC178 killed the tracking claim |beta|(fire) ~ d_s/(2 ln 2) across
embeddings and dissolved the F=0.593 clash. Neither touched the
canonical geometric claim, which lives on a different axis entirely:
Part B (v17.16) declares a per-phase BETA SPECTRUM, beta(d_s) = d_s*G
with G = ln2/D_0 = 0.737371 — Phase 0/1 (pre-percolation, d_s=1):
beta = G = 0.737; Phase 2 (post-lock, d_s=3): beta = 3G = 2.2121 —
via K11: beta = ln(n)/D_0 with n = 2^{d_s} (the price is paid in Born
entropy of n modes; "3" is log2(8), not a measured dimension).
Source-verified caveats: (i) TLS v2/v3 take DS_GEOM = 3.031 as INPUT
(hardcoded from V20.3; sigmoid-modeled trajectory), so TLS validation
of the spectrum is conditional; (ii) Part B's own master table lists
beta = d_s*G as Hypothesis (0.0006% vs V20.3 AGGREGATE mean-beta);
(iii) the x3 jump across percolation has never been measured. This
probe measures it.

## THE QUESTION
Within a single canonical run at dim 8, does the per-event price |beta|
jump across the percolation transition (f_II crossing f_II,crit =
1 - e^{-sqrt(phi)/n} = 0.14700, ThreePhase/ThetaTower), or is it flat
from the first event?

Predictions, declared now:
  P-spectrum (Part B, canonical): |beta|_pre ~ 1*G = 0.737;
    |beta|_post ~ 3*G = 2.2121; ratio ~ 3.
  P-flat (phase face): |beta| ~ F(fire)/ln2 ~ 2.17-2.25 from the
    start; no jump.
  (Both March forms are linear in d_s and predict the same x3 shape;
   the gate does not need to choose a geometric form.)

## INSTRUMENT
CRF_Hybrid_V20_5.py, dynamics VERBATIM. dim=8, N=500, 550 sweeps,
fresh seeds {5000, 5001, 5002} (PWA-30; 3000/4000 families spent).
All event data from tier_events (columns 0-8); phase marker from the
engine's own n_phase2_history (Phase II count per sweep, mass > 1.3)
and r_history (R-events per sweep).

Analysis-side bookkeeping (no engine modification): tier_events is
appended chronologically within the sweep loop, so cumulative
r_history partitions the event list by sweep.
PWA-24 instrument audit, MANDATORY before any verdict:
  (a) sum(r_history) == len(tier_events) exactly, per seed; if not,
      the sweep-mapping assumption fails -> STOP, audit, no verdict.
  (b) f_II(s) = n_phase2/N must actually CROSS 0.147 upward; record
      s* = first sweep with f_II >= 0.147. If f_II starts above 0.147
      at s=0 or never crosses, the phase axis is unresolvable on this
      instrument -> report UNDECIDABLE, no verdict forced.

## PRE-COMMITTED TEST
Split events by sweep: PRE = events in sweeps [0, s*-3];
POST = events in sweeps [s*+3, 550] (exclusion window s* +- 2 sweeps,
declared now, to keep the transition itself out of both bins).
Statistic: median |beta_ev| over finite beta values, per bin, per
seed; pooled across seeds for the gate. Tier: ALL tiers in PRE (young
nodes are the population before percolation; a crystallised-tier cut
would empty the bin by construction — declared now, not tuned later);
crystallised tier reported alongside for POST for continuity with
ZC178.
Minimum counts: n_PRE >= 300 pooled, else UNDECIDABLE (report only).

Gates:
  CONFIRM-SPECTRUM: median|beta|_PRE in [0.55, 0.95] AND
    median|beta|_POST in [2.00, 2.45] AND ratio POST/PRE in
    [2.4, 3.6].
  KILL-SPECTRUM: |median|beta|_PRE - median|beta|_POST| /
    median|beta|_POST < 0.15 (flat within 15% from the first events).
  Else AMBIGUOUS (e.g., a jump of the wrong size: recorded as OBS
    with its measured ratio; no forcing into either bin).

Recorded, NOT gating (DEF-RN06 fences):
  - POST median vs the three corpus constants 2.164 / 2.2013 / 2.2121
    with pooled sem; no promotion of any match, only the distances.
  - f12(fire), phi_var(fire), psi_grad(fire) medians in PRE vs POST
    (does the lock composition exist before percolation?).
  - The f_II(s) trajectory and sharpness of the crossing.
  - H_before/H_after ratio in PRE vs POST (young-node entropy state).

## VERDICT LOGIC (decided now)
- CONFIRM-SPECTRUM: the per-phase beta spectrum is real at event
  level; the price ladder exists on the phase axis; K11's reading
  (price paid through n, d_s entering as log2 n) gains its first
  event-level measurement; the author's selection-equation picture
  (3/2 current -> n=8 channel -> d_s=3 reality) is promoted to HYP
  with a named mechanism and its own successor gate.
- KILL-SPECTRUM: the price is one price from the first event; the
  beta spectrum dies at event level on this engine family; Part B's
  spectrum row is annotated (not erased; scar discipline); the
  geometric face of beta has no supported route on ANY tested axis,
  and the selection-equation picture is retired as the author
  pre-agreed ("ถ้าไม่จำเป็นก็แสดงว่าผมคิดไปเอง").
- AMBIGUOUS: recorded as OBS; the measured ratio becomes the object.
- E4 cap: single engine family; nothing promoted past OBS/HYP as
  stated; no cross-axis inference beyond the stated scope.
- No verdict read until all three seeds complete. Tolerances final.
