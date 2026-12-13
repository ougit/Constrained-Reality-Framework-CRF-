# CRF_ZC175_PreCommit_v1.md
Written 2026-07-17, BEFORE any new probe output is read. Target: the test
HYP-ZC174-01 must pass or die by — separate ln N from a weak power law on
a wide N-grid, and locate the origin of the excess ln-N coefficient
b(g) - 1. Conditionally: the REFRAME of GAP-ZC172-01.

## STANDING OBJECT (from ZC174, measured)
tau_lin(0.3)*K = a + b*ln N with b = 0.889/1.116/1.333/1.446 at gains
8/16/24/32 (three N points — the stated weakness this paper repairs).
Pure mean-field from r0 ~ N^{-1/2} forces b = 1 exactly, gain-free.
Two facts to explain: (i) is the N-dependence really logarithmic?
(ii) why does b grow with coupling?

## MECHANISM CANDIDATES (stated before data; each with a directional
## prediction, not a value — DEF-RN06)
M-A (cluster coarsening, graph-born): before global order, k-NN
  neighbourhoods lock locally (fast; local rates ~ K*lambda_i with
  lambda_i = O(1)), and global r then grows by merging ~N/k locked
  clusters. Hierarchical merging contributes an extra ~ln N with a
  coefficient that GROWS with how hard clusters lock before merging —
  i.e. with gain. Predictions: (P-A1) excess vanishes when the graph is
  removed (all-to-all coupling => b = 1 at every gain); (P-A2) excess
  shrinks as k grows (fewer, larger clusters).
M-B (discrete-map artifact): per-sweep step grows with gain; deviations
  from the ODE flow grow with K. Prediction: (P-B1) the excess survives
  in the all-to-all control with the SAME gain-growth (it is not
  graph-born); (P-B2) no systematic k-dependence.
M-A and M-B are separated by the SAME two probes; no outcome confirms
both.

## PROBES (one grid family; instrument = the per-seed-verified wrapper;
## a controlled all-to-all VARIANT is declared as a variant, canonical
## dynamics untouched)
Grid-G (graph, canonical): gains {8, 32} x N {100,200,400,800,1600} x
  seeds {12345, 999, 777}, k = 20, budget 3000.
Grid-C (all-to-all control): identical, except the phase coupling sums
  over ALL j != i (K := 0.05*g*<KL>_all-pairs, measured); firing/mass
  dynamics unchanged. Clearly labelled VARIANT.
Grid-K (k-scan): gain 32, N {200, 800}, k {10, 40}, 3 seeds.
Fixed: rc = 0.3 for all b-fits (cuts 0.2/0.4 recorded as robustness
readout, NO verdict); sync 0.9; lambda spectrum sampled at {50,150,250}
for the composition readout only. A single timing pilot (N=1600, g=32,
seed 12345) may run first for feasibility; its numbers are quarantined
until the full grid completes (deterministic per seed — the grid re-run
is identical).

## PRE-COMMITTED TESTS
Q1 (ln N vs power law), on Grid-G per gain, seed-mean tau_lin(0.3)*K:
  increments D_i = f(N_{i+1}) - f(N_i) over the four doublings.
  For ln N: D_i constant (= b ln 2). For N^alpha: D_i grows geometrically.
  CONFIRM-Q1: increment spread (max-min)/mean < 25% at both gains AND
    mean successive ratio D_{i+1}/D_i in [0.75, 1.30].
  KILL-Q1: increments monotone with mean ratio > 1.40 (power-like) or
    < 0.60 (saturating), at either gain.
  Else AMBIGUOUS.
Q2 (origin of the excess), on Grid-C: fit b_ata per gain over 5 N.
  CONFIRM-Q2-GRAPH (supports M-A, kills M-B): b_ata in [0.8, 1.2] at
    BOTH gains AND b_graph(32) - b_ata(32) > 0.2.
  KILL-Q2-GRAPH (supports M-B, kills M-A): b_ata(32) - b_ata(8) > 0.3
    (the gain-growth survives without the graph).
  Else AMBIGUOUS.
Q3 (cluster directionality), on Grid-K at gain 32:
  CONFIRM-Q3: b decreases monotonically in k (b(10) > b(20 from Grid-G,
    N-matched subset) > b(40)) with total drop b(10) - b(40) > 0.15.
  KILL-Q3: no monotone ordering, or total drop < 0.05.
  Else AMBIGUOUS.
Composition readout (NO verdict): with the wider grid, compare the
  measured drift of tau_sync*K*lambda_2 vs N against the composed
  prediction [c(0.3)/rho-terms + a + b(g) ln N] * lambda_2(N) using only
  quantities measured in this grid. Reported as a figure/number, tier
  OBS at most.

## VERDICT LOGIC (decided now)
- CONFIRM-Q1 at both gains AND CONFIRM-Q2-GRAPH:
  HYP-ZC174-01 passes its committed test => ZC175 proposes
  GAP-ZC172-01 REFRAMED: the N-drift of tau*K*lambda_2 is the
  composition of a logarithmic clock against a falling lambda_2(N); the
  graph's real contribution is the cluster-era excess b(g) - 1, which
  becomes the successor question (new GAP-ZC175-01: derive b(g) - 1
  from cluster coarsening, causes-first).
- KILL-Q1 at either gain: HYP-ZC174-01 KILLED (the clock is not
  logarithmic); GAP-ZC172-01 unchanged; record honestly that ZC174's
  three-point fits were the artifact.
- CONFIRM-Q1 + KILL-Q2-GRAPH: the clock is logarithmic but the excess is
  not graph-born (M-B species); HYP-ZC174-01's composition claim may
  still be proposed, with the excess re-attributed; M-A dies.
- Q3 modulates M-A only; it cannot rescue M-A if Q2 kills it.
- No verdict is read until all three grids complete. Tolerances final;
  none may be widened after seeing data. E4: single engine family; no
  promotion past the stated tiers. DEF-RN06: no b, a, or excess value
  may be matched to any corpus constant on numerical proximity.
