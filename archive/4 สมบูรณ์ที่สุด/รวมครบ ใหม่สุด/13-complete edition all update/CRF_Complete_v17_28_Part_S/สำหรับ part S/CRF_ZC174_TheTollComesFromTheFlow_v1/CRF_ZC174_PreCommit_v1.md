# CRF_ZC174_PreCommit_v1.md
Written 2026-07-17, BEFORE any new probe output is read. Targets:
GAP-ZC173-01 (derive c(r_cut) causes-first) and, conditionally, a reframe
candidate for GAP-ZC172-01.

## MECHANISM (stated first, forced by structure — not fitted)
The corpus established (ZC172, suspect "sigma_Omega has no referent") that
omega_i = 0 in every canonical engine: the phase field has NO frequency
dispersion and NO direct noise term. The canonical phase law is
  dPhi_i = g*0.05*(1/k) sum_nb KL_ij sin(Phi_j - Phi_i).
Mean-field reduction (each node against the common order parameter, with
<KL> the instrument's own average): dPhi_i = K * r * sin(psi - Phi_i),
K = 0.05*g*<KL> — EXACTLY the arc's measured K, no new parameter.
For identical oscillators on the OA/WS manifold this gives the standard
order-parameter flow
  dr/dt = (K/2) * r * (1 - r^2).                                   (MF-1)
Closed form for the time between two levels:
  tau(a->b) * K = 2*[ artanh-form ]  where y(r) := ln( r / sqrt(1-r^2) ),
  tau(a->b)*K = 2*( y(b) - y(a) ).                                 (MF-2)
Predicted endgame constant (r_sync = 0.9):
  c_pred(rc) = 2*( y(0.9) - y(rc) ),  y(0.9) = 0.72515.
LOCKED prediction table (computed now, before any new measurement):
  rc     0.1     0.2     0.3     0.4     0.5     0.6     0.7
  c_pred 6.045   4.628   3.764   3.109   2.549   2.026   1.490
Predicted r_sync-shift: moving 0.9 -> 0.95 adds
  Delta = 2*(y(0.95)-y(0.9)) = 0.774, UNIFORM in rc.
Predicted linear-leg law (finite-size initial condition r0 ~ N^{-1/2}):
  tau_lin(rc)*K = 2*(y(rc) - y(r0)) ≈ const(rc) + ln N,            (MF-3)
  i.e. coefficient of ln N is EXACTLY 1 (no lambda_2 anywhere).
If MF-3 holds, GAP-ZC172-01's drift is a REFRAME candidate: the product
falls with N because lambda_2 falls while tau*K rises only as ln N — the
graph enters the story only as a weak-coupling correction (OBS-ZC173-02).

## EPISTEMIC BOOKKEEPING (disclosed now)
The three measured values c = 4.930/4.003/3.306 (OBS-ZC173-01) were seen
BEFORE this mechanism was written down and motivated it (ratio to c_pred:
1.065/1.064/1.063 — constant to 0.2%). Therefore those three cuts carry
ZERO confirmation power here. Confirmation may come ONLY from:
new cuts (T1), the functional form (T2), the sync-level shift (T3), and
the linear-leg law (T4). Spiral not circle: same object, new walls.

## THE CALIBRATION RATIO (fence, DEF-RN06)
If a uniform ratio rho = c_meas/c_pred exists, it is a measured
calibration constant of the k-NN implementation (candidate causes to be
tested causes-first LATER: k-NN vs all-to-all mean field; <KL> era
definition; discrete map vs ODE). It is FORBIDDEN to match rho, c, or any
c(rc) against eps0, kappa (either sector), D_0, 2.046, ln 2, sqrt(d_s),
or any corpus constant on numerical proximity.

## PRE-COMMITTED TESTS AND KILL CONDITIONS
Instrument: zc170_tau.py dynamics verbatim (the per-seed-verified ZC173
instrument), grid gains {8,16,24,32} x N {100,200,400} x seeds
{12345,999,777}, budget 1200; r(t) recorded per sweep; crossings at
{0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.9,0.95}. All tests read from ONE grid.

T1 (new cuts): rho(rc) = c_meas(rc)/c_pred(rc) over rc in
  {0.1,0.5,0.6,0.7} (new) alongside {0.2,0.3,0.4} (motivating, excluded
  from confirmation power).
  CONFIRM-T1: spread (max-min)/mean of rho over the four NEW cuts < 10%
    AND no monotone end-to-end trend of rho across all seven cuts > 15%.
  KILL-T1: spread over new cuts > 20% OR monotone trend > 25%.
  Else AMBIGUOUS.

T2 (functional form): per run, endgame window t(r>0.3)..t(r>0.9); fit
  y(r(t)) linear in t; K_tilde = 2*slope.
  CONFIRM-T2: median R^2 >= 0.98 over 36 runs AND K_tilde/K has CV < 10%
    across the 12 (gain,N) cells (seed-means).
  KILL-T2: median R^2 < 0.90 OR K_tilde/K spans > 30% across cells.
  Else AMBIGUOUS.

T3 (sync-level shift): c(rc; r_sync=0.95) - c(rc; r_sync=0.9), grid means,
  at rc in {0.2,0.3,0.4}.
  CONFIRM-T3: mean shift within 0.774 +- 25% AND cut-dependence spread of
    the shift < 0.15.
  KILL-T3: shift trends with cut by > 0.3 OR mean outside +-50%.
  Else AMBIGUOUS.

T4 (linear-leg law, the conditional gift): at gain 32 (least
  graph-affected per OBS-ZC173-02), fit tau_lin(0.3)*K = a + b*ln N over
  the three seed-mean points.
  CONFIRM-T4: b in [0.7, 1.3].
  KILL-T4: b < 0.3 or b > 2.0.
  Else AMBIGUOUS. (Three points; any CONFIRM is provisional and stated
  so. At gain 8 deviation is EXPECTED — record, do not verdict.)

## VERDICT LOGIC (decided now)
- CONFIRM-T1 AND CONFIRM-T2: MF-1 is established as the endgame mechanism
  at OBS->DER candidate level for c(r_cut); GAP-ZC173-01 proposed
  CLOSED-BY-DERIVATION with rho recorded as open calibration residue
  (its own small gap).
- Any KILL among T1/T2: mechanism dies for the endgame; GAP-ZC173-01
  stays open; the constant-ratio observation is recorded as scar-adjacent
  coincidence (species: over-weld avoided).
- T3 modulates confidence only (single r_sync change).
- T4 CONFIRM: opens (not closes) a REFRAME hypothesis for GAP-ZC172-01
  (HYP tier, its own future pre-commit). T4 KILL: the reframe candidate
  dies; GAP-ZC172-01 unchanged.
- No verdict is read until the full grid completes. Tolerances above are
  final; they may not be widened after seeing data.
