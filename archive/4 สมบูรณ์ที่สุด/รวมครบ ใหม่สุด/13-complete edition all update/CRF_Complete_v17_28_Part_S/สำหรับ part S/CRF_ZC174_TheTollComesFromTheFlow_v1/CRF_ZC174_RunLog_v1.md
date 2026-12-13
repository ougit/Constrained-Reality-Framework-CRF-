# ZC174 RUN LOG v1 — executed against CRF_ZC174_PreCommit_v1.md
Date: 2026-07-17. Instrument: the per-seed-verified ZC173 wrapper
(zc170_tau.py dynamics verbatim) + r(t) traces + crossings
{0.1..0.7, 0.9, 0.95}. Grid 36 runs, all complete. Verdicts read once,
after the full grid, against pre-committed tolerances (none widened).

## T1 (new cuts) = CONFIRM
rho(rc) = c_meas/c_pred, c_pred = 2*[y(0.9)-y(rc)], y=ln(r/sqrt(1-r^2)):
  rc:   0.1     0.2*    0.3*    0.4*    0.5     0.6     0.7
  rho:  1.0528  1.0652  1.0637  1.0635  1.0574  1.0586  1.0577
  (* = motivating cuts, zero confirmation power, shown for completeness)
Spread over the four NEW cuts: 0.5% (gate <10%). End-to-end trend: +0.5%
(gate <15%). The locked prediction table survives with ONE uniform ratio.

## T2 (functional form) = CONFIRM
Endgame y(r(t)) linear in t: median R^2 = 0.9988 (min 0.9920; gate 0.98).
K_tilde/K per cell: mean 0.9443, CV 7.0% (gate <10%), range [0.82, 1.05].

## Internal cross-check (mechanism-mandated, not value-matching)
If the calibration residue is a K-definition offset, the crossing-ratio
and the slope-ratio must be reciprocals: rho * (K_tilde/K) = 1.
Measured: 1.0577 * 0.9443 = 0.9988 — unity to 0.2%. Two independent
measurements of the same offset agree.

## T3 (sync-level shift) = CONFIRM
Shift 0.9->0.95: 0.870 at rc=0.2, 0.870 at 0.3, 0.870 at 0.4 —
cut-uniform to <0.001 (gate <0.15); mean vs pred 0.774: +12.4% (gate
+-25%). Honest residue: under the K_tilde calibration the expected shift
is 0.820; the deep tail (r>0.9) runs ~6% slow relative to the OA form.
Recorded as a small systematic of the deepest leg; within every gate.

## T4 (linear-leg law) = AMBIGUOUS (as pre-committed)
tau_lin(0.3)*K = a + b*ln N:
  gain  8: b = +0.889   gain 16: b = +1.116
  gain 24: b = +1.333   gain 32: b = +1.446  <- pre-committed verdict gain
b(32) = 1.446 outside CONFIRM [0.7,1.3], inside no-KILL (0.3,2.0) ->
AMBIGUOUS. Note the irony, preserved as data: the pre-commit chose gain 32
expecting least graph interference; b is closest to the pure mean-field
value 1 at gain 8 (0.889) and GROWS with coupling. The excess ln-N
coefficient at strong coupling is new, unexplained structure in
GAP-ZC172-01's territory.

## VERDICTS (per pre-committed logic)
- CONFIRM-T1 + CONFIRM-T2 => the OA/WS mean-field flow
  dr/dt = (K/2) r (1-r^2) of the canonical phase law (omega_i = 0) IS the
  endgame mechanism. c(r_cut) is DERIVED:
     c(rc) = 2*[ y(0.9) - y(rc) ] * rho,   rho = 1.058 +- 0.005,
  parameter-free in form; rho is a measured calibration residue of the
  K definition (reciprocal-checked to 0.2%), NOT matched to any corpus
  constant (DEF-RN06 obeyed).
  => GAP-ZC173-01: proposed CLOSED-BY-DERIVATION.
  => New small gap to open in ZC174: derive rho causes-first
     (candidates: k-NN vs all-to-all mean field; <KL>_200 era definition;
     discrete-map correction).
- T3 CONFIRM raises confidence; the ~6% deep-tail residue recorded.
- T4 AMBIGUOUS => the GAP-ZC172-01 reframe stays a CANDIDATE (HYP-level,
  needs its own pre-commit): under the mean-field clock the product
  tau*K*lam2 never contained lam2 — tau*K = const + b(g)*ln N — so the
  N-drift may be a composition of ln N against lam2(N), with the
  weak-coupling steepness (OBS-ZC173-02) entering through b(g).
  NOT promoted; b(g)'s growth with coupling is the open piece.

## Files
zc174_g8_16.json, zc174_g24_32.json (r traces + crossings), zc174_probe.py,
zc174_analysis.py, CRF_ZC174_PreCommit_v1.md.
