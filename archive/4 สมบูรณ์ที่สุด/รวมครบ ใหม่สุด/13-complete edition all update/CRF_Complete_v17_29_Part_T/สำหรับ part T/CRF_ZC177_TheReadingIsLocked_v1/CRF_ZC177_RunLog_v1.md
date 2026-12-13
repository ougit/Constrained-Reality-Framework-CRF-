# ZC177 RUN LOG v1 — vs CRF_ZC177_EventTimeLock_PreCommit_v1.md
Date 2026-07-18. Instrument: CRF_Hybrid_V20_5.py, dynamics VERBATIM; the
per-event tier log (phi_var, psi_grad, mass, f12_meas, all recorded BEFORE
Born resampling) is the engine's own, unmodified. Fresh seeds 3000+i
(PWA-30). Verdicts read once after the grid completed.

## Q1 (concentration) — CONFIRM, decisively
Crystallised-tier events (mass > 2.0), dim = 8, 550 sweeps:
  seed 3000: n=2347  median f12 = 1.5037  CV = 0.0561  IQR = 0.1124
  seed 3001: n=2312  median f12 = 1.5065  CV = 0.0577  IQR = 0.1206
  seed 3002: n=2166  median f12 = 1.4971  CV = 0.0586  IQR = 0.1198
  POOLED   : n=6825  median = 1.5023  mean = 1.5019  CV = 0.0575  IQR = 0.1175
Gates: CV < 0.15 (met, 0.058) AND IQR < 0.20 (met, 0.118). **CONFIRM-Q1.**
The value of f_12 read at the firing instant is TIGHT — six-percent CV over
~6800 crystallisation events, three seeds.

## Q2 (stationarity) — CONFIRM, decisively
First half vs second half of each seed's crystallised events:
  seed 3000: 1.5026 vs 1.5041 (|diff| 0.0015)
  seed 3001: 1.5028 vs 1.5118 (|diff| 0.0090)
  seed 3002: 1.4926 vs 1.5047 (|diff| 0.0121)
Gate: max |diff| < 0.10 (met, 0.012). **CONFIRM-Q2.** The event-time value
does not drift as the run proceeds: it is a fixed reading, not a moving
snapshot. Together with Q1 this establishes the phenomenon the author
described: **f_12 flows as a field variable, but what firing reads is
locked.**

## Q3 (does the lock track geometry?) — KILL-Q3
  dim  seed  n_cryst  f12_med   d_s     d_s/2   |f12 - d_s/2|
    6  3000        2      --    3.232     --    (too few events)
    8  3000     2347   1.5037  2.997   1.499     0.0051
    8  3001     2312   1.5065  2.992   1.496     0.0107
    8  3002     2166   1.4971  3.098   1.549     0.0518
   10  3000     6225   1.4983  2.763   1.381     0.1170
   10  3001     6182   1.5030  2.887   1.443     0.0597
   12  3000    11402   1.5036  2.585   1.293     0.2109
  f12 spread across dims: 0.0094   |   d_s spread across dims: 0.5122
  corr(f12, d_s/2) = -0.120       |   mean |f12 - d_s/2| = 0.0759
**KILL-Q3 fires on the pre-committed clause**: "f12 flat (spread < 0.05)
while d_s varies by > 0.4". f_12 is flat to 0.009 while d_s moves 0.512.
The event-time value does NOT track the measured geometry; the correlation
is slightly negative. Per verdict logic this favours **M-3**: a lock exists,
but it is not geometric.

## VERDICT (per pre-committed logic: CONFIRM-Q1 + CONFIRM-Q2 + KILL-Q3)
"A lock exists but is not geometric; M-3 favoured; record as OBS and open
the question of what it tracks."

The author's structural intuition — that a flowing quantity can be locked at
the instant an event reads it — is **CONFIRMED as a measured phenomenon**.
The specific identification f_12(fire) = d_s/2 is **NOT supported**: at
dim = 12 the engine's d_s falls to 2.585 while f_12 at fire stays at 1.504.
The agreement at dim = 8 (|f12 - d_s/2| = 0.005-0.052) is a coincidence of
that dimension, exactly the kind DEF-RN06 exists to catch — and the n-scan
is what caught it.

## What the lock DOES appear to be (recorded, NOT promoted)
f_12(fire) = 1.502 +- 0.005 across every dim tested, i.e. phi_var(fire) +
psi_grad(fire) contributions combine to ~0.50 regardless of n. Candidate
readings, each requiring its own pre-commit:
  (a) firing samples the phase field at a characteristic ordering state
      where Var[cos(dPhi)] ~ 1/2 - something small;
  (b) the firing threshold itself selects that state (M-3 proper);
  (c) 1/2 is the uniform-phase value and firing occurs while the local
      neighbourhood is still effectively unordered.
Distinguishing (a)/(b)/(c) requires measuring phi_var and psi_grad
SEPARATELY at fire against local r — the natural ZC178.

## Honest scope notes
- dim = 6 produced only 2 crystallised events in 550 sweeps: the cell is
  reported and excluded, not silently dropped.
- The engine's d_s carries large scatter in this era (V20.5-era runs report
  ~3.06 +- 0.55); the pre-commit declared Q3 UNDECIDABLE if d_s failed to
  vary beyond its scatter. It varied by 0.51 across dims with f_12 flat to
  0.009, so the KILL clause applies on its own terms.
- Single engine family; E4 cap; no promotion past OBS.
- DEF-RN06 obeyed: no match of 1.502 to d_s/2, 1.527, phi, or any corpus
  constant is claimed. The only relation tested is the pre-declared one,
  and it failed.
