# CRF_ZC181_RunLog_v1.md — vs CRF_ZC181_TwoHarvests_PreCommit_v1.md
Date 2026-07-20. Instrument: ZC181 wrapper, dynamics VERBATIM from
V21.5 (PWA-24 diff logged; sole refactor: the w-update split into
dw = ...; w += dw — mathematically identical, recorded). Coherence
law g8, N=500, 550 sweeps, seeds {7000,7001,7002}; count-law control
seed 7000. Verdicts read once after all cells (PWA-19).

## Q-A (LOCUS) — CONFIRM-LOCUS, all seeds
DeltaC = medC(top-10% by mass) - medC(top-10% by fires), snaps s>=100:
  +0.238 / +0.197 / +0.179  (gate > 0.15 met everywhere)
At s=540: heavy nodes sit at local coherence C ~ +0.12..+0.16; the
most-firing nodes sit at C ~ 0.00. **The two channels select
different PLACES in the field**: mass grows where phases agree;
events happen where they do not.

## Q-B (RHYTHM) — KILL-RHYTHM, all seeds
corr(total dw(s), fires(s)), s>=50: +0.441 / +0.312 / +0.517 —
POSITIVE, not the predicted anti-phase. The pre-committed mechanism
clause ("firing collapses KL so holding starves when firing surges")
is WRONG at population level: firing waves and holding waves ride the
SAME tension swell. When the field surges, both harvests are rich.
Recorded alongside: per-node, the top-mass decile gains 0.0% of its w
fire-adjacent (population 7.3%) — the heavy never harvest near their
own (nonexistent) fires, yet the population rhythms co-move.
**What dies is the temporal half of the picture: the channels do not
alternate in time. What replaces it: one tide, two shores.**

## Q-C (ONE-WAY) — CONFIRM-ONEWAY, all seeds, extreme
Hazard (fires per node-sweep) by mass quartile, s>=100:
  ~3.9 -> ~2.6 -> ~0.19 -> ~0.012
Ratio top/bottom = 0.003 / 0.003 / 0.004 (gate < 0.20 met by 50x).
The sqrt(mass) barrier makes the coupling effectively absolute in the
coherence law: the heavy quartile is frozen out of the event channel
— held mass CANNOT be fed back into deciding. Control (count law):
ratio 0.418 — the same barrier exists but is mild, because there mass
comes FROM fires and self-limits. **"ไม่ใช่ทุกอย่างจะป้อนกลับได้"
is measured: in the loop law the valve is one-way at the 300x level.**

## VERDICT (per pre-committed logic: mixed -> per-question OBS)
- OBS-ZC181-01 (locus): spatial division of labor confirmed.
- NOT-ZC181-01 (rhythm): temporal anti-phase killed; channels share
  one rhythm (the tension tide) — recorded with the corrected
  reading.
- OBS-ZC181-02 (one-way): holding suppresses deciding at the 300x
  level; the valve is one-way.
- Full promotion to HYP-ZC181-01 required all three CONFIRMs; not
  triggered. The two-organ reading of the author ("คนละหน้าที่, ไม่
  แทนที่กัน") is SUPPORTED on the locus and one-way limbs; the
  "คนละจังหวะ" phrasing is corrected by measurement: same rhythm,
  different shores, one-way gate. HYP-ZC176-01's substitution framing
  is NOT auto-annotated (condition not met); the locus+oneway
  evidence is filed as input toward that reframe, which now needs its
  own narrower pre-commit.

## Honest scope notes
- The Q-B mechanism clause was the assistant's formalisation, and it
  was wrong; the author's underlying claim (non-substitutable organs)
  survives on the other two limbs. Scar: the formaliser put a
  temporal reading on a spatial intuition.
- Hazard exposure estimated from 10-sweep snapshots (declared).
- E4 cap: single engine family; OBS only. DEF-RN06 obeyed.
