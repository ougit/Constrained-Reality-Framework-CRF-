# CRF_ZC181_TwoHarvests_PreCommit_v1.md
Written 2026-07-20, BEFORE any probe output is read. Tolerances final.

## DISCOVERY ORIGIN (the author, before this design)
"ในธรรมชาติไม่ใช่ทุกอย่างจะป้อนกลับได้ ... event spark ที่ตกผลึกมิติ 3D
... เหมือนมันทำงานกันคนละจังหวะกับการกลายเป็นความจริงของเรา
เหมือนมันไม่ใช่สิ่งที่แทนที่กันได้แต่คนละหน้าที่"
Formalised: the event channel (firing; Born; beta; the V20.3 spark
that percolates d_s=3) and the hold channel (w; stored coherence;
mass in the loop law) may not be COMPETING mass laws (ZC176's
substitution framing) but TWO ORGANS: different loci in the field,
different rhythms in time, one-way coupling. Mechanism candidate,
named now: the two channels harvest the SAME tension field in
different regimes — the event channel harvests supra-threshold
tension (KL crossing theta), the hold channel harvests sub-threshold
coherent tension (KL below theta, phases aligned). If true, the
mass_law switch was the wrong question: not either/or but both/and,
two ledgers.

## PRE-COMMITTED QUESTIONS AND GATES
Instrument: ZC180 census wrapper (dynamics VERBATIM from V21.5,
PWA-24 diff re-logged), coherence law, g=8, N=500, k=20, 550 sweeps,
fresh seeds {7000,7001,7002}; count-law g8 seed 7000 as control for
Q-C. Recording additions: local coherence C_i = mean_kNN cos(dPhi)
and klm_i snapshots every 10 sweeps; per-sweep total dw and fire
count; per-node w gained within +-1 sweep of own fires; mass at each
fire.

Q-A (LOCUS — do the channels select different places?):
  Statistic: DeltaC = median C_i over top-10% nodes by final Omega
    MINUS median C_i over top-10% nodes by fire count, averaged over
    snapshots s >= 100.
  CONFIRM-LOCUS: DeltaC > 0.15 in every seed.
  KILL-LOCUS: DeltaC < 0.05 in any seed.
  Else AMBIGUOUS.

Q-B (RHYTHM — are the channels anti-phased in time?):
  Statistic: corr over sweeps s >= 50 of (total dw(s), fires(s)).
  CONFIRM-ANTI: corr < -0.20 in every seed.
  KILL-RHYTHM: corr > -0.05 in any seed.
  Else AMBIGUOUS.
  Recorded alongside: per-node fraction of w gained fire-adjacent
  (top-mass decile vs population).

Q-C (ONE-WAY — does holding suppress the event channel?):
  Statistic: hazard (fires per node-sweep) by mass quartile, exposure
    estimated from snapshots, sweeps >= 100; ratio
    h(top quartile)/h(bottom quartile).
  CONFIRM-ONEWAY: ratio < 0.20 in every coherence seed.
  KILL-ONEWAY: ratio > 0.60 in any coherence seed.
  Else AMBIGUOUS.
  Control (recorded, not gated): same ratio in the count-law cell —
  the sqrt(mass) barrier exists in both laws; the difference to
  record is that count-law mass comes FROM fires (self-limiting loop)
  while coherence-law mass comes from elsewhere (external brake).

## VERDICT LOGIC (decided now)
- CONFIRM on all three: the division-of-labor picture is promoted to
  HYP (HYP-ZC181-01) with the named mechanism (sub- vs
  supra-threshold harvest of one tension field); consequence recorded
  (not auto-applied): HYP-ZC176-01's substitution framing is
  annotated — the switch question may be malformed; a two-ledger
  reading (Omega_event and Omega_held as coexisting observables) is
  registered as the successor framing, requiring its own probe.
- Any KILL kills that limb only; no cross-limb inference.
- Mixed: per-question OBS.
- E4 cap: single engine family; nothing past HYP.
- DEF-RN06: no constant matching; C values and ratios recorded as
  measured.
- No verdict read until all cells complete. Tolerances final.
