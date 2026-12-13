# PRE-REGISTRATION — Appointment 4 Re-Instrumented: σ_pre/σ_post on CRF Hybrid V20.5
*Committed BEFORE any multi-N number is generated or seen. June 2026.*
*Supersedes the V21.3 attempt (VOID-BY-INSTRUMENT, Result Note v2 §Appt 4).*
*Provenance basis: NotebookLM lead → source-verified (Part B; filtering record on file).*

## Instrument
`CRF_Hybrid_V20_5.py` (user archive, unmodified) — the GeomLock-series engine.
d_s estimator: graph return-probability walker, n_trials=16 (the estimator in
which Part B's two-regime σ and d_s≈1↔4 bistability were certified).
Seeding: `np.random.seed(seed)` immediately before construction (V20.5 has no
seed argument; this is the only way to seed it and touches nothing inside).

## Program
- N ∈ {125, 250, 500, 1000} — the GeomLock multi-N set (Part B).
- Seeds {42, 123, 777, 2024, 31415, 7} — 6 per N.
- 400 sweeps per run (V20.5 default protocol).
- Observable: per-sweep d_s series (`ds_history`), NaNs dropped (estimator's
  own flat-spectrum rejection), window sweep ≥ 100 (post-burn).

## Committed readings
- **R1 (structure):** σ(125) ≈ σ(250) within errors (pre-threshold,
  N-independent) AND σ(500) > σ(1000) consistent with ∝N^(−1/2)
  (post-threshold shot noise). Both required for "two-regime reappears."
- **R2 (the appointment):** ratio = σ_pre(pooled 125+250) / σ(500),
  with jackknife-over-seeds error. Target √3 = 1.7321; legacy value 1.78
  (3% gap). Judged at achieved precision.
- **R3 (cross-check):** post-threshold σ(N) vs shot-noise formula
  d_s·√(f_II(1−f_II)/N_fire) within ~10% (Part B claims 6%).
- **R4 (bistability):** pre-threshold runs' d_s histograms — visits to the
  pre-geometric attractor (d_s ≲ 1.5) recorded per run.

## Gate (before reading any committed quantity)
N=500 single run must reproduce Part B's V20.5/V20.3 benchmarks:
late-window mean d_s within 3.031 ± 0.23 (≈3σ of the canonical band),
HN-04 irreversibility violations = 0, at least one geometry-lock event,
|Corr(Ω, d_s)| ≤ 0.15 (two-level decoupling, legacy ≈ −0.02).
Gate fail → entire program VOID (not negative).

## Decision rules (pre-committed)
1. Gate fail → VOID.
2. R1 fails → appointment 4 stays **VOID-BY-INSTRUMENT even on V20.5**;
   the σ box's provenance question escalates to council (era/protocol
   dependence beyond engine choice).
3. R1 holds, R2 consistent with √3 within 2 error bars → appointment 4
   **CONFIRMS** at achieved precision; FS-ZC121 item 3 satisfied →
   floor-block chain (with appt 3 already held) completes its E4
   requirement → promotion case to DER goes to council.
4. R1 holds, R2 excludes √3 beyond 2 error bars → appointment 4 **KILLED**;
   K3–σ unification dies per the card.
5. No peeking at per-N values until all runs of the program complete.

*Filed by Ougit Jarittum before first program run. Kill conditions stated;
zero freed parameters; instruments unmodified.*
