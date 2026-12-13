# V21-class external run — heavy half (I4 sigma profile + I1 long wave)

Pre-registration: CRF_Simulator_Appointment_Card_v1.md (frozen, do not edit targets).
Requires: python3, numpy, scipy. No network needed.

## Run
    python3 run_external_program.py <CORES>     # e.g. 8

Approx cost (8 cores): sigma 45 runs (~2–3 h incl. N=1500), wave 5 runs (~1.5 h).
Outputs land in ./results/sigma/*.json and ./results/wave/*.json + *.npz

## Send back
The whole ./results/ directory (zip it). The session reads:
  - sigma/sig_N*_s*.json  → sigma_pre/sigma_post ratio across threshold N*≈503
  - wave/V21_5_appt_*.json + V21_5_series_*.npz → wave period, mixture, rate pin

## Guards (from the card)
  - Two clocks: renewal T_global ≈ 80–100 sw vs wave ≈ 237–240 sw — instruments
    label them separately; do not cross-report peaks.
  - ds estimator: V21.3 spatial walker, walk times 20*(N/500)^(2/3) (annotated).
  - Appointments are judged only after all runs return (no peeking per-seed).

## PROTOCOL NOTE (added after local session, June 2026)
- I4 sigma is the ACROSS-SEED scatter of the run-mean late-window d_s at each N
  (GeomLock two-regime sigma), NOT per-sweep walker scatter. Hence 12 seeds/N.
- I1 verdict at 3x2400 sw local: pooled wave-band point estimate 234.1/240.9 sw
  (inside target band) but MC p = 0.58 vs random-walk null — UNDECIDED.
  The 5x4800-sw set here is the deciding data; same analysis pipeline applies.
