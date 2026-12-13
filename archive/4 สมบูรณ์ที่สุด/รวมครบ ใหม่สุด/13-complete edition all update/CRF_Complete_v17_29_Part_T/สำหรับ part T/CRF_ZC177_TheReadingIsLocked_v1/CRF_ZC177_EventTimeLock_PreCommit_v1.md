# CRF_ZC177_EventTimeLock_PreCommit_v1.md
Written 2026-07-18, BEFORE any probe output is read.

## THE AUTHOR'S HYPOTHESIS (stated in his words, then formalised)
"ในมิติ 3D ของ CRF มันคือการตกผลึกและเป็นจริงถาวร การที่ f12 มีความอิสระตาม n
ไม่ได้หมายความว่าที่ n=8 และ 3D มันไม่ถูกล็อค ถ้ามันเป็นองค์ประกอบมีส่วน
เกี่ยวข้องในช่วงเวลา spark f12 ในช่วงเวลานั้นก็ถูกล็อคแล้ว แต่ในช่วงเวลาอื่น
มันก็ยังไหลไปตามธรรมชาติของมัน"

Formalised: f_12 = (1+phi_var)(1+psi_grad) is a FLOWING quantity in general
(ZC171: phi_var follows 1/2(1-r^2), so f_12 -> 1 as r -> 1), but the value
that MATTERS is the one read AT THE R-EVENT — the instant a node crystallises.
If crystallisation reads f_12 and writes its consequence permanently (d_s
locked at 3), then the event-time value is locked even though the field
variable never stops moving. The two "windows" are not a contradiction: one
is the trajectory, the other is the sampling instant.

## WHY THIS IS NEWLY TESTABLE (and was not before)
ZC168-176 measured phi_var as a FIELD quantity (population mean, era-scoped)
or at the endpoint. Nobody measured the distribution of phi_var CONDITIONED
ON FIRING. The corpus has, however, already brushed against it twice:
  - #21 Full: F_implied = 0.593 at R-events vs the IDV formula's ~1.03
    prediction — "firing nodes are the most synchronised nodes". That is
    f_12-at-fire being LOWER than the population mean.
  - V20.5 (engine, already written): logs per-event
    f12_meas = (1+phi_var_i)(1+psi_grad_i) with phi_var_i computed BEFORE
    Born resampling — i.e. exactly the event-time reading — tagged by mass
    tier, and plots it against both 1.527 and d_s/2 = 1.5.
The instrument exists. The measurement has never been read as a test of a
LOCK. That is what this pre-commit does.

## MECHANISM CANDIDATES (stated before data)
M-1 (event-time lock, the author's): firing samples the field at a
  characteristic phase-ordering state, so f_12-at-fire concentrates around a
  value; d_s = 3 is written from that value; hence f_12(fire) ~ d_s/2 is a
  mechanism, not a coincidence. Signature: TIGHT distribution of f_12 at
  fire, and its centre tracking d_s under an n-scan.
M-2 (no lock; fire samples the flow uniformly): f_12 at fire is just f_12
  wherever the trajectory happened to be, so the distribution is BROAD and
  its centre drifts with era/sweep. Signature: wide spread; centre moves
  with time; no concentration.
M-3 (threshold artefact): firing requires high D_KL, which correlates with
  low phase alignment for reasons unrelated to d_s; f_12 at fire is
  concentrated but tracks the FIRING THRESHOLD, not the geometry.
  Signature: tight distribution BUT centre moves with kappa/threshold and
  NOT with d_s.
M-1 and M-3 are separated by the n-scan (Q3); M-1 and M-2 by Q1/Q2.

## INSTRUMENT
CRF_Hybrid_V20_5.py, dynamics VERBATIM (it is the engine that already logs
tier_events). Measurement additions: none required for Q1/Q2 — the log
already carries (H_before, H_after, phi_var, psi_grad, mass, T_inter,
f12_meas, beta_event, tier). For Q3, n is varied via the engine's dim
parameter; d_s is read by the engine's own _estimate_ds.
Seeds: fresh, 3000+i (PWA-30). Burn-in and era handling as the engine ships.

## PRE-COMMITTED TESTS
Grid-A (concentration): N=500, dim=8, 3 seeds, 550 sweeps.
  Q1 (is it tight?): CV of f12_meas over all crystallised-tier events
    (mass > 2.0, i.e. nodes that have actually crystallised).
    CONFIRM-Q1: CV < 0.15 AND the interquartile range < 0.20 in f_12 units.
    KILL-Q1: CV > 0.35 (the value at fire is as broad as the flow).
    Else AMBIGUOUS.
  Q2 (is it stationary?): split the crystallised events into first half vs
    second half of the run by sweep index; compare medians.
    CONFIRM-Q2: |median_1 - median_2| < 0.10.
    KILL-Q2: |median_1 - median_2| > 0.25 (it is a moving snapshot, not a
    lock).
    Else AMBIGUOUS.
Grid-B (the n-scan — the discriminator): dim in {6, 8, 10, 12}, N=500,
  3 seeds each, 550 sweeps. For each dim record (i) median f12_meas over
  crystallised events, (ii) the engine's measured d_s (post-70% mean).
  Q3: does the event-time f_12 track d_s/2?
    CONFIRM-Q3: the correlation between median-f12 and d_s/2 across the four
      dims is > 0.8 AND the mean absolute deviation |f12 - d_s/2| < 0.15.
    KILL-Q3: mean absolute deviation > 0.35, OR f12 flat (spread < 0.05)
      while d_s varies by > 0.4 (i.e. f_12 does not track geometry at all).
    Else AMBIGUOUS.
  NOTE (declared now): d_s in this engine is measured with substantial
  scatter (V20.5-era runs report ~3.06 +- 0.55). If d_s itself does not vary
  by more than its own scatter across the dim-scan, Q3 is UNDECIDABLE on this
  instrument and will be reported as such — not forced into a verdict.

## VERDICT LOGIC (decided now)
- CONFIRM-Q1 + CONFIRM-Q2 + CONFIRM-Q3: M-1 established at OBS level; the
  author's event-time lock is a measured phenomenon, and f_12 = d_s/2 is
  proposed as a MECHANISM candidate (not a derivation) with its own gap.
- CONFIRM-Q1 + CONFIRM-Q2 + KILL-Q3: a lock exists but is not geometric;
  M-3 favoured; record as OBS and open the question of what it tracks.
- KILL-Q1 or KILL-Q2: the event-time lock dies; M-2 stands; the author's
  hypothesis is falsified cleanly and ZC171's reading is left untouched.
- Q3 UNDECIDABLE (per the declared note): report Q1/Q2 only; do not claim
  or deny the geometric link.
- E4 cap: single engine family; no promotion past OBS regardless of outcome.
- DEF-RN06: the measured f_12-at-fire may NOT be matched to d_s/2, 1.527,
  phi, or any corpus constant on numerical proximity — only the pre-declared
  tracking test (Q3) counts as evidence of a relation.
- No verdict is read until all cells complete. Tolerances final.
