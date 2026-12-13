# CRF_ZC176_PreCommit_v1.md
Written 2026-07-17, BEFORE any probe output is read. Target: the
r0-conditioned test of the full-journey OA composition. This RE-ENTERS
the territory of the killed HYP-ZC174-01 from a NEW wall (spiral not
circle): the kill stands as written — const + b*lnN fits of few-seed
MEANS are not the object; the new object is the per-run relation
conditioned on the actual initial draw r0.

## MECHANISM (single statement)
If the whole journey is the one OA flow (DER-ZC174-01 extended backward),
then per run:
   tau_sync * K = 2*[ y(0.9) - y(r0) ] * rho' + resid(N),
i.e. regressing tau_sync*K on x := -2*ln(r0) across MANY seeds per N
must give, at every N:
   slope = 1 * rho'  (one rho' for all N),
   intercept(N) = [2*y(0.9) + 2*(ln-part absorbed)] -- N-INDEPENDENT.
Everything the arc called "the N-drift of tau*K" is then E[x] = ln N +
const composed against lambda_2(N), plus whatever resid(N) remains.
GAP-ZC172-01's fate rides on resid(N): flat intercepts => the gap
RESOLVES into composition + seed statistics; drifting intercepts =>
genuine N-physics survives in the residual, and the gap keeps exactly
that part.

## PROBE
Canonical wrapper (dynamics verbatim, eig sampling skipped — lambda_2
not needed for this test), gain 32 (cheapest; gain 8 spot-check at one N
if wall-clock permits), N in {100, 400, 1600} x 24 seeds
(1000+i, i=0..23; the arc's legacy seed set NOT reused — that is the
audited fingerprint), plus N=3200 x 6 seeds. Budget 4000. r0 recorded
per run from the actual initial Phi.

## PRE-COMMITTED TESTS
Q1 (slope universality): per-N OLS slope of tau_sync*K on x = -2 ln r0.
  CONFIRM-Q1: all per-N slopes in [0.85, 1.25] AND max-min < 0.25.
  KILL-Q1: any per-N slope < 0.6 or > 1.5.
  Else AMBIGUOUS.
Q2 (intercept flatness = the fate of GAP-ZC172-01's clock part):
  intercepts a(N) from the same fits, compared across N=100..3200.
  CONFIRM-Q2: total drift |a(3200-set max) - a(min)| < 0.5 in K-units
    AND no monotone trend exceeding 0.5 end-to-end.
  KILL-Q2: monotone drift of a(N) > 1.0 end-to-end.
  Else AMBIGUOUS.
Q3 (variance accounting): fraction of var(tau*K) explained by x per N
  (R^2). Readout with one gate:
  CONFIRM-Q3: R^2 > 0.6 at every N.
  KILL-Q3: R^2 < 0.3 at any N.
  Else AMBIGUOUS.

## VERDICT LOGIC (decided now)
- CONFIRM-Q1 + CONFIRM-Q2: propose in the ZC176 paper —
  (i) DER extension: the full journey obeys the OA composition with the
      drawn r0 (tier DER-within-engine, E4 cap);
  (ii) GAP-ZC172-01 -> RESOLVED-BY-COMPOSITION (proposed): the product
      drift = [2y(0.9) + E[-2 ln r0]] * lambda_2(N) declining because
      lambda_2 falls while the clock grows as ln N; the arc's jagged
      trends = shared-seed ln r0 fingerprints (audit of 2026-07-17);
  (iii) HYP-ZC174-01's post-mortem: mechanism right, statistics wrong —
      recorded as scar-lesson, the kill NOT reversed retroactively.
- KILL-Q1 or KILL-Q2: the composition fails conditioned on r0;
  GAP-ZC172-01 keeps the residual as its content; the r0 term remains a
  measured confound (still mandatory to condition on in future probes).
- Q3 gates how much of the historical scatter the story owns.
- Proposed PM/PWA (author ratifies): PM "shared-seed fingerprint"
  (fixed legacy seeds {12345,999,777} across the arc made r0 draws
  common to every probe; var(ln r0) does not shrink with N) and PWA-30:
  when a target depends on an initial draw whose variance does not
  shrink with N, condition on the draw or scale seed count with the
  resolution sought; never reuse one small seed set across an arc's
  N-scans.
- Tolerances final; verdicts read once after all cells complete.
  DEF-RN06: rho' and intercepts may not be matched to corpus constants.
