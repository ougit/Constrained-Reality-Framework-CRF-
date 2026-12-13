# ZC175 RUN LOG v1 — executed against CRF_ZC175_PreCommit_v1.md
Date: 2026-07-17. Grids G (canonical, gains 8/32, N 100..1600), C
(all-to-all VARIANT), K (k-scan). 3 seeds each; verdicts read once after
all grids completed; no tolerance widened. Timing pilot quarantine
honored (grid re-run deterministic-identical).

## Q1 (ln N vs power law): CONFIRM IMPOSSIBLE; committed KILL shape also
## absent — the truth is a THIRD shape. HYP-ZC174-01 FAILS its test.
tau_lin(0.3)*K over N = 100/200/400/800/1600 (seed means):
  gain  8: 2.86 / 3.05 / 4.09 / 4.47 / 4.19
  gain 32: 2.83 / 3.23 / 4.84 / 5.03 / 4.29
NON-MONOTONE: the quantity rises to N~800 then FALLS at N=1600 (last
doubling increment NEGATIVE: -0.287 / -0.736). const + b*ln N predicts
monotone increase — refuted at both gains (increment spread 398%/641%
vs gate 25%). The committed KILL templates (geometric growth /
saturation) assumed monotone failure shapes; the measured shape is
neither. By the pre-commit's verdict logic the CONFIRM path is dead at
both gains => the reframe cannot be proposed; per the KILL row's
substance: **HYP-ZC174-01 KILLED** — the clock is not logarithmic, and
ZC174's three-point b-fits were the narrow-window artifact ZC174 itself
flagged as the fit's stated weakness.

## Q2 (all-to-all control): AMBIGUOUS by the table, devastating in
## content — even pure mean field is not the naive r0-amplification.
b_ata = 0.463 (g8), 0.697 (g32): outside [0.8, 1.2] at both gains
(CONFIRM-Q2-GRAPH fails); gain-growth 0.234 < 0.3 (KILL-Q2-GRAPH does
not fire). The control's tau_lin*K is itself non-monotone
(3.44/2.95/3.55/4.27/4.38 at g8). The r0 ~ N^{-1/2} mean-field
amplification story fails IN ITS OWN HOME REGIME. M-B unsupported.

## Q3 (k-scan, gain 32): KILL-Q3.
b2pt(k=10)=1.597, b2pt(k=20)=1.296, b2pt(k=40)=1.669 — no monotone
ordering. M-A (cluster coarsening) directionality dead.

## Composition readout (OBS, no verdict) — with consequences to record:
tau*K*lam2 over the WIDE grid:
  gain  8: 2.57/1.90/1.67/1.39/1.08   slope -0.296
  gain 32: 2.59/2.10/2.07/1.64/1.22   slope -0.253
The drift PERSISTS and is nearly gain-flat on the wide window
(Delta slope 0.043), where the narrow window N=100..400 gave
-0.311 vs -0.162 (Delta 0.149). HONEST ANNOTATION REQUIRED on
OBS-ZC173-02: true as scoped (N 100-400), but the gain-dependence
weakens substantially when the window widens. Candidate lesson
(author to ratify as PWA-29): narrow-window N-trends in this arc have
now twice failed extension (ZC174 b-fits; OBS-ZC173-02 gain-dependence).

## Net state after ZC175 probes
- HYP-ZC174-01: KILLED by its own committed test.
- M-A killed (Q3), M-B unsupported (Q2).
- GAP-ZC172-01: stays OPEN, phenomenology sharpened AGAIN and now
  strange in a specific way: tau_lin*K rises then TURNS OVER near
  N~800-1600 in BOTH the graph system and the all-to-all control, while
  the endgame law (DER-ZC174-01) remains intact and the total product
  keeps falling at ~-0.25..-0.30 per e-fold at both couplings.
- A sharp falsification is a positive result: the paper to write is the
  kill, with the turnover recorded as the new face of the unknown.
