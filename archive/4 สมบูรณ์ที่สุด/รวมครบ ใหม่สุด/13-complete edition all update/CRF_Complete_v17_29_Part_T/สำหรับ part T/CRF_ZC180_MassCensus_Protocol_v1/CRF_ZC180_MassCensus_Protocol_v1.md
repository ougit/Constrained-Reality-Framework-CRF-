# CRF_ZC180_MassCensus_Protocol_v1.md
Written 2026-07-19, BEFORE any census run. This is an OBSERVATION
protocol, not a hypothesis probe: there are no CONFIRM/KILL gates.
What is locked instead is (i) the recording list, (ii) the analysis
statistics and their parameters, and (iii) the interpretation fences —
so that nothing is chosen after seeing the data.

## PURPOSE
Observe and record what the loop-restored engine (V21.5,
mass_law='coherence') lets EMERGE as mass structure, with the count
law as control. Pure census: who becomes heavy, how the spectrum
grows, what shape it takes. Hypotheses, if any, are extracted
AFTERWARD in a separate step with their own pre-commits.

## INSTRUMENT
CRF_Hybrid_V21_5_LoopRestored.run() dynamics VERBATIM. Recording
additions ONLY (the #21b pattern): full Omega snapshot every 10
sweeps; fires-per-sweep; r-per-sweep. PWA-24 audit REQUIRED before
any run is read: the dynamics lines of the census wrapper must be
byte-identical to the source (mechanical diff, recorded in the log).
ALWAYS report mass_law (engine's own iron rule).

## GRID
N=500, k=20, budget=550, fresh seeds {6000,6001,6002} (PWA-30).
Cells: count law at gain 8 (control, 3 seeds); coherence law at gains
{8, 32} (3 seeds each). 9 cells.

## RECORDED OBSERVABLES (declared now; parameters fixed now)
1. Omega distribution snapshots every 10 sweeps (full arrays).
2. Final spectrum: histogram (60 bins, range [0, max]), mean, std,
   CV, skew, Fano(N_eff), participation ratio PR =
   (sum Om)^2 / (N sum Om^2), top-10-node mass share.
3. Modality: KDE (Scott bandwidth) peak count, peaks above 5% of the
   global max — a recorded number, not an interpreted one.
4. Growth trajectories: the 10 heaviest final nodes vs the median
   node, Omega(t).
5. Structure correlations at end state: corr(final Omega, N_eff);
   corr(final Omega, mean pairwise phase alignment with kNN at final
   sweep is NOT recorded (needs field state) — instead corr(final
   Omega, fire count) and corr(early Omega at s=100, late growth
   s=100->550) [the feedback statistic, HYP-ZC176-01's sign].
6. g-shadow row for HYP-ZC176-01 (recorded, NOT adjudicated): CV(Om)
   and Fano at g=8 vs g=32, N=500 — extends ZC176's N-grid at a new N.

## FENCES (absolute for this arc)
- NO mapping of any emergent mass value, ratio, or spectrum feature to
  particles, quarks, or any standard-model object. The corpus's prior
  particle work is DECLARED OUT OF SCOPE for this arc at the author's
  instruction (constraint-avoidance; spiral risk). Neutral labels only
  (e.g. "heavy tail", "class-1 peak").
- DEF-RN06: no matching of census numbers to corpus constants.
- E4 cap: single engine family; census output is OBS-grade raw
  material only.
- No verdict language in the census report; findings are described,
  not confirmed.
