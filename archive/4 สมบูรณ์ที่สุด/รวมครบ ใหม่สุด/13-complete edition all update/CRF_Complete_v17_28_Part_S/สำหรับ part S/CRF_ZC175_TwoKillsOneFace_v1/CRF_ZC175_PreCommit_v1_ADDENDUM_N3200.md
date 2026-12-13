# CRF_ZC175_PreCommit_v1 — ADDENDUM: the N=3200 direction probe
Written 2026-07-17, BEFORE the probe runs. Purpose: the turnover of
tau_lin(0.3)*K at N=1600 appeared UNASKED in both the canonical graph
system and the all-to-all control. This addendum clears its direction.

## Cells
Grid-G: gains {8,32} x N=3200 x seeds {12345,999,777}, k=20, budget 4000.
Grid-C (all-to-all VARIANT): gain 32 x N=3200 x 3 seeds (the graph-free
diagnostic; gain 8 added only if wall-clock permits).
Crossing levels add {0.1} to locate WHERE the journey shrinks.

## Directional test (per gain, seed-mean, with seed-sem stated)
D5 := tau_lin(0.3)*K (3200) - tau_lin(0.3)*K (1600)
- CONFIRM-TURNOVER: D5 < 0 at both G-gains AND |D5| > 1 combined sem.
  (3 seeds; any confirm is stated as provisional-1sigma.)
- KILL-TURNOVER (rise resumes; N=1600 was noise): D5 > +0.30 at both
  G-gains.
- Else PLATEAU/AMBIGUOUS.
Control read: same D5 on C32 — reported as graph-independence check,
no separate verdict.

## Readouts (descriptive, NO verdict)
R1: leg decomposition — t(0.1)*K and [t(0.3)-t(0.1)]*K across
    N=1600 vs 3200: which leg shrinks.
R2: seed-scatter of tau_lin*K vs N over the full 100..3200 set
    (self-averaging candidate: if stalls at small N cause the rise,
    scatter should shrink with N).
R3: tau*K*lam2 product at N=3200 (does the -0.25..-0.30 drift continue).

## Fences
Candidate mechanisms (self-averaging of the drive; KL-distribution
tightening) are named for R2's design only; none may be promoted from
this addendum's data. E4 and DEF-RN06 in force. Verdict read after all
cells complete.
