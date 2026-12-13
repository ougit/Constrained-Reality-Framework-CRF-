# ZC175 ADDENDUM + AUDIT + ZC176 RUN LOG — 2026-07-17
All verdicts read once, after each grid completed, against pre-committed
gates (CRF_ZC175_PreCommit_v1_ADDENDUM_N3200.md, in-chat audit criterion,
CRF_ZC176_PreCommit_v1.md). No tolerance widened.

## N=3200 direction probe (ZC175 addendum): KILL-TURNOVER
D5 (tau_lin*K, 1600->3200): G8 +2.66+-0.33, G32 +3.77+-0.68,
C32 +2.12+-0.60 — all >> +0.30 at both G-gains. The N=1600 dip was NOT a
turnover. R1: the entire N-structure lives in the seeding leg
(t02*K: 3.3 -> 6.0/6.8) while the 0.2->0.3 leg is flat (0.9 -> 0.9/1.2).
R2: seed-CV shrinks 43% -> 3% up to N=1600 (self-averaging pattern).

## SHARED-SEED AUDIT (criterion declared in chat before computing)
r0 draws exposed the shape: N=1600's three legacy seeds all drew r0
~1.8x the mean (-> dip); N=3200's drew ~0.5x (-> jump). Across all
(N,seed) cells: corr(t02*K, -2 ln r0) = 0.967/0.938/0.936 (G8/G32/C32;
gate 0.8 PASSED 3/3); residual-spread arm FAILED as declared (50-92% vs
25%) => verdict: seeding is r0-DOMINATED but not sole. Unasked gift:
slope ~= 1 (0.98/1.19/0.96) and intercept -3.13 vs the OA form
2*y(0.2) = -3.18 (1.6% at gain 8): the seeding leg follows MF
amplification FROM THE ACTUAL DRAWN r0.
=> The arc's jagged few-seed N-trends (ZC174 b-fits, the dip/jump)
carried a shared-initial-condition fingerprint: var(ln r0) does not
shrink with N, and the legacy seed set {12345,999,777} was reused in
every probe. Proposed PM "shared-seed fingerprint" + PWA-30 (condition
on the draw, or scale seed count; never reuse one small seed set across
an arc's N-scans).

## ZC176 (r0-conditioned composition test, fresh seeds 1000+i):
## KILL-Q1, KILL-Q2, KILL-Q3 — the composition fails, and the failure
## isolates the gap's true face.
Per-N regression tau_sync*K on x = -2 ln r0 (gain 32):
  N=100 : slope 1.132  intercept +1.258  R^2 0.618  (n=24)
  N=400 : slope 1.129  intercept +2.004  R^2 0.686  (n=24)
  N=1600: slope 1.020  intercept +3.427  R^2 0.517  (n=24)
  N=3200: slope 0.369  intercept +9.963  R^2 0.049  (n=6; no fit power —
          stated, but the committed gates fire regardless)
  gain-8 spot (N=400): slope 0.962, R^2 0.928.
KILL-Q1 (slope 0.369 < 0.6 at 3200). KILL-Q2: intercepts drift
monotonically +1.26 -> +3.43 over the three SOLID cells alone
(> 1.0 gate), +8.7 end-to-end. KILL-Q3 (R^2 0.049 < 0.3 at 3200).

## NET STATE (the chapter's honest ledger)
1. DER-ZC174-01 (endgame law) intact — untouched by everything above.
2. The r0 term is REAL (slope ~ 1 everywhere it can be measured, and at
   weak coupling it explains ~93% of variance): a measured confound,
   MANDATORY to condition on in all future probes. Not the whole clock.
3. After conditioning on r0, a genuine residual a(N,g) remains:
   growing with N (superlogarithmic at gain 32: +1.26 -> +3.43 ->
   ~+10) and with coupling (gain-8 residual small where gain-32 is
   large). GAP-ZC172-01 keeps EXACTLY this as its content — its
   sharpest form yet, now stripped of two confound layers (the
   lambda_2-composition illusion and the r0 fingerprint).
4. HYP-ZC174-01's kill STANDS; its post-mortem: mechanism partly right
   (the r0 term exists, slope 1), test design underpowered against a
   noise term then unknown; the composition as a WHOLE is dead by the
   r0-conditioned test.
